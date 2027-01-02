<script setup lang="ts">
import UProseA from '@nuxt/ui/components/prose/A.vue'

const props = defineProps<{ href?: string, target?: '_blank' | '_parent' | '_self' | '_top' | null }>()

// Tautan halaman diberi garis miring oleh nuxt.config; berkas unduhan (/unduhan/x.docx) tidak boleh ikut
const isFile = computed(() => /\.[a-z0-9]+$/i.test(props.href || ''))
</script>

<template>
  <UProseA
    :href="href"
    :target="target"
    :trailing-slash="isFile ? 'remove' : undefined"
  >
    <slot />
  </UProseA>
</template>
