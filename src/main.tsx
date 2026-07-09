import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import { App } from './app/App'
import { usePwaStore } from './shared/store/usePwaStore'

// Listen for PWA installation capability
window.addEventListener('beforeinstallprompt', (e) => {
  e.preventDefault();
  usePwaStore.getState().setDeferredPrompt(e);
});

window.addEventListener('appinstalled', () => {
  usePwaStore.getState().setDeferredPrompt(null);
  usePwaStore.getState().setShowInstallBanner(false);
});

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
