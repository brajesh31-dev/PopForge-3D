import tailwindcss from '@tailwindcss/postcss';
import { cloudflare } from '@cloudflare/vite-plugin';
import vinext from 'vinext';
import { defineConfig } from 'vite';

export default defineConfig({
  css: { postcss: { plugins: [tailwindcss()] } },
  plugins: [
    vinext(),
    cloudflare({
      viteEnvironment: { name: 'rsc', childEnvironments: ['ssr'] },
      config: {
        name: 'popforge-3d',
        main: 'vinext/server/fetch-handler',
        compatibility_date: '2026-05-15',
        compatibility_flags: ['nodejs_compat'],
      },
    }),
  ],
});
