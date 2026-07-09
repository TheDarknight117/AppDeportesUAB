import { NavLink } from 'react-router';
import { Trophy, Search, X } from 'lucide-react';
import { cn } from '../../utils/cn';
import { useUiStore } from '../../store/useUiStore';

export const Sidebar = () => {
  const { isMobileSidebarOpen, closeMobileSidebar } = useUiStore();

  const links = [
    { to: '/', icon: Trophy, label: 'Disciplinas' },
    { to: '/buscar', icon: Search, label: 'Buscar' },
  ];

  const sidebarContent = (
    <div className="w-64 h-full bg-white dark:bg-bg-dark-card border-r border-slate-200 dark:border-slate-800 flex flex-col p-6 transition-colors duration-300">
      {/* Container del Logo Horizontal Integro sin texto duplicado */}
      <div className="flex items-center justify-between mb-8">
        <div className="w-full pr-2">
          <img 
            src="/logo.jpg" 
            alt="Logo Ciencias de la Actividad Física y Deportes" 
            className="h-11 w-auto max-w-full object-contain"
          />
        </div>
        <button 
          onClick={closeMobileSidebar}
          className="md:hidden p-2 text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-850 rounded-lg"
          aria-label="Cerrar menú de navegación"
        >
          <X className="w-5 h-5" />
        </button>
      </div>
      <nav className="flex-1 space-y-2">
        {links.map((link) => (
          <NavLink 
            key={link.to} 
            to={link.to} 
            onClick={closeMobileSidebar}
            className={({ isActive }: { isActive: boolean }) => cn(
              "flex items-center gap-3 px-4 py-3 rounded-xl transition-all font-medium text-sm",
              isActive 
                ? "bg-brand-blue text-white dark:bg-brand-green dark:text-slate-900 shadow-md" 
                : "text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800"
            )}
          >
            <link.icon className="w-5 h-5" />
            {link.label}
          </NavLink>
        ))}
      </nav>
    </div>
  );

  return (
    <>
      {/* Desktop Sidebar */}
      <aside className="w-64 h-screen fixed top-0 left-0 hidden md:flex flex-col z-20">
        {sidebarContent}
      </aside>

      {/* Mobile Drawer Overlay */}
      {isMobileSidebarOpen && (
        <div 
          className="fixed inset-0 bg-black/50 z-40 md:hidden transition-opacity duration-300"
          onClick={closeMobileSidebar}
        />
      )}

      {/* Mobile Drawer Sidebar */}
      <aside className={cn(
        "fixed top-0 left-0 h-screen z-50 md:hidden transition-transform duration-300 transform",
        isMobileSidebarOpen ? "translate-x-0" : "-translate-x-full"
      )}>
        {sidebarContent}
      </aside>
    </>
  );
};
