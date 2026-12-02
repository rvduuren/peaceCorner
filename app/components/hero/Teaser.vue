<script setup lang="ts">
import type { BlogPost } from '~/types/blog'
import { pickHeroTeaserPost } from '~/utils/hero-teaser-pick'

const props = defineProps<{
  seed: string
}>()

const { data } = await useAsyncData(`hero-teaser-${props.seed}`, () => queryCollection('posts').all())

const featured = computed(() => {
  const pool =
    data.value
      ?.filter((article) => {
        const meta = article.meta as unknown as BlogPost
        if (!meta.published) {
          return false
        }
        const image = meta.image
        return typeof image === 'string' && image.trim().length > 0
      })
      .map((article) => {
        const meta = article.meta as unknown as BlogPost
        return {
          path: article.path,
          title: article.title || 'Untitled',
          image: meta.image,
          alt: meta.alt?.trim() ? meta.alt : article.title || '',
        }
      }) ?? []

  return pickHeroTeaserPost(props.seed, pool)
})
</script>

<template>
  <NuxtLink
    v-if="featured"
    :to="featured.path"
    :aria-label="featured.title"
    class="group mx-auto block aspect-square w-full max-w-sm sm:mx-0 sm:max-w-xs"
  >
    <NuxtImg
      class="h-full w-full rounded-2xl object-cover shadow-lg transition-all duration-500 group-hover:scale-[1.02]"
      width="400"
      height="400"
      :src="featured.image"
      :alt="featured.alt"
    />
  </NuxtLink>
</template>