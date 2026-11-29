import { defineCollection, defineContentConfig } from '@nuxt/content'
import { asRobotsCollection } from '@nuxtjs/robots/content'
import { asSitemapCollection } from '@nuxtjs/sitemap/content'
import { asOgImageCollection } from 'nuxt-og-image/content'

const postsSource = {
  type: 'page' as const,
  source: 'blogs/**',
}

const pagesSource = {
  type: 'page' as const,
  source: 'pages/**',
}

export default defineContentConfig({
  collections: {
    posts: defineCollection({
      ...asRobotsCollection(postsSource),
      ...asSitemapCollection(postsSource),
      ...asOgImageCollection(postsSource),
    }),
    pages: defineCollection({
      ...asRobotsCollection(pagesSource),
      ...asOgImageCollection(pagesSource),
    }),
  },
})