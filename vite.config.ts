import { defineConfig } from "vite";
import tsConfigPaths from "vite-tsconfig-paths";
import tailwindcss from "@tailwindcss/vite";
import { tanstackStart } from "@tanstack/react-start/plugin/vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [
    tanstackStart({
      server: {
        preset: "vercel",
        entry: "server"
      }
    }),
    react(),
    tsConfigPaths({
      projects: ["./tsconfig.json"],
    }),
    tailwindcss()
  ],
});
