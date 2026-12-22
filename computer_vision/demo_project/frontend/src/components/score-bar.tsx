import { Progress } from "@/components/ui/progress";
import { cn } from "@/lib/utils";

/** A probability (0 to 1) as a bar; the highlighted one uses the strong color. */
export function ScoreBar({ label, score, highlight }: { label: string; score: number; highlight: boolean }) {
  return (
    <Progress
      value={Math.min(100, Math.max(0, score * 100))}
      aria-label={label}
      className={cn(
        "min-w-0 **:data-[slot=progress-track]:h-1.5",
        !highlight && "**:data-[slot=progress-indicator]:bg-muted-foreground",
      )}
    />
  );
}
