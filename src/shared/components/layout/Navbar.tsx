import { Menu, Moon, Sun } from 'lucide-react';
import { useThemeStore } from '../../store/useThemeStore';
import { useUiStore } from '../../store/useUiStore';

export const Navbar = () => {
  const { isDark, toggleTheme } = useThemeStore();
  const { toggleMobileSidebar } = useUiStore();

  return (
    <header className="h-16 border-b border-slate-200 dark:border-slate-800 bg-white dark:bg-bg-dark-card flex items-center justify-between px-4 md:px-6 sticky top-0 z-30 md:ml-64 transition-colors duration-300">
      <div className="flex items-center gap-2">
        <button 
          onClick={toggleMobileSidebar}
          className="md:hidden p-2 text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-850 rounded-lg transition-colors"
          aria-label="Abrir menú de navegación"
        >
          <Menu className="w-6 h-6" />
        </button>
        {/* Cabecera Móvil - Logo horizontal visible en móviles sin texto SportPlan */}
        <div className="flex items-center md:hidden">
          <img 
            src="/logo.jpg" 
            alt="Logo Ciencias de la Actividad Física y Deportes" 
            className="h-9 w-auto max-w-[190px] object-contain" 
          />
        </div>
      </div>
      
      <div className="flex items-center">
        <button 
          onClick={toggleTheme} 
          className="p-2 text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 rounded-xl transition-colors"
          aria-label="Alternar modo oscuro"
        >
          {isDark ? <Sun className="w-5 h-5 text-amber-500" /> : <Moon className="w-5 h-5 text-slate-600" />}
        </button>
      </div>
    </header>
  );
};
