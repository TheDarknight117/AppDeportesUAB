import { useEffect } from 'react';
import type { ReactNode } from 'react';
import { useThemeStore } from '../../shared/store/useThemeStore';

export const ThemeProvider = ({ children }: { children: ReactNode }) => {
  const isDark = useThemeStore((state) => state.isDark);

  useEffect(() => {
    if (isDark) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }, [isDark]);

  return <>{children}</>;
};
