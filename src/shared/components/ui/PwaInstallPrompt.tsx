import { useEffect, useState } from 'react';
import { usePwaStore } from '../../store/usePwaStore';
import { Download, X, Share2 } from 'lucide-react';

export const PwaInstallPrompt = () => {
  const { deferredPrompt, showInstallBanner, dismissBanner } = usePwaStore();
  const [isIOS, setIsIOS] = useState(false);
  const [isStandalone, setIsStandalone] = useState(false);
  const [showManualInstructions, setShowManualInstructions] = useState(false);

  useEffect(() => {
    const userAgent = window.navigator.userAgent.toLowerCase();
    const ios = /iphone|ipad|ipod/.test(userAgent);
    const standalone = window.matchMedia('(display-mode: standalone)').matches || (window.navigator as any).standalone === true;
    
    setIsIOS(ios);
    setIsStandalone(standalone);

    // Show floating banner automatically for non-standalone mobile devices
    if (!standalone && (ios || deferredPrompt)) {
      usePwaStore.getState().setShowInstallBanner(true);
    }
  }, [deferredPrompt]);

  if (isStandalone) return null;
  if (!showInstallBanner) return null;

  const handleInstallClick = async () => {
    if (isIOS) {
      setShowManualInstructions(true);
      return;
    }

    if (deferredPrompt) {
      try {
        deferredPrompt.prompt();
        const { outcome } = await deferredPrompt.userChoice;
        console.log(`User response to install: {outcome}`);
        if (outcome === 'accepted') {
          usePwaStore.getState().setDeferredPrompt(null);
          usePwaStore.getState().setShowInstallBanner(false);
        }
      } catch (err) {
        console.error("Floating banner install trigger failed:", err);
        setShowManualInstructions(true);
      }
    } else {
      setShowManualInstructions(true);
    }
  };

  return (
    <>
      <div className="fixed bottom-4 left-4 right-4 z-50 md:hidden bg-[#001d3d] text-white p-4 rounded-2xl shadow-2xl border border-slate-800 flex items-center justify-between gap-4 animate-in slide-in-from-bottom-5 duration-300">
        {isIOS ? (
          <div className="flex-1 flex items-start gap-3">
            <div className="p-2.5 bg-brand-blue rounded-xl shrink-0">
              <Share2 className="w-5 h-5 text-brand-green" />
            </div>
            <div className="space-y-1">
              <h4 className="text-xs font-bold">Instala DeportesUAB en iPhone</h4>
              <p className="text-2xs text-slate-300 leading-normal">
                Pulsa el botón <strong className="text-brand-green">Compartir 📤</strong> abajo y elige <strong className="text-brand-green">Agregar a pantalla de inicio ➕</strong>.
              </p>
            </div>
          </div>
        ) : (
          <div className="flex-1 flex items-center gap-3">
            <div className="p-2.5 bg-brand-blue rounded-xl shrink-0">
              <Download className="w-5 h-5 text-brand-green" />
            </div>
            <div>
              <h4 className="text-xs font-bold">Instalar DeportesUAB</h4>
              <p className="text-2xs text-slate-400">Accede directamente desde tu pantalla de inicio.</p>
            </div>
          </div>
        )}

        <div className="flex items-center gap-2 shrink-0">
          <button
            onClick={handleInstallClick}
            className="bg-brand-green text-slate-900 px-4 py-2 rounded-xl text-xs font-bold active:scale-95 transition-transform"
          >
            {isIOS ? 'Ver Cómo' : 'Instalar'}
          </button>
          <button
            onClick={dismissBanner}
            className="p-2 text-slate-400 hover:text-white transition-colors"
            aria-label="Cerrar banner de instalación"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Modal Guía de Instalación Manual para banner flotante */}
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
    </>
  );
};
