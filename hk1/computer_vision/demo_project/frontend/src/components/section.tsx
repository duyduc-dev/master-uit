import type { Icon } from "@phosphor-icons/react";
import type { PropsWithChildren, ReactNode } from "react";

/** A titled block of the page: icon and name on the left, an optional note on the right. */
export function Section({
  icon: TitleIcon,
  title,
  aside,
  children,
}: PropsWithChildren<{ icon: Icon; title: string; aside?: ReactNode }>) {
  return (
    <section className="flex flex-col gap-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="flex items-center gap-2 text-sm">
          <TitleIcon className="size-5" />
          {title}
        </h2>
        {aside}
      </div>
      {children}
    </section>
  );
}
