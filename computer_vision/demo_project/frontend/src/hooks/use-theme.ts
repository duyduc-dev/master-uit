import { useState } from "react";

const STORAGE_KEY = "repvit-demo-theme"; // index.html reads it too

/** Light or dark: the `.dark` class on <html> switches the CSS variables of index.css. */
export function useTheme() {
  const [isDark, setIsDark] = useState(() => document.documentElement.classList.contains("dark"));

  function toggleTheme() {
    const next = !isDark;
    localStorage.setItem(STORAGE_KEY, next ? "dark" : "light");
    document.documentElement.classList.toggle("dark", next);
    setIsDark(next);
  }

  return { isDark, toggleTheme };
}
