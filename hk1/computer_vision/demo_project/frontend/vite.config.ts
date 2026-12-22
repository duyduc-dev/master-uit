import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({
  plugins: [react(), tailwindcss()],
  resolve: { tsconfigPaths: true }, // the "@/..." imports of shadcn, see tsconfig.json
  // the backend only accepts requests from port 5173
  server: {
    port: 5173,
    strictPort: true,
    // For a browser on another computer: with VITE_API_URL=/api the page asks this server, which
    // passes the request to the backend, so only port 5173 has to be forwarded.
    proxy: { "/api": { target: "http://127.0.0.1:8000", rewrite: (path) => path.replace(/^\/api/, "") } },
  },
});
