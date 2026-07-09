import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router';
import { useEffect, useState } from 'react';
import { DisciplineUseCases } from '../../application/useCases/DisciplineUseCases';
import { Trophy, Download, X } from 'lucide-react';
import { cn } from '../../shared/utils/cn';
import { usePwaStore } from '../../shared/store/usePwaStore';

const disciplineConfig: Record<string, { icon?: any, image?: string, gradient: string, hoverBorder: string, iconBg: string }> = {
  baloncesto: {
    image: '/baloncesto.ico',
    gradient: 'from-orange-500 to-amber-500',
    hoverBorder: 'hover:border-orange-500 dark:hover:border-orange-400',
    iconBg: 'bg-orange-50 dark:bg-orange-950/20 text-orange-600 dark:text-orange-400'
  },
  futbol: {
    image: '/futbol.jpg',
    gradient: 'from-emerald-500 to-teal-500',
    hoverBorder: 'hover:border-emerald-500 dark:hover:border-emerald-400',
    iconBg: 'bg-emerald-50 dark:bg-emerald-950/20 text-emerald-600 dark:text-emerald-400'
  },
  voleibol: {
    image: '/voleybol.png',
    gradient: 'from-brand-blue-hover to-brand-green',
    hoverBorder: 'hover:border-brand-blue dark:hover:border-brand-green',
    iconBg: 'bg-blue-50 dark:bg-blue-950/20 text-brand-blue-hover dark:text-brand-green'
  }
};

export const Home = () => {
  const { data: disciplines, isLoading } = useQuery({
    queryKey: ['disciplines'],
    queryFn: DisciplineUseCases.getAllDisciplines
  });

  const { deferredPrompt } = usePwaStore();
  const [isIOS, setIsIOS] = useState(false);
  const [isStandalone, setIsStandalone] = useState(false);
  const [showManualInstructions, setShowManualInstructions] = useState(false);

  useEffect(() => {
    const userAgent = window.navigator.userAgent.toLowerCase();
    const ios = /iphone|ipad|ipod/.test(userAgent);
    const standalone = window.matchMedia('(display-mode: standalone)').matches || (window.navigator as any).standalone === true;
    
    setIsIOS(ios);
    setIsStandalone(standalone);
  }, []);

  const handleInstallClick = async () => {
    if (isIOS) {
      setShowManualInstructions(true);
      return;
    }

    if (deferredPrompt) {
      try {
        deferredPrompt.prompt();
        const { outcome } = await deferredPrompt.userChoice;
        console.log(`User response to install: ${outcome}`);
        if (outcome === 'accepted') {
          usePwaStore.getState().setDeferredPrompt(null);
          usePwaStore.getState().setShowInstallBanner(false);
        }
      } catch (err) {
        console.error("Failed to show native prompt:", err);
        setShowManualInstructions(true);
      }
    } else {
      // Fallback: show instructions modal
      setShowManualInstructions(true);
    }
  };

  if (isLoading) return <div className="p-8 text-center animate-pulse text-brand-blue dark:text-brand-green">Cargando disciplinas...</div>;

  return (
    <div className="max-w-4xl mx-auto space-y-10 py-4 md:py-8 animate-in fade-in duration-500">
      <div className="text-center space-y-4 px-4">
        <h1 className="text-3xl md:text-5xl font-extrabold tracking-tight text-slate-900 dark:text-white">
          Biblioteca Digital de <span className="bg-gradient-to-r from-brand-blue to-brand-green bg-clip-text text-transparent">Planificación Deportiva</span>
        </h1>
        <p className="text-base md:text-lg text-slate-500 dark:text-slate-400 max-w-2xl mx-auto leading-relaxed">
          Consulta y gestiona planificaciones estructuradas, cronogramas y dosificación de cargas para tus sesiones de entrenamiento.
        </p>
      </div>

      {/* Botón de Instalación Permanente en versión web móvil (Oculto en Standalone) */}
      {!isStandalone && (
        <div className="max-w-sm mx-auto px-4 md:hidden">
          <button 
            onClick={handleInstallClick}
            className="w-full bg-brand-blue hover:bg-brand-blue-hover text-white px-6 py-4 rounded-2xl font-extrabold text-sm flex items-center justify-center gap-2.5 shadow-lg shadow-brand-blue/15 hover:shadow-brand-blue/25 hover:translate-y-[-1px] active:scale-95 transition-all duration-200 cursor-pointer"
          >
            <Download className="w-5 h-5 text-brand-green animate-bounce" /> Instalar App en el Celular
          </button>
        </div>
      )}

      <div className="px-4 max-w-4xl mx-auto space-y-6 mt-4">
        <h2 className="text-xs font-extrabold uppercase tracking-wider text-slate-400 dark:text-slate-500 text-center tracking-widest">
          Selecciona una Disciplina
        </h2>
        <div className="grid grid-cols-2 md:grid-cols-3 gap-8 md:gap-12 justify-items-center">
          {disciplines?.map((discipline, idx) => {
            const config = disciplineConfig[discipline.id] || {
              gradient: 'from-slate-500 to-slate-400',
              hoverBorder: 'hover:border-slate-500',
              iconBg: 'bg-slate-100 dark:bg-slate-800'
            };

            return (
              <Link 
                key={discipline.id} 
                to={`/disciplinas/${discipline.id}`} 
                className={cn(
                  "flex flex-col items-center text-center group transition-all duration-300 w-full max-w-[160px] cursor-pointer select-none",
                  idx === 2 && "col-span-2 md:col-span-1" // Center the third discipline (Voleibol) on mobile
                )}
              >
                <div className={cn(
                  "w-24 h-24 md:w-28 md:h-28 rounded-3xl mb-3 transition-all duration-300 group-hover:scale-110 shadow-sm flex items-center justify-center overflow-hidden border border-slate-200/10 dark:border-slate-800/80 group-hover:border-brand-blue dark:group-hover:border-brand-green group-hover:shadow-lg group-hover:shadow-brand-blue/10 dark:group-hover:shadow-brand-green/10",
                  config.iconBg
                )}>
                  {config.image ? (
                    <img 
                      src={config.image} 
                      alt={discipline.nombre} 
                      className="w-16 h-16 md:w-20 md:h-20 object-contain"
                    />
                  ) : (
                    <Trophy className="w-10 h-10 text-slate-600" />
                  )}
                </div>
                <h3 className="text-base md:text-lg font-bold text-slate-800 dark:text-slate-200 group-hover:text-brand-blue dark:group-hover:text-brand-green transition-colors mt-1">
                  {discipline.nombre}
                </h3>
              </Link>
            );
          })}
        </div>
      </div>

      {/* Modal Guía de Instalación Manual */}
      {showManualInstructions && (
        <div 
          className="fixed inset-0 bg-black/85 flex items-center justify-center z-50 p-4 transition-opacity animate-in fade-in duration-200"
          onClick={() => setShowManualInstructions(false)}
        >
          <div 
            className="bg-[#001d3d] w-full max-w-sm rounded-3xl overflow-hidden shadow-2xl relative border border-slate-850 p-6 space-y-5"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Header */}
            <div className="flex justify-between items-center text-white pb-2 border-b border-slate-800">
              <span className="font-extrabold text-sm flex items-center gap-2">
                <Download className="w-4 h-4 text-brand-green" /> Guía de Instalación
              </span>
              <button 
                onClick={() => setShowManualInstructions(false)}
                className="p-1 hover:bg-slate-800 rounded-lg text-slate-400 hover:text-white cursor-pointer"
                aria-label="Cerrar instrucciones"
              >
                <X className="w-5 h-5" />
              </button>
            </div>
            
            {/* Instructions */}
            <div className="space-y-4 text-white text-xs leading-relaxed">
              {isIOS ? (
                <div className="space-y-3">
                  <p className="text-center text-slate-350">Sigue estos pasos en tu iPhone:</p>
                  <ol className="space-y-2.5 list-decimal pl-4 text-slate-200">
                    <li>Presiona el botón de <strong>Compartir 📤</strong> en la barra inferior de Safari.</li>
                    <li>Desplázate hacia abajo en el menú.</li>
                    <li>Selecciona la opción <strong>Agregar a pantalla de inicio ➕</strong>.</li>
                    <li>Confirma pulsando <strong>Agregar</strong> en la esquina superior derecha.</li>
                  </ol>
                </div>
              ) : (
                <div className="space-y-3">
                  <p className="text-center text-slate-355">Instalación manual desde el navegador:</p>
                  <ol className="space-y-2.5 list-decimal pl-4 text-slate-200">
                    <li>Pulsa el botón de opciones del navegador (los tres puntos <strong>⋮</strong> o <strong>☰</strong>).</li>
                    <li>Busca la opción que dice <strong>Instalar aplicación</strong> o <strong>Agregar a la pantalla principal</strong>.</li>
                    <li>Confirma la acción en la ventana emergente.</li>
                  </ol>
                </div>
              )}
            </div>

            {/* Close button */}
            <button
              onClick={() => setShowManualInstructions(false)}
              className="w-full bg-brand-green hover:bg-green-500 text-slate-900 font-bold text-xs py-3 rounded-xl active:scale-95 transition-transform cursor-pointer"
            >
              Entendido
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
