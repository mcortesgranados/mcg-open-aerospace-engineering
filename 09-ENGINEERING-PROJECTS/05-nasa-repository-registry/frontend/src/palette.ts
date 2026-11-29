import type { CSSProperties } from 'react'

/**
 * Deterministic chip colours for language and license.
 *
 * Explicit hue anchors for the values that actually dominate this dataset, so
 * Python is always the same blue and Apache always the same green. Anything not
 * listed falls back to a stable hash of the string: the colour is arbitrary but
 * consistent across reloads, which is what "distinguishable" requires.
 *
 * Every chip is built as a light background plus dark text of the same hue, so
 * contrast stays above 4.5:1 without hand-picking 50 colour pairs.
 */
/*
 * Anchors are limited to the twelve languages that dominate the table. Every
 * anchor consumes hue space that the long tail then cannot use, and the tail is
 * where two chips most easily end up looking alike (that is how OCaml and
 * TypeScript both came out periwinkle in the first version).
 */
const LANGUAGE_HUES: Record<string, number> = {
  Python: 205,
  C: 250,
  'C++': 335,
  JavaScript: 48,
  TypeScript: 220,
  'Jupyter Notebook': 285,
  HTML: 18,
  Java: 38,
  MATLAB: 2,
  Shell: 130,
  Fortran: 170,
  Rust: 12,
}

const LICENSE_HUES: Record<string, number> = {
  'Apache License 2.0': 140,
  'MIT License': 35,
  'BSD 3-Clause "New" or "Revised" License': 185,
  'BSD 2-Clause "Simplified" License': 195,
  'GNU General Public License v3.0': 285,
  'GNU General Public License v2.0': 275,
  'GNU Affero General Public License v3.0': 305,
  'GNU Lesser General Public License v3.0': 265,
  'Mozilla Public License 2.0': 20,
  'Creative Commons Zero v1.0 Universal': 258,
  'Creative Commons Attribution 4.0 International': 250,
  'The Unlicense': 95,
  'Eclipse Public License 2.0': 215,
  Other: 215,
}

function hashHue(value: string): number {
  let h = 0
  for (let i = 0; i < value.length; i++) {
    h = (h * 31 + value.charCodeAt(i)) % 360
  }
  return h
}


/** Shortest angular distance between two hues. */
function hueDistance(a: number, b: number): number {
  const d = Math.abs(a - b) % 360
  return Math.min(d, 360 - d)
}

const ANCHOR_HUES = [...Object.values(LANGUAGE_HUES)]

/** 36 candidate hues, 10 degrees apart, offset so none coincides with an anchor. */
const SLOTS = Array.from({ length: 36 }, (_, i) => (i * 10 + 5) % 360)

/** Slots that no brand-coloured anchor already occupies. */
const FREE_SLOTS = SLOTS.filter((s) => ANCHOR_HUES.every((a) => hueDistance(s, a) >= 6))

/**
 * Registry of the languages the API reported, sorted so the mapping is stable.
 *
 * Hashing a string into a hue cannot avoid collisions: with ~32 tail languages
 * and ~24 usable hues, the birthday problem produced ten identical chips across
 * 44 languages. Indexing a sorted list can: slot = index % 36, tone = index / 36.
 * Unregistered values fall back to the hash.
 */
let registry: Map<string, number> | null = null

export function registerLanguages(languages: string[]): void {
  const sorted = [...new Set(languages)].sort()
  registry = new Map(sorted.map((lang, index) => [lang, index]))
}

function registryIndexOf(value: string): number | null {
  if (!registry) return null
  const index = registry.get(value)
  return index === undefined ? null : index
}

function resolveHue(value: string, anchors: Record<string, number>): number {
  const direct = anchors[value]
  if (direct !== undefined) return direct

  const registered = registryIndexOf(value)
  if (registered !== null) {
    // index -> (slot, tone) is injective over FREE_SLOTS.length * 3 entries, so
    // two registered languages can never share a chip. Walking forward from the
    // index (the previous approach) let two indices converge on one slot.
    return FREE_SLOTS[registered % FREE_SLOTS.length]
  }

  const start = hashHue(value) % SLOTS.length
  for (let step = 0; step < SLOTS.length; step++) {
    const slot = SLOTS[(start + step) % SLOTS.length]
    if (ANCHOR_HUES.every((a) => hueDistance(slot, a) >= 6)) return slot
  }
  return SLOTS[start]
}

/** Tone step: registered entries cycle three tones per hue before repeating. */
function variantOf(value: string): number {
  const registered = registryIndexOf(value)
  if (registered !== null) return Math.floor(registered / FREE_SLOTS.length) % 3

  let sum = 0
  for (let i = 0; i < value.length; i++) sum += value.charCodeAt(i)
  return sum % 3
}
function chip(hue: number, variant = 0): CSSProperties {
  // Two lightness steps per hue: with 46 languages and ~19 free hues, hue alone
  // cannot keep every chip distinct.
  return {
    background: `hsl(${hue} 70% ${[92, 96, 87][variant]}%)`,
    color: `hsl(${hue} 62% ${[25, 28, 21][variant]}%)`,
    borderColor: `hsl(${hue} 42% ${[79, 86, 73][variant]}%)`,
  }
}

/** Neutral chip for "Not specified" — absence of metadata, not a category. */
const UNKNOWN: CSSProperties = {
  background: '#fff8e1',
  color: '#8a4b00',
  borderColor: '#f0d9a8',
}

export function languageChip(language: string): CSSProperties {
  if (!language || language === 'Not specified') return UNKNOWN
  return chip(resolveHue(language, LANGUAGE_HUES), variantOf(language))
}

export function licenseChip(license: string): CSSProperties {
  if (!license || license === 'Not specified') return UNKNOWN
  return chip(resolveHue(license, LICENSE_HUES), variantOf(license))
}

/** Shorten the long SPDX-ish names GitHub returns. */
export function shortLicense(license: string): string {
  const map: Record<string, string> = {
    'Apache License 2.0': 'Apache-2.0',
    'MIT License': 'MIT',
    'BSD 3-Clause "New" or "Revised" License': 'BSD-3-Clause',
    'BSD 2-Clause "Simplified" License': 'BSD-2-Clause',
    'GNU General Public License v3.0': 'GPL-3.0',
    'GNU General Public License v2.0': 'GPL-2.0',
    'GNU Affero General Public License v3.0': 'AGPL-3.0',
    'GNU Lesser General Public License v3.0': 'LGPL-3.0',
    'Mozilla Public License 2.0': 'MPL-2.0',
    'Creative Commons Zero v1.0 Universal': 'CC0-1.0',
    'Creative Commons Attribution 4.0 International': 'CC-BY-4.0',
    'The Unlicense': 'Unlicense',
    'Eclipse Public License 2.0': 'EPL-2.0',
  }
  return map[license] ?? license
}

