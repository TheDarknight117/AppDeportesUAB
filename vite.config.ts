import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { VitePWA } from 'vite-plugin-pwa'
import fs from 'fs'
import path from 'path'

const now = Date.now()

function generateVersionJson() {
  return {
    name: 'generate-version-json',
    buildStart() {
      const versionFile = path.resolve(__dirname, 'public/version.json')
      fs.writeFileSync(versionFile, JSON.stringify({ version: now }, null, 2))
    }
  }
}

export default defineConfig({
  define: {
    __BUILD_TIMESTAMP__: now
  },
  plugins: [
    generateVersionJson(),
    react(),
    tailwindcss(),
    VitePWA({
      registerType: 'autoUpdate',
      includeAssets: ['favicon.ico', 'apple-touch-icon.png', 'favicon.svg', 'version.json'],
      workbox: {
        cleanupOutdatedCaches: true,
        skipWaiting: true,
        clientsClaim: true,
        navigateFallback: '/index.html'
      },
      manifest: {
        name: 'Biblioteca Deportiva UAB',
        short_name: 'DeportesUAB',
        description: 'Biblioteca digital interactiva de planificación deportiva de la UAB',
        theme_color: '#003265',
        background_color: '#001122',
        display: 'standalone',
        orientation: 'portrait',
        icons: [
          {
            src: 'pwa-192x192.png',
            sizes: '192x192',
            type: 'image/png',
            purpose: 'any'
          },
          {
            src: 'pwa-512x512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'any'
          },
          {
            src: 'pwa-192x192.png',
            sizes: '192x192',
            type: 'image/png',
            purpose: 'maskable'
          },
          {
            src: 'pwa-512x512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'maskable'
          }
        ]
      }
    })
  ],
})
