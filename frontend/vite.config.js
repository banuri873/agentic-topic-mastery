import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Dev: forward /api to the Flask server so the browser sees a single origin.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/api": "http://localhost:5001",
    },
  },
});
