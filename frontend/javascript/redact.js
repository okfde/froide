import { createAppWithProps } from './lib/vue-helper'

import PdfRedaction from './components/redaction/pdf-redaction'

export async function createRedaction(selector) {
  const app = await createAppWithProps(selector, PdfRedaction)
  app.mount(selector)
}

document.addEventListener('DOMContentLoaded', function () {
  createRedaction('#redact')
})
