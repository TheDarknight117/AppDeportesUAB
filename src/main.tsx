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

// Configure active PWA auto-update mechanism
const updateSW = registerSW({
  immediate: true,
  onNeedRefresh() {
    // Force immediate activation of the new Service Worker
    updateSW(true);
  },
  onRegisteredSW(_swUrl, r) {
    if (!r) return;
    
    // Periodically check for updates every 15 minutes
    setInterval(() => {
      r.update();
    }, 15 * 60 * 1000);

    // Check for updates when the app regains focus or visibility
    document.addEventListener('visibilitychange', () => {
      if (document.visibilityState === 'visible') {
        r.update();
      }
    });

    window.addEventListener('focus', () => {
      r.update();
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
