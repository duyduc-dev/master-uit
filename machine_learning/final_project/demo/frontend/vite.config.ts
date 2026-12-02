import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// The FastAPI backend (demo/backend) listens on :8000; proxy API calls and gallery images to it.
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/api': 'http://127.0.0.1:8000',
      '/gallery': 'http://127.0.0.1:8000',
    },
  },
})
