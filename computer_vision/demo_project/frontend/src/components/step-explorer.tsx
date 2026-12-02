import { ArrowLeftIcon } from "@phosphor-icons/react/dist/csr/ArrowLeft";
import { ArrowRightIcon } from "@phosphor-icons/react/dist/csr/ArrowRight";
import { useEffect, useState } from "react";
import { ScoreBar } from "@/components/score-bar";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { NAMES } from "@/lib/labels";
import { cn } from "@/lib/utils";
import type { Explanation } from "@/types";

const STEPS = ["Tiền xử lý", "Trích đặc trưng", "Phân loại", "Quyết định"];
const percent = (value: number, digits = 1) => `${(value * 100).toFixed(digits)}%`;

/** The four steps of one prediction, one at a time. The arrow keys also move between them. */
export function StepExplorer({ steps }: { steps: Explanation }) {
  const [step, setStep] = useState(0);
  const move = (by: number) => setStep((now) => Math.min(STEPS.length - 1, Math.max(0, now + by)));

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (event.key === "ArrowLeft") move(-1);
      if (event.key === "ArrowRight") move(1);
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  const Content = [Preprocessing, Features, Classification, Decision][step];

  return (
    <div className="flex flex-col gap-3">
      <div role="tablist" aria-label="Các bước" className="grid grid-cols-2 gap-1 sm:grid-cols-4">
        {STEPS.map((title, index) => (
          <Button
            key={title}
            role="tab"
            aria-selected={index === step}
            variant={index === step ? "default" : "outline"}
            onClick={() => setStep(index)}
          >
            {index + 1}. {title}
          </Button>
        ))}
      </div>
      <Card>
        <CardContent role="tabpanel" className="flex flex-col gap-4">
          <Content steps={steps} />
        </CardContent>
      </Card>
      <div className="flex items-center justify-between gap-2">
        <Button variant="outline" size="sm" disabled={step === 0} onClick={() => move(-1)}>
          <ArrowLeftIcon /> Bước trước
        </Button>
        <span className="text-xs text-muted-foreground">
          Bước {step + 1}/{STEPS.length} · dùng phím ← →
        </span>
        <Button variant="outline" size="sm" disabled={step === STEPS.length - 1} onClick={() => move(1)}>
          Bước tiếp <ArrowRightIcon />
        </Button>
      </div>
    </div>
  );
}

function Note({ children }: { children: React.ReactNode }) {
  return <p className="text-xs text-muted-foreground">{children}</p>;
}

function Preprocessing({ steps }: { steps: Explanation }) {
  const { images, channels, pixel, shape } = steps.preprocessing;
  return (
    <>
      <p className="text-sm">Đưa ảnh về đúng kích thước và thang giá trị mà mô hình đã học.</p>
      <div className="grid grid-cols-3 items-end gap-3">
        {images.map(({ title, size, image }) => (
          <figure key={title} className="flex flex-col items-center gap-1 text-center">
            <img src={image} alt={title} className="max-h-48 max-w-full object-contain" />
            <figcaption className="text-xs">
              {title}
              <span className="block text-muted-foreground">
                {size[0]}×{size[1]}
              </span>
            </figcaption>
          </figure>
        ))}
      </div>
      <p className="text-sm">Chuẩn hóa từng kênh màu: (giá trị / 255 − trung bình) / độ lệch chuẩn</p>
      <div className="grid grid-cols-3 gap-3">
        {channels.map(({ name, image }, i) => (
          <figure key={name} className="flex flex-col items-center gap-1 text-center">
            <img src={image} alt={`Kênh ${name}`} className="w-full max-w-42" />
            <figcaption className="text-xs">
              Kênh {name}
              <span className="block text-muted-foreground tabular-nums">
                điểm giữa: ({pixel[i].value}/255 − {pixel[i].mean}) / {pixel[i].std} = {pixel[i].result.toFixed(3)}
              </span>
            </figcaption>
          </figure>
        ))}
      </div>
      <Note>Đầu ra của bước 1: tensor {shape.join("×")} (kênh × cao × rộng). Màu: tím là thấp, vàng là cao.</Note>
    </>
  );
}

// from stage 2 on, the first block of a stage halves the map size
function describe(blocks: number, name: string) {
  if (!blocks) return "2 tích chập 3×3";
  return name === "Stage 1" ? `${blocks} khối RepViT` : `1 khối giảm mẫu + ${blocks - 1} khối RepViT`;
}

function Features({ steps }: { steps: Explanation }) {
  return (
    <>
      <p className="text-sm">
        RepViT tạo các bản đồ đặc trưng. Càng sâu, bản đồ càng nhỏ còn số kênh càng nhiều.
      </p>
      {steps.features.map(({ name, blocks, shape: [channels, height, width], maps }) => (
        <div key={name} className="flex flex-col gap-1">
          <p className="text-xs">
            <span className="font-semibold">{name}</span>
            <span className="text-muted-foreground">
              {" "}
              · {describe(blocks, name)} · {channels} kênh {height}×{width}
            </span>
          </p>
          <div className="grid grid-cols-4 gap-1 sm:grid-cols-8">
            {maps.map(({ channel, image }) => (
              <img
                key={channel}
                src={image}
                alt={`${name}, kênh ${channel}`}
                title={`kênh ${channel}`}
                className="aspect-square w-full [image-rendering:pixelated]"
              />
            ))}
          </div>
        </div>
      ))}
      <Note>
        Đầu ra thật của mô hình cho ảnh này (sau khi gộp nhánh). Mỗi tầng hiện 8 kênh đầu tiên (không chọn tay); mỗi
        hình tự co giãn màu: tím là thấp, vàng là cao.
      </Note>
    </>
  );
}

// the same "viridis" colours as the maps of the backend
const SCALE = [
  [68, 1, 84],
  [59, 82, 139],
  [33, 145, 140],
  [94, 201, 98],
  [253, 231, 37],
];
function colour(share: number) {
  const x = share * (SCALE.length - 1);
  const low = Math.min(Math.floor(x), SCALE.length - 2);
  return `rgb(${SCALE[low].map((v, i) => Math.round(v + (SCALE[low + 1][i] - v) * (x - low))).join(",")})`;
}

function Classification({ steps }: { steps: Explanation }) {
  const { pooled, classes, top } = steps.classification;
  const low = Math.min(...pooled);
  const range = Math.max(...pooled) - low || 1;
  return (
    <>
      <p className="text-sm">
        Gộp trung bình toàn cục: mỗi bản đồ 7×7 còn một số, được {pooled.length} số.
      </p>
      <div role="img" aria-label={`${pooled.length} đặc trưng`} className="grid grid-cols-[repeat(48,1fr)] gap-px">
        {pooled.map((value, index) => (
          <span
            key={index}
            title={`đặc trưng ${index}: ${value}`}
            className="aspect-square"
            style={{ background: colour((value - low) / range) }}
          />
        ))}
      </div>
      <p className="text-sm">
        Lớp tuyến tính đổi {pooled.length} số thành {classes.toLocaleString("vi-VN")} điểm (logit), softmax đổi
        điểm thành xác suất. {top.length} lớp cao nhất:
      </p>
      <table className="w-full text-xs">
        <thead>
          <tr className="border-b text-left text-muted-foreground">
            <th className="py-1 font-normal">Lớp</th>
            <th className="py-1 text-right font-normal">Logit</th>
            <th className="w-2/5 py-1 pl-3 font-normal">Xác suất</th>
            <th />
          </tr>
        </thead>
        <tbody>
          {top.map(({ index, name, logit, score }, rank) => (
            <tr key={index} className="border-b last:border-0">
              <td className="py-1.5">
                <span className="text-muted-foreground tabular-nums">{index}</span> {name}
              </td>
              <td className="py-1.5 text-right tabular-nums">{logit.toFixed(2)}</td>
              <td className="py-1.5 pl-3">
                <ScoreBar label={name} score={score} highlight={rank === 0} />
              </td>
              <td className="py-1.5 pl-2 text-right tabular-nums">{percent(score, 2)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </>
  );
}

function Decision({ steps }: { steps: Explanation }) {
  const { groups, other, threshold, label } = steps.decision;
  const best = groups[0];
  const summed = groups.some((group) => group.classes > 1);
  return (
    <>
      <p className="text-sm">
        {summed
          ? "Cộng xác suất các lớp ImageNet cùng nhóm, chọn nhóm cao nhất rồi so với ngưỡng."
          : "Chọn lớp có xác suất cao nhất rồi so với ngưỡng."}
      </p>
      <ul className="flex flex-col gap-2">
        {groups.map(({ name, classes, score, parts }, rank) => (
          <li key={name} className="flex flex-col gap-0.5">
            <div className="grid grid-cols-[8rem_1fr_3.5rem] items-center gap-3 text-xs">
              <span className={cn(rank > 0 && "text-muted-foreground")}>
                {NAMES[name]} {summed && <span className="text-muted-foreground">({classes} lớp)</span>}
              </span>
              <div className="relative">
                <ScoreBar label={NAMES[name]} score={score} highlight={rank === 0} />
                {/* the threshold */}
                <span
                  aria-hidden
                  className="absolute -top-1 -bottom-1 w-0.5 bg-red-500"
                  style={{ left: percent(threshold) }}
                />
              </div>
              <span className="text-right tabular-nums">{percent(score)}</span>
            </div>
            {rank === 0 && summed && (
              <p className="text-xs text-muted-foreground">
                {parts.map((part) => `${part.name} ${percent(part.score)}`).join(" + ")}
                {classes > parts.length && ` + ${classes - parts.length} lớp khác`}
                {` = ${percent(score)}`}
              </p>
            )}
          </li>
        ))}
        {summed && (
          <li className="grid grid-cols-[8rem_1fr_3.5rem] gap-3 text-xs text-muted-foreground">
            <span>Khác</span>
            <span>các lớp còn lại</span>
            <span className="text-right tabular-nums">{percent(other)}</span>
          </li>
        )}
      </ul>
      <p className="border border-dashed px-3 py-2 text-sm">
        Cao nhất: {NAMES[best.name]} {percent(best.score)} {best.score >= threshold ? "≥" : "<"} ngưỡng{" "}
        {percent(threshold, 0)} → <span className="font-semibold">{NAMES[label]}</span>
      </p>
      <Note>Vạch đỏ là ngưỡng {percent(threshold, 0)}.</Note>
    </>
  );
}
