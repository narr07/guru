<script setup lang="ts">
import { useClipboard } from '@vueuse/core'

const route = useRoute()
const toast = useToast()
const { copy, copied } = useClipboard()
const site = useSiteConfig()

// Alamat halaman berakhiran garis miring, berkas mentahnya tidak
const rawPath = computed(() => `/raw${route.path.replace(/\/$/, '')}.md`)
const mdPath = computed(() => `${site.url}${rawPath.value}`)

const items = [
  {
    label: 'Salin tautan Markdown',
    icon: 'i-lucide-link',
    onSelect() {
      copy(mdPath.value)
      toast.add({
        title: 'Tersalin ke papan klip',
        icon: 'i-lucide-check-circle'
      })
    }
  },
  {
    label: 'Lihat sebagai Markdown',
    icon: 'i-simple-icons:markdown',
    target: '_blank',
    to: rawPath.value,
    trailingSlash: 'remove' as const
  },
  {
    label: 'Buka di ChatGPT',
    icon: 'i-simple-icons:openai',
    target: '_blank',
    to: `https://chatgpt.com/?hints=search&q=${encodeURIComponent(`Baca ${mdPath.value} supaya saya bisa bertanya tentang isinya.`)}`
  },
  {
    label: 'Buka di Claude',
    icon: 'i-simple-icons:anthropic',
    target: '_blank',
    to: `https://claude.ai/new?q=${encodeURIComponent(`Baca ${mdPath.value} supaya saya bisa bertanya tentang isinya.`)}`
  }
]

async function copyPage() {
  copy(await $fetch<string>(rawPath.value))
}
</script>

<template>
  <UFieldGroup>
    <UButton
      label="Salin halaman"
      :icon="copied ? 'i-lucide-copy-check' : 'i-lucide-copy'"
      color="neutral"
      variant="outline"
      :ui="{
        leadingIcon: [copied ? 'text-primary' : 'text-neutral', 'size-3.5']
      }"
      @click="copyPage"
    />
    <UDropdownMenu
      :items="items"
      :content="{
        align: 'end',
        side: 'bottom',
        sideOffset: 8
      }"
      :ui="{
        content: 'w-48'
      }"
    >
      <UButton
        icon="i-lucide-chevron-down"
        size="sm"
        color="neutral"
        variant="outline"
        aria-label="Buka menu salin"
      />
    </UDropdownMenu>
  </UFieldGroup>
</template>
