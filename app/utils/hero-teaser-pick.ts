export interface HeroTeaserRecord {
  path: string
}

/** Stable non-negative hash for deterministic hero selection at prerender. */
export function hashHeroTeaserSeed(seed: string): number {
  let hash = 0
  for (let i = 0; i < seed.length; i++) {
    hash = (hash * 31 + seed.charCodeAt(i)) | 0
  }
  return Math.abs(hash)
}

export function pickHeroTeaserPost<T extends HeroTeaserRecord>(seed: string, pool: readonly T[]): T | undefined {
  if (pool.length === 0) {
    return undefined
  }

  const sorted = [...pool].sort((a, b) => a.path.localeCompare(b.path))
  const index = hashHeroTeaserSeed(seed) % sorted.length
  return sorted[index]
}