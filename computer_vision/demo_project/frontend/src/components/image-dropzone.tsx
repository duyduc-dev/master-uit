import { UploadSimpleIcon } from "@phosphor-icons/react/dist/csr/UploadSimple";
import { useState } from "react";
import { buttonVariants } from "@/components/ui/button";
import { cn } from "@/lib/utils";

/** Click or drop to choose an image. Shows the chosen one. */
export function ImageDropzone({
  preview,
  fileName,
  onFile,
}: {
  preview: string | null;
  fileName: string;
  onFile: (file: File | undefined) => void;
}) {
  const [dragging, setDragging] = useState(false);

  return (
    <label
      className={cn(
        "flex cursor-pointer flex-col border border-dashed text-center transition-colors",
        "hover:bg-accent/50 has-focus-visible:border-ring has-focus-visible:ring-1 has-focus-visible:ring-ring/50",
        dragging && "border-ring bg-accent",
      )}
      onDragOver={(event) => {
        event.preventDefault();
        setDragging(true);
      }}
      onDragLeave={(event) => {
        // moving over a child element also fires this event
        if (!event.currentTarget.contains(event.relatedTarget as Node | null)) setDragging(false);
      }}
      onDrop={(event) => {
        event.preventDefault();
        setDragging(false);
        onFile(event.dataTransfer.files[0]);
      }}
    >
      <input
        type="file"
        accept="image/*"
        className="sr-only"
        onChange={(event) => {
          onFile(event.target.files?.[0]);
          event.target.value = ""; // so that the same file can be chosen again
        }}
      />
      {preview ? (
        <>
          <div className="flex justify-center p-3">
            <img src={preview} alt="Ảnh đã chọn" className="max-h-72 max-w-full object-contain" />
          </div>
          <div className="flex items-center justify-between gap-3 border-t border-dashed px-3 py-2">
            <span className="min-w-0 truncate text-xs text-muted-foreground">{fileName}</span>
            <span className={buttonVariants({ variant: "outline", size: "sm" })}>
              <UploadSimpleIcon /> Chọn ảnh khác
            </span>
          </div>
        </>
      ) : (
        <div className="flex flex-col items-center gap-2 px-4 py-12">
          <UploadSimpleIcon className="size-7 text-muted-foreground" />
          <span className="text-sm">Chọn ảnh hoặc kéo thả vào đây</span>
          <span className="text-xs text-muted-foreground">Ảnh tối đa 10 MB</span>
        </div>
      )}
    </label>
  );
}
