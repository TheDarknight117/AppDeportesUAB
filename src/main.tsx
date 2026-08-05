import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import { App } from './app/App'
import { usePwaStore } from './shared/store/usePwaStore'
import { registerSW } from 'virtual:pwa-register'

// Listen for PWA installation capability
window.addEventListener('beforeinstallprompt', (e) => {
  e.preventDefault();
  usePwaStore.getState().setDeferredPrompt(e);
});

window.addEventListener('appinstalled', () => {
  usePwaStore.getState().setDeferredPrompt(null);
  usePwaStore.getState().setShowInstallBanner(false);
});

// Force Hard Cache Bust if server build timestamp is newer than current JS bundle
async function checkVersionForce() {
  try {
    const res = await fetch(`/version.json?t=${Date.now()}`, {
      headers: { 'Cache-Control': 'no-cache, no-store, must-revalidate' }
    });
    if (res.ok) {
      const data = await res.json();
      if (data.version && typeof __BUILD_TIMESTAMP__ !== 'undefined' && data.version > __BUILD_TIMESTAMP__) {
        console.log('[PWA] Nueva versión detectada en el servidor. Limpiando caché y forzando actualización...');
        
        // 1. Unregister all service workers
        if ('serviceWorker' in navigator) {
          const registrations = await navigator.serviceWorker.getRegistrations();
          for (const registration of registrations) {
            await registration.unregister();
          }
        }
        
        // 2. Delete all caches in storage
        if ('caches' in window) {
          const keys = await caches.keys();
          await Promise.all(keys.map(k => caches.delete(k)));
        }

        // 3. Reload from server
        window.location.reload();
        return true;
      }
    }
  } catch (err) {
    console.warn('[PWA] Error verificando versión:', err);
  }
  return false;
}

// Run version check immediately on startup
checkVersionForce();

// Configure active PWA auto-update mechanism
const updateSW = registerSW({
  immediate: true,
  onNeedRefresh() {
    updateSW(true);
  },
  onRegisteredSW(_swUrl, r) {
    if (!r) return;
    
    // Check for updates every 5 minutes
    setInterval(() => {
      checkVersionForce().then(updated => {
        if (!updated) r.update();
      });
    }, 5 * 60 * 1000);

    // Check for updates when app regains focus or visibility
    document.addEventListener('visibilitychange', () => {
      if (document.visibilityState === 'visible') {
        checkVersionForce().then(updated => {
          if (!updated) r.update();
        });
      }
    });

    window.addEventListener('focus', () => {
      checkVersionForce().then(updated => {
        if (!updated) r.update();
      });
    });
  }
});

// Reload page automatically when the new service worker takes control
let refreshing = false;
if ('serviceWorker' in navigator) {
  navigator.serviceWorker.addEventListener('controllerchange', () => {
    if (!refreshing) {
      refreshing = true;
      window.location.reload();
    }
  });
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
