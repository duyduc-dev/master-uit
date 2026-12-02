import { File, Paths } from 'expo-file-system';
import { createContext, useContext, useState, type PropsWithChildren } from 'react';
import { useColorScheme } from 'react-native';

// The colors of ../../../frontend/src/index.css (its oklch values written as hex).
const light = {
  background: '#ffffff',
  foreground: '#0a0a0a',
  card: '#ffffff',
  muted: '#f5f5f5',
  mutedForeground: '#737373',
  accent: '#f5f5f5',
  border: '#e5e5e5',
  cardRing: 'rgba(10,10,10,0.1)',
  buttonBackground: '#ffffff',
  destructive: '#e7000b',
  online: '#00bc7d',
};
const dark: typeof light = {
  background: '#0a0a0a',
  foreground: '#fafafa',
  card: '#171717',
  muted: '#262626',
  mutedForeground: '#a1a1a1',
  accent: '#262626',
  border: 'rgba(255,255,255,0.1)',
  cardRing: 'rgba(250,250,250,0.1)',
  buttonBackground: 'rgba(255,255,255,0.05)',
  destructive: '#ff6467',
  online: '#00bc7d',
};

export type Colors = typeof light;

const ThemeContext = createContext({ colors: light, isDark: false, toggleTheme: () => {} });
export const useTheme = () => useContext(ThemeContext);

const storage = () => new File(Paths.document, 'theme.txt');

function storedTheme(): string | null {
  try {
    const file = storage();
    return file.exists ? file.textSync() : null;
  } catch {
    return null;
  }
}

/** Follows the phone's setting until the user presses the toggle; the choice is remembered. */
export function ThemeProvider({ children }: PropsWithChildren) {
  const system = useColorScheme();
  const [chosen, setChosen] = useState(storedTheme);
  const isDark = chosen ? chosen === 'dark' : system === 'dark';

  function toggleTheme() {
    const next = isDark ? 'light' : 'dark';
    setChosen(next);
    Promise.resolve()
      .then(() => storage().write(next))
      .catch(() => {}); // not remembering the theme is harmless
  }

  return (
    <ThemeContext.Provider value={{ colors: isDark ? dark : light, isDark, toggleTheme }}>
      {children}
    </ThemeContext.Provider>
  );
}
