import { Feed } from 'feed'

export default defineEventHandler(async (event) => {
  setHeader(event, 'content-type', 'text/xml')
  const { public: publicConfig } = useRuntimeConfig()
  const basePath = publicConfig.siteUrl
  const docs = await queryCollection(event, 'content').all()
  const feed = new Feed({
    title: 'Peace Corner',
    description: 'Peace Corner — a personal blog and quiet corner on the web.',
    id: basePath,
    link: basePath,
    language: 'en',
    favicon: `${basePath}/favicon.ico`,
    copyright: 'MIT',
    author: {
      name: 'Peace Corner',
      link: basePath,
    },
  })

  // Add the feed items
  docs.forEach((doc) => {
    // console.log(doc)
    feed.addItem({
      title: doc.title || '',
      id: basePath + doc.path,
      link: basePath + doc.path,
      description: doc.description,
      content: doc.description,
      date: new Date(doc.meta?.date as string),
    })
  })

  return feed.rss2()
})
