/** Public site origin for @nuxtjs/sitemap / site config (no path segment). */
export function siteConfigOrigin(): string {
  const full = publicSiteUrl()
  try {
    return new URL(full).origin
  } catch {
    return full
  }
}

/** Canonical public URL without trailing slash (from NUXT_PUBLIC_SITE_URL). */
export function publicSiteUrl(): string {
  const raw = process.env.NUXT_PUBLIC_SITE_URL ?? 'http://localhost:3000'
  return raw.replace(/\/$/, '')
}