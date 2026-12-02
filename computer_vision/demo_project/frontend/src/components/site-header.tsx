import { ArticleIcon } from "@phosphor-icons/react/dist/csr/Article";
import { GithubLogoIcon } from "@phosphor-icons/react/dist/csr/GithubLogo";
import { MoonIcon } from "@phosphor-icons/react/dist/csr/Moon";
import { SunIcon } from "@phosphor-icons/react/dist/csr/Sun";
import { Button } from "@/components/ui/button";
import { useTheme } from "@/hooks/use-theme";

const LINKS = [
  { label: "Bài báo", href: "https://arxiv.org/abs/2307.09283", Icon: ArticleIcon },
  { label: "GitHub", href: "https://github.com/THU-MIG/RepViT", Icon: GithubLogoIcon },
];

export function SiteHeader() {
  const { isDark, toggleTheme } = useTheme();

  return (
    <header className="flex h-16 shrink-0 items-center justify-between gap-2 px-4">
      <a href="/" className="flex items-center gap-2 text-xs font-semibold">
        <img src="/favicon.svg" alt="" width={24} height={24} className="size-6" />
        RepViT Studio
      </a>
      <div className="flex items-center gap-0.5">
        <nav aria-label="Liên kết về RepViT" className="flex items-center gap-0.5">
          {LINKS.map(({ label, href, Icon }) => (
            <a
              key={href}
              href={href}
              target="_blank"
              rel="noreferrer"
              aria-label={`${label} (mở trong tab mới)`}
              className="flex h-7 items-center gap-1.5 px-1.5 text-sm text-muted-foreground transition-colors hover:bg-accent hover:text-foreground"
            >
              <Icon className="size-4 shrink-0" />
              <span className="hidden sm:inline">{label}</span>
            </a>
          ))}
        </nav>
        <Button variant="ghost" size="icon" onClick={toggleTheme} aria-label="Đổi giao diện sáng, tối">
          {isDark ? <MoonIcon /> : <SunIcon />}
        </Button>
      </div>
    </header>
  );
}
