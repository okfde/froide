import { defineConfig } from '@vuepo/core/config'

export default defineConfig({
  locales: ['en', 'de'],
  defaultLocale: 'en',
  outputDir: './frontend/locale',
  globPattern: './frontend/**/*.{js,ts,vue}'
})
