import { create } from 'zustand';

interface PwaState {
  deferredPrompt: any;
  showInstallBanner: boolean;
  setDeferredPrompt: (prompt: any) => void;
  setShowInstallBanner: (show: boolean) => void;
  dismissBanner: () => void;
}

export const usePwaStore = create<PwaState>((set) => ({
  deferredPrompt: null,
  showInstallBanner: false,
  setDeferredPrompt: (prompt) => set({ deferredPrompt: prompt, showInstallBanner: true }),
  setShowInstallBanner: (show) => set({ showInstallBanner: show }),
  dismissBanner: () => set({ showInstallBanner: false })
}));
