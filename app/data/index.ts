import { publicSiteUrl } from '../../site-env'

const siteUrl = publicSiteUrl()

export const navbarData = {
  homeTitle: 'Peace Corner',
}

export const footerData = {
  author: 'Peace Corner',
  aboutAuthor:
    'A quiet corner on the web for prose and posts—published first to the public preview, with a release line reserved for future production hosting.',
  authorInterest:
    'Peace Corner is a personal blog built with Nuxt. Thoughts, notes, and longer writing land here over time.',
  aboutTheSite:
    'Static site generated with Nuxt, Tailwind, and Nuxt Content. The public preview lives on GitHub Pages under the Peace Corner project URL.',
}

export const homePage = {
  title: 'Welcome to Peace Corner',
  description: 'A personal blog and quiet corner on the web.',
}

export const blogsPage = {
  title: 'All posts',
  description: 'Every post published on Peace Corner.',
}

export const categoryPage = {
  title: 'Categories',
  description: 'Topics drawn from tags on individual posts.',
}

export const aboutPage = {
  title: 'Peace Corner',
  description: 'A personal blog and quiet corner on the web.',
  aboutMe:
    'Peace Corner is where I publish writing before a dedicated production host exists. Posts ship to the public preview first; the release line keeps quality checks honest.',
}

export const seoData = {
  title: 'Peace Corner',
  ogTitle: 'Peace Corner',
  description:
    'Peace Corner — a personal blog and quiet corner on the web, published as a static site with a GitHub Pages public preview.',
  twitterDescription:
    'Peace Corner — prose and posts on the web, with staging on GitHub Pages.',
  image: `${siteUrl}/apple-touch-icon.png`,
  mySite: siteUrl,
  twitterHandle: '',
  mailAddress: '',
}

export const socialLinks = {
  githubLink: 'https://github.com/rvduuren/peaceCorner',
  linkedinLink: '',
  twitterLink: '',
  stackoverflowLink: '',
}

export const siteMetaData = [
  {
    name: 'description',
    content: seoData.description,
  },
  { property: 'og:site_name', content: 'Peace Corner' },
  { property: 'og:type', content: 'website' },
  {
    property: 'og:url',
    content: siteUrl,
  },
  {
    property: 'og:title',
    content: seoData.ogTitle,
  },
  {
    property: 'og:description',
    content: seoData.description,
  },
  {
    property: 'og:image',
    content: seoData.image,
  },
  ...(seoData.twitterHandle
    ? [{ name: 'twitter:site', content: seoData.twitterHandle }]
    : []),
  { name: 'twitter:card', content: 'summary_large_image' },
  {
    name: 'twitter:url',
    content: siteUrl,
  },
  {
    name: 'twitter:title',
    content: seoData.ogTitle,
  },
  {
    name: 'twitter:description',
    content: seoData.twitterDescription,
  },
  {
    name: 'twitter:image',
    content: seoData.image,
  },
]