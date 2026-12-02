import { TimerIcon } from "@phosphor-icons/react/dist/csr/Timer";
import { ScoreBar } from "@/components/score-bar";
import { Badge } from "@/components/ui/badge";
import { Card, CardAction, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { ICONS, NAMES } from "@/lib/labels";
import { cn } from "@/lib/utils";
import type { Prediction } from "@/types";

/** The answer and the score of each group. */
export function PredictionCard({ result }: { result: Prediction }) {
  const scores = Object.entries(result.scores) as [keyof Prediction["scores"], number][];
  // the strongest bar is the best score, also when the answer is "not sure"
  const [best] = scores.reduce((top, entry) => (entry[1] > top[1] ? entry : top));
  const LabelIcon = ICONS[result.label];

  return (
    <Card>
      <CardHeader className="border-b">
        <div className="flex items-center gap-3">
          <LabelIcon className="size-8 shrink-0" />
          <div className="flex flex-col gap-0.5">
            <CardTitle className="text-xl font-semibold">{NAMES[result.label]}</CardTitle>
            <CardDescription>
              {result.label === "not sure"
                ? "Không nhóm nào đạt ngưỡng 50%"
                : `Xác suất ${((result.scores[result.label] ?? 0) * 100).toFixed(1)}%`}
            </CardDescription>
          </div>
        </div>
        <CardAction>
          <Badge variant="outline" title="Thời gian dự đoán">
            <TimerIcon /> {result.milliseconds} ms
          </Badge>
        </CardAction>
      </CardHeader>
      <CardContent className="flex flex-col gap-3">
        {scores.map(([name, score]) => (
          <div key={name} className="grid grid-cols-[7rem_1fr_3.5rem] items-center gap-3">
            <span className={cn(name !== best && "text-muted-foreground")}>{NAMES[name]}</span>
            <ScoreBar label={NAMES[name]} score={score} highlight={name === best} />
            <span className={cn("text-right tabular-nums", name !== best && "text-muted-foreground")}>
              {(score * 100).toFixed(1)}%
            </span>
          </div>
        ))}
      </CardContent>
    </Card>
  );
}
