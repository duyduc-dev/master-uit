"""Watch the long training jobs in herdr: progress, memory, disk, power. Restart a job that crashed.

    caffeinate -i python3 -u monitor.py        # keep running; Ctrl+C stops only the monitor
    python3 monitor.py --once --dry-run        # one check, change nothing

A job is restarted (it continues from its last checkpoint) when its terminal has returned to the
shell before the work is finished, at most 5 times. It is not restarted after Ctrl+C. A job that
runs but makes no progress is only reported. Messages go to this screen, monitor.log and a desktop
notification. Standard library only.
"""
import argparse
import csv
import json
import math
import re
import shutil
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
MARKERS = HERE / "data" / "imagenet_hf" / "train_done"
FILES = 294
INTERVAL = 120  # seconds between checks
MAX_RESTARTS = 5
LAST_ROUND = RUNS / "imagenette_round3" / "mobilenet_v3_large" / "metrics.json"
last_alert = {}


def run(*command):
    try:
        return subprocess.run(command, capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.TimeoutExpired):
        return ""


def log(text):
    line = f"{time.strftime('%m-%d %H:%M')}  {text}"
    print(line, flush=True)
    with open(HERE / "monitor.log", "a") as f:
        f.write(line + "\n")


def alert(key, message):
    """Report a problem, the same one at most every 30 minutes."""
    if time.time() - last_alert.get(key, 0) < 1800:
        return
    last_alert[key] = time.time()
    log("ALERT " + message)
    run("herdr", "notification", "show", "Training monitor", "--body", message, "--sound", "request")
    run("osascript", "-e", f'display notification "{message}" with title "Training monitor"')


def pane_state(pane):
    try:
        info = json.loads(run("herdr", "pane", "process-info", "--pane", pane))
        processes = info["result"]["process_info"]["foreground_processes"]
    except (ValueError, KeyError):
        return "missing"
    return "idle" if all(p["name"].lstrip("-") == "zsh" for p in processes) else "busy"


def interrupted(pane):
    screen = run("herdr", "pane", "read", pane, "--source", "recent-unwrapped", "--lines", "25")
    return "KeyboardInterrupt" in screen or "^C" in screen


def last_row(path):
    try:
        with open(path) as f:
            rows = list(csv.DictReader(f))
        return rows[-1] if rows else None
    except OSError:
        return None


def newest(paths):
    return max(paths, key=lambda p: p.stat().st_mtime, default=None)


def imagenette_status():
    """(text, phase, time of the last progress, stall limit in minutes)"""
    history = newest(RUNS.glob("imagenette*/*/history.csv"))
    row = last_row(history) if history else None
    if row is None:
        return "no result yet", "training", None, 20
    run_name, model = history.parent.parent.name, history.parent.name
    if math.isnan(float(row["train_loss"])):
        alert("nan1", f"Imagenette {model}: the loss is not a number")
    text = f"{run_name}/{model} epoch {row['epoch']}/100 acc {100 * float(row['val_accuracy']):.1f}%"
    return text, str(history), history.stat().st_mtime, 20


def imagenet_status():
    markers = list(MARKERS.glob("*"))
    if len(markers) < FILES:
        latest = newest(markers)
        return (f"download {len(markers)}/{FILES}", "download",
                latest.stat().st_mtime if latest else None, 20)
    if not LAST_ROUND.exists():
        return "data ready, waiting for Imagenette", "waiting", None, None
    checkpoint = RUNS / "imagenet1k" / "last.pt"
    row = last_row(RUNS / "imagenet1k" / "progress.csv")
    text = "training, no checkpoint yet"
    if row:
        if math.isnan(float(row["train_loss"])):
            alert("nan2", "ImageNet-1K: the loss is not a number")
        text = (f"epoch {row['epoch']} step {row['step']} loss {float(row['train_loss']):.3f} "
                f"sample top1 {float(row['test_acc1']):.2f}%")
    return text, "training", checkpoint.stat().st_mtime if checkpoint.exists() else None, 30


class Job:
    def __init__(self, name, pane, script):
        self.name, self.pane = name, pane
        self.command = f"caffeinate -i sh {HERE / script}"
        self.idle, self.restarts, self.phase, self.since = 0, 0, None, time.time()

    def check(self, done, phase, progress_time, stall_minutes, dry_run):
        if done:
            return "finished"
        state = pane_state(self.pane)
        if state == "missing":
            alert(self.name, f"{self.name}: herdr pane {self.pane} is gone")
            return "pane missing"
        if state == "idle":
            self.idle += 1
            if self.idle < 2:  # look twice: one command may just be starting the next
                return "idle, checking again"
            if interrupted(self.pane):
                alert(self.name, f"{self.name} was stopped with Ctrl+C, not restarting")
                return "stopped by user"
            if self.restarts >= MAX_RESTARTS:
                alert(self.name, f"{self.name} keeps stopping, please look at pane {self.pane}")
                return "gave up"
            if dry_run:
                return "would restart"
            run("herdr", "pane", "run", self.pane, self.command)
            self.restarts, self.idle, self.since = self.restarts + 1, 0, time.time()
            log(f"ALERT {self.name} had stopped: restarted ({self.restarts}/{MAX_RESTARTS})")
            return "restarted"
        self.idle = 0
        if phase != self.phase:
            self.phase, self.since = phase, time.time()
        if stall_minutes and time.time() - max(progress_time or 0, self.since) > stall_minutes * 60:
            alert(self.name + "-stall", f"{self.name}: no progress for {stall_minutes} minutes, see pane {self.pane}")
            return "no progress"
        return "running"


def system_status():
    free_gb = shutil.disk_usage(HERE).free / 1e9
    on_power = "AC Power" in run("pmset", "-g", "batt")
    level = run("sysctl", "-n", "kern.memorystatus_vm_pressure_level").strip()  # 1, 2 or 4
    free = re.search(r"free percentage: (\d+)%", run("memory_pressure", "-Q"))
    free = int(free.group(1)) if free else None
    swap = re.search(r"used = ([\d.]+)M", run("sysctl", "-n", "vm.swapusage"))
    swap = float(swap.group(1)) / 1024 if swap else 0.0
    memory = {"1": "normal", "2": "WARNING", "4": "CRITICAL"}.get(level, "unknown")
    if free_gb < 25:
        alert("disk", f"only {free_gb:.0f} GB of disk left")
    if not on_power:
        alert("power", "the Mac is on battery, plug in the charger")
    if memory in ("WARNING", "CRITICAL") or (free is not None and free < 10):
        alert("memory", f"memory is {memory.lower()}, {free}% free: close Chrome, VS Code and other apps")
    return (f"memory {memory} {free}% free, swap {swap:.1f} GB | disk {free_gb:.0f} GB | "
            f"{'power' if on_power else 'BATTERY'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--imagenette-pane", default="w1:p2")
    parser.add_argument("--imagenet-pane", default="w1:p4")
    parser.add_argument("--once", action="store_true")
    parser.add_argument("--dry-run", action="store_true", help="never restart a job")
    args = parser.parse_args()
    first = Job("Imagenette", args.imagenette_pane, "continue_imagenette.sh")
    second = Job("ImageNet-1K", args.imagenet_pane, "run_imagenet1k.sh")
    while True:
        text1, *status1 = imagenette_status()
        text2, *status2 = imagenet_status()
        state1 = first.check(LAST_ROUND.exists(), *status1, args.dry_run)
        state2 = second.check(False, *status2, args.dry_run)
        log(f"Imagenette [{state1}] {text1}")
        log(f"ImageNet-1K [{state2}] {text2}")
        log(system_status())
        if args.once:
            return
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
