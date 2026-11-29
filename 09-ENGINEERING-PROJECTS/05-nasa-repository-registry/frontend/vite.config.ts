import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// The API runs on 8080; the dev server proxies /api so the browser never needs
// CORS and the frontend can be served from any port.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8080',
        changeOrigin: true,
      },
    },
  },
  preview: { port: 4173 },
})
