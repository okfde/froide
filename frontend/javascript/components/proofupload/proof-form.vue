<template>
  <div>
    <p>
      {{
        gettext(
          'You usually do not need to prove your identity! This is only required in rare cases, for example when requesting information about yourself or to prove you are a journalist.'
        )
      }}
    </p>
    <template v-if="formFields.proof?.choices.length">
      <div class="mb-3 mt-3">
        <label
          class="fw-bold form-label"
          :class="{
            'field-required': proofRequired
          }"
          for="id_proof"
          >{{ formFields.proof.label }}</label
        >
        <select
          name="proof"
          class="form-select"
          id="id_proof"
          v-model="proof"
          :disabled="!!proofImage"
          :required="proofRequired"
        >
          <option
            v-for="option in formFields.proof.choices"
            :key="option.value"
            :value="option.value"
          >
            {{ option.label }}
          </option>
        </select>
      </div>
      <div class="text-center fw-bold">
        {{ gettext('or upload a new proof') }}
      </div>
    </template>

    <div class="mb-3 mt-3">
      <label
        class="fw-bold form-label"
        :class="{
          'field-required': proofImageRequired
        }"
        for="id_proof_name"
        >{{ formFields.proof_name.label }}</label
      >
      <input
        type="text"
        name="proof_name"
        class="form-control"
        maxlength="255"
        id="id_proof_name"
        aria-describedby="id_proof_name_helptext"
        :disabled="!!proof"
        :required="proofImageRequired"
      />

      <div id="id_proof_name_helptext" class="form-text">
        {{ formFields.proof_name.help_text }}
      </div>
    </div>

    <div class="mb-3">
      <label
        class="fw-bold form-label"
        :class="{
          'field-required': proofImageRequired
        }"
        for="id_proof_image"
        >{{ formFields.proof_image.label }}</label
      >
      <ProofUpload
        name="proof_image"
        :disabled="!!proof"
        :required="proofImageRequired"
        @input="(image) => (proofImage = image)"
      />
    </div>

    <div class="mb-3">
      <div class="form-check">
        <input
          type="checkbox"
          name="proof_store"
          class="form-check-input"
          :disabled="!!proof"
          id="id_proof_store"
          aria-describedby="id_proof_store_helptext"
        />
        <label class="form-check-label fw-bold" for="id_proof_store">
          {{ formFields.proof_store.label }}
        </label>
        <div
          id="id_proof_store_helptext"
          class="form-text"
          v-html="formFields.proof_store.help_text"
        ></div>
      </div>
    </div>
  </div>
</template>

<script>
import { translateMixin } from '@vuepo/core/vue'

import ProofUpload from './proof-upload.vue'

export default {
  name: 'ProofForm',
  components: {
    ProofUpload
  },
  mixins: [translateMixin],
  props: {
    form: {
      type: Object,
      required: true
    },
    required: {
      type: Boolean,
      default: false
    }
  },
  emits: ['update'],
  data() {
    return {
      proof:
        this.form.fields.proof?.value ||
        this.form.fields.proof?.initial ||
        null,
      proofImage: null
    }
  },
  computed: {
    proofRequired() {
      return this.required && !this.proofImage
    },
    proofImageRequired() {
      return this.required && !this.proof
    },
    formFields() {
      return this.form.fields
    }
  },
  methods: {
    update() {
      if (this.proof) {
        this.$emit('update', { proof: this.proof, image: null })
      } else if (this.proofImage) {
        this.$emit('update', { proof: null, image: this.proofImage })
      } else {
        this.$emit('update', null)
      }
    }
  },
  watch: {
    proof() {
      this.update()
    },
    proofImage() {
      this.update()
    }
  }
}
</script>
