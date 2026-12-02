import { ChartBarIcon } from "@phosphor-icons/react/dist/csr/ChartBar";
import { ImageIcon } from "@phosphor-icons/react/dist/csr/Image";
import { ImageSquareIcon } from "@phosphor-icons/react/dist/csr/ImageSquare";
import { ListNumbersIcon } from "@phosphor-icons/react/dist/csr/ListNumbers";
import { StepsIcon } from "@phosphor-icons/react/dist/csr/Steps";
import { WarningCircleIcon } from "@phosphor-icons/react/dist/csr/WarningCircle";
import { useEffect, useRef, useState } from "react";
import { ImageDropzone } from "@/components/image-dropzone";
import { PredictionCard } from "@/components/prediction-card";
import { Section } from "@/components/section";
import { SiteHeader } from "@/components/site-header";
import { StepExplorer } from "@/components/step-explorer";
import { TopClasses } from "@/components/top-classes";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Spinner } from "@/components/ui/spinner";
import type { Explanation, Health, Prediction } from "@/types";

const API = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

export default function App() {
  const [health, setHealth] = useState<Health | null>(null);
  const [offline, setOffline] = useState(false);
  const [preview, setPreview] = useState<string | null>(null);
  const [fileName, setFileName] = useState("");
  const [result, setResult] = useState<Prediction | null>(null);
  const [error, setError] = useState("");
  const [steps, setSteps] = useState<Explanation | null>(null);
  const [stepsError, setStepsError] = useState("");
  const [loading, setLoading] = useState(false);
  const latest = useRef(0); // ignore the answer of an older image

  useEffect(() => {
    fetch(`${API}/health`)
      .then((response) => response.json() as Promise<Health>)
      .then(setHealth)
      .catch(() => {
        setOffline(true);
        setError("Không kết nối được backend. Hãy chạy backend trước.");
      });
  }, []);

  // free the memory of the previous preview image
  useEffect(
    () => () => {
      if (preview) URL.revokeObjectURL(preview);
    },
    [preview],
  );

  async function predict(file: File | undefined) {
    if (!file) return;
    const request = ++latest.current;
    setPreview(URL.createObjectURL(file));
    setFileName(file.name);
    setResult(null);
    setSteps(null);
    setStepsError("");
    setError("");
    setLoading(true);
    try {
      const body = new FormData();
      body.append("file", file);
      const response = await fetch(`${API}/predict`, { method: "POST", body });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail ?? `Lỗi ${response.status}`);
      if (request === latest.current) {
        setResult(data as Prediction);
        void explain(body, request);
      }
    } catch (problem) {
      if (request === latest.current) {
        setError(
          problem instanceof TypeError || !(problem instanceof Error)
            ? "Không kết nối được backend."
            : problem.message,
        );
      }
    } finally {
      if (request === latest.current) setLoading(false);
    }
  }

  // the steps are asked for separately: if this fails, the result above still stands
  async function explain(body: FormData, request: number) {
    try {
      const response = await fetch(`${API}/explain`, { method: "POST", body });
      if (!response.ok) throw new Error(`Lỗi ${response.status}`);
      const data = (await response.json()) as Explanation;
      if (request === latest.current) setSteps(data);
    } catch {
      if (request === latest.current) setStepsError("Không lấy được các bước. Hãy khởi động lại backend.");
    }
  }

  return (
    <div className="flex min-h-svh flex-col">
      <SiteHeader />
      <main className="mx-auto flex w-full max-w-180 flex-col gap-8 px-4 pt-2 pb-12">
        <div className="flex flex-col gap-2">
          <h1 className="text-xl font-semibold">Nhận dạng chó, mèo, chim</h1>
          <p className="text-xs text-muted-foreground">
            {health ? health.model : offline ? "Backend chưa chạy" : "Đang kết nối backend…"}
          </p>
        </div>

        <Section
          icon={ImageIcon}
          title="Ảnh đầu vào"
          aside={
            health && (
              <Badge variant="outline">
                <span aria-hidden className="size-1.5 rounded-full bg-emerald-500" />
                chạy trên {health.device}
              </Badge>
            )
          }
        >
          <ImageDropzone preview={preview} fileName={fileName} onFile={predict} />
        </Section>

        {(steps || stepsError) && (
          <Section icon={StepsIcon} title="Từng bước xử lý">
            {steps ? (
              <StepExplorer steps={steps} />
            ) : (
              <Alert variant="destructive">
                <WarningCircleIcon />
                <AlertTitle>Có lỗi</AlertTitle>
                <AlertDescription>{stepsError}</AlertDescription>
              </Alert>
            )}
          </Section>
        )}

        <Section icon={ChartBarIcon} title="Kết quả">
          {error ? (
            <Alert variant="destructive">
              <WarningCircleIcon />
              <AlertTitle>Có lỗi</AlertTitle>
              <AlertDescription>{error}</AlertDescription>
            </Alert>
          ) : result ? (
            <PredictionCard result={result} />
          ) : (
            <div
              aria-live="polite"
              className="flex flex-col items-center gap-2 border border-dashed px-4 py-10 text-center text-muted-foreground"
            >
              {loading ? (
                <>
                  <Spinner className="size-7" />
                  <p className="text-sm">Đang dự đoán…</p>
                </>
              ) : (
                <>
                  <ImageSquareIcon className="size-7" />
                  <p className="text-sm">Chưa có kết quả</p>
                  <p className="text-xs">Chọn một ảnh để mô hình dự đoán.</p>
                </>
              )}
            </div>
          )}
        </Section>

        {result && result.top.length > 3 && (
          <Section icon={ListNumbersIcon} title={`Top ${result.top.length} trong 1.000 lớp ImageNet`}>
            <TopClasses top={result.top} />
          </Section>
        )}
      </main>
    </div>
  );
}
