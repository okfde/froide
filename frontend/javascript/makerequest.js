import { createAppWithProps } from './lib/vue-helper'

import store from './store'

import RequestPage from './components/makerequest/request-page.vue'

async function createRequestPage(selector) {
  ;(await createAppWithProps(selector, RequestPage)).use(store).mount(selector)
}

createRequestPage('#make-request')

export default {
  createRequestPage
}
