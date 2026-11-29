<script setup lang="ts">
import { navbarData, seoData } from '~/data'

const aboutImage = '/about/dsc01037.jpg'
const aboutImageAlt =
  'A peace corner display with origami cranes and gentle decorations, from Manna’s work shared on peacecorner.jp.'

const { data: page } = await useAsyncData('about-page', () =>
  queryCollection('pages').path('/pages/about').first(),
)

const title = computed(() => page.value?.title ?? 'What is the Peace Corner?')
const description = computed(
  () =>
    page.value?.description ??
    'Manna’s invitation to create a peace corner at home or school—a quiet wish for peace in every heart.',
)

useHead({
  title: 'About',
  meta: [
    { name: 'description', content: description.value },
    { property: 'og:site_name', content: navbarData.homeTitle },
    { property: 'og:type', content: 'website' },
    {
      property: 'og:url',
      content: `${seoData.mySite}/about`,
    },
    {
      property: 'og:title',
      content: title.value,
    },
    {
      property: 'og:description',
      content: description.value,
    },
    {
      property: 'og:image',
      content: `${seoData.mySite}${aboutImage}`,
    },
    {
      name: 'twitter:card',
      content: 'summary_large_image',
    },
    {
      name: 'twitter:title',
      content: title.value,
    },
    {
      name: 'twitter:description',
      content: description.value,
    },
    {
      name: 'twitter:image',
      content: `${seoData.mySite}${aboutImage}`,
    },
  ],
  link: [
    {
      rel: 'canonical',
      href: `${seoData.mySite}/about`,
    },
  ],
})

defineOgImageComponent('Test', {
  headline: navbarData.homeTitle,
  title: title.value,
  description: description.value,
  link: aboutImage,
})
</script>

<template>
  <div class="py-8 px-6 container max-w-3xl mx-auto">
    <p class="text-sm text-zinc-600 dark:text-zinc-400 leading-relaxed mb-8">
      This site shares Manna’s message about peace;
      <a href="https://peacecorner.jp" class="underline underline-offset-2 hover:text-zinc-900 dark:hover:text-zinc-200">
        peacecorner.jp
      </a>
      is the movement’s home.
    </p>

    <h1 class="text-2xl sm:text-4xl font-bold text-black dark:text-zinc-100 mb-8">
      What is the Peace Corner?
    </h1>

    <figure class="mb-10">
      <NuxtImg
        :src="aboutImage"
        width="1024"
        height="683"
        sizes="(max-width: 768px) 100vw, 672px"
        quality="80"
        class="rounded-lg w-full h-auto"
        :alt="aboutImageAlt"
      />
      <figcaption class="mt-3 text-sm text-zinc-600 dark:text-zinc-400">
        Photograph and letter from
        <a href="https://peacecorner.jp/about" class="underline underline-offset-2">peacecorner.jp</a>
        / Manna (Marten Sale Brouwer).
      </figcaption>
    </figure>

    <div
      class="prose prose-sm sm:prose-base md:prose-lg prose-zinc dark:prose-invert max-w-none prose-a:no-underline prose-a:underline-offset-2 hover:prose-a:underline"
    >
      <ContentRenderer v-if="page" :value="page">
        <template #empty>
          <p>No content found.</p>
        </template>
      </ContentRenderer>
    </div>
  </div>
</template>