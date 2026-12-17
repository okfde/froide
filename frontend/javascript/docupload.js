import { createAppWithProps } from './lib/vue-helper'

import { pinia } from './lib/pinia'

import AttachmentManager from './components/docupload/attachment-manager.vue'

document.addEventListener('DOMContentLoaded', async () => {
  const el = document.getElementById('attachment-manager')
  const app = await createAppWithProps(el, AttachmentManager)
  console.log('app', app)
  app.use(pinia)
  app.mount(el)
})
