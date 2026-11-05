import { createAppWithProps } from './lib/vue-helper'

import GeoMatcher from './components/geomatch/geo-matcher.vue'

async function createGeoMatcher(element) {
  ;(await createAppWithProps(element, GeoMatcher)).mount(element)
}

document.addEventListener('DOMContentLoaded', function () {
  const el = document.querySelector('#geomatch-component')
  if (el) {
    createGeoMatcher(el)
  }
})
