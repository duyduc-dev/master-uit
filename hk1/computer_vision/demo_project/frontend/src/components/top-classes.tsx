import { ScoreBar } from "@/components/score-bar";
import { Card } from "@/components/ui/card";
import type { Prediction } from "@/types";

/** The best classes of the model, best first. */
export function TopClasses({ top }: { top: Prediction["top"] }) {
  return (
    <Card className="py-0">
      <ol className="divide-y">
        {top.map(({ index, name, score }, rank) => (
          <li
            key={index}
            className="grid grid-cols-[1.5rem_minmax(0,3fr)_minmax(0,2fr)_3.5rem] items-center gap-3 px-4 py-2 transition-colors hover:bg-accent"
          >
            <span className="text-muted-foreground tabular-nums">{rank + 1}</span>
            <span className="wrap-break-word">{name}</span>
            <ScoreBar label={name} score={score} highlight={rank === 0} />
            <span className="text-right tabular-nums">{(score * 100).toFixed(2)}%</span>
          </li>
        ))}
      </ol>
    </Card>
  );
}
