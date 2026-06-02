import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import icon from 'astro-icon';
import vue from '@astrojs/vue';

export default defineConfig({
  site: 'https://judoceria.com.br',
  output: 'static',
  integrations: [sitemap(), icon(), vue()],
});
