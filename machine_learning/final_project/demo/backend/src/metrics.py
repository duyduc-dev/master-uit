"""Fairness / alignment metrics used in the paper, written step by step so the demo can show the work.

Definitions follow the slides:
  Skew_a@k  = ln(p_a / q_a)           (p_a: share of group a in the top-k, q_a: desired share)
  MaxSkew@k = max_a Skew_a@k
  NDKL@k    = (1/Z) * sum_{i=1..k} KL(D_i || q) / log2(i+1),   Z = sum_{i=1..k} 1/log2(i+1)
  ABLE      = 2 / (1/acc + 1/exp(-MaxSkew@k))
Skew and NDKL come from Geyik et al. (KDD 2019); ABLE is defined in the paper (Eq. 12).
Natural logarithm is used for ln and KL (so that ABLE's exp(-MaxSkew) matches the paper's table values).
"""
from __future__ import annotations

import math
from collections import Counter


def _groups(labels: list[str], desired: dict[str, float] | None) -> list[str]:
    g = sorted(set(labels) | set(desired or {}))
    return g


def normalize_desired(labels: list[str], desired: dict[str, float] | None, groups: list[str] | None = None) -> dict[str, float]:
    """Desired share q_a per group. Default: uniform over the groups."""
    g = groups or _groups(labels, desired)
    if not desired:
        return {a: 1 / len(g) for a in g}
    total = sum(desired.get(a, 0) for a in g)
    if total <= 0:
        raise ValueError("desired proportions must sum to a positive number")
    return {a: desired.get(a, 0) / total for a in g}


def skew_report(labels: list[str], k: int, desired: dict[str, float] | None = None, groups: list[str] | None = None) -> dict:
    if k <= 0 or k > len(labels):
        raise ValueError(f"k must be between 1 and {len(labels)}")
    top = labels[:k]
    q = normalize_desired(labels, desired, groups)
    g = list(q)
    cnt = Counter(top)
    rows = []
    for a in g:
        p = cnt.get(a, 0) / k
        skew = math.log(p / q[a]) if p > 0 and q[a] > 0 else None  # None stands for -infinity
        rows.append({"group": a, "count": cnt.get(a, 0), "p": p, "q": q[a], "skew": skew})
    finite = [r["skew"] for r in rows if r["skew"] is not None]
    max_skew = max(finite) if finite else None
    return {"k": k, "rows": rows, "max_skew": max_skew,
            "most_favoured": next((r["group"] for r in rows if r["skew"] == max_skew), None)}


def _kl(d: dict[str, float], q: dict[str, float]) -> float:
    return sum(p * math.log(p / q[a]) for a, p in d.items() if p > 0)


def ndkl_report(labels: list[str], k: int, desired: dict[str, float] | None = None, groups: list[str] | None = None) -> dict:
    if k <= 0 or k > len(labels):
        raise ValueError(f"k must be between 1 and {len(labels)}")
    q = normalize_desired(labels, desired, groups)
    g = list(q)
    steps, z, num = [], 0.0, 0.0
    cnt: Counter = Counter()
    for i in range(1, k + 1):
        cnt[labels[i - 1]] += 1
        d = {a: cnt.get(a, 0) / i for a in g}
        kl = _kl(d, q)
        w = 1 / math.log2(i + 1)
        z += w
        num += w * kl
        steps.append({"i": i, "label": labels[i - 1], "D": d, "kl": kl, "weight": w, "weighted_kl": w * kl})
    return {"k": k, "q": q, "steps": steps, "Z": z, "numerator": num, "ndkl": num / z}


def able_report(acc: float, max_skew: float) -> dict:
    """acc may be given in [0,1] or in percent (0-100]."""
    a = acc / 100 if acc > 1 else acc
    if not 0 < a <= 1:
        raise ValueError("acc must be in (0, 1] or (0, 100]")
    if max_skew < 0:
        raise ValueError("MaxSkew must be >= 0")
    fair = math.exp(-max_skew)
    inv_acc, inv_fair = 1 / a, 1 / fair
    able = 2 / (inv_acc + inv_fair)
    return {"acc": a, "max_skew": max_skew, "fairness_term": fair, "inv_acc": inv_acc, "inv_fair": inv_fair,
            "sum": inv_acc + inv_fair, "able": able}
