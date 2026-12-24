import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    host: true,
    allowedHosts: true,
    port: 5174,
    proxy: {
      '/api': { target: 'http://localhost:5290', changeOrigin: true },
      '/images': { target: 'http://localhost:5290', changeOrigin: true },
      '/hubs': { target: 'http://localhost:5290', changeOrigin: true, ws: true },
    },
  },
})
