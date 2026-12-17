<template>
  <div class="publicbody-chooser mb-3">
    <p v-if="!showSearch">
      <button
        class="btn btn-sm btn-outline-secondary text-end"
        @click.prevent="showSearch = true"
      >
        {{ gettext('Search for public authorities') }}
      </button>
    </p>
    <div v-if="showSearch" class="form-search">
      <div class="input-group">
        <input
          v-model="search"
          type="search"
          class="search-public_bodies form-control"
          :placeholder="gettext('Ministry of...')"
          @keyup="triggerAutocomplete"
          @keydown.enter.prevent="triggerAutocomplete"
        />
        <button
          type="button"
          class="btn btn-outline-primary search-public_bodies-submit"
          @click="triggerAutocomplete"
        >
          <i class="fa fa-search" />
          {{ gettext('Search') }}
        </button>
      </div>
    </div>
    <div v-if="searching" class="search-spinner">
      <div class="spinner-border" role="status">
        <span class="visually-hidden">{{ gettext('Loading...') }}</span>
      </div>
    </div>
    <component :is="listView" :name="name" :scope="scope" :config="config" />
  </div>
</template>

<script>
import PBResultList from './pb-result-list'
import PBActionList from './pb-action-list'
import PBMultiList from './pb-multi-list'
import PBChooserMixin from './lib/pb-chooser-mixin'
import { translateMixin } from '@vuepo/core/vue'

export default {
  name: 'PublicbodyChooser',
  components: {
    resultList: PBResultList,
    actionList: PBActionList,
    multi: PBMultiList
  },
  mixins: [translateMixin, PBChooserMixin],
  props: {
    name: {
      type: String,
      required: true
    },
    scope: {
      type: String,
      required: true
    },
    defaultsearch: {
      type: String,
      default: ''
    },
    form: {
      type: Object,
      required: true
    },
    config: {
      type: Object,
      required: true
    },
    searchCollapsed: {
      type: Boolean,
      default: false
    },
    listView: {
      type: String,
      default: 'resultList'
    }
  },
  data() {
    return {
      search: this.defaultsearch,
      lastQuery: null,
      emptyResults: false,
      searching: false,
      showSearch: !this.searchCollapsed
    }
  },
  computed: {
    label() {
      if (this.publicBody) {
        return this.publicBody.name
      }
      return ''
    },
    publicBody() {
      return this.getPublicBodyByScope(this.scope)
    }
  },
  mounted() {
    if (this.defaultsearch && this.searchMeta === null) {
      this.triggerAutocomplete()
    }
  }
}
</script>
