// Catalogue shape: identical keys in both languages, and plural forms (Story 1.2 matrix row 9).
import { describe, expect, it } from 'vitest'
import { i18n } from '../test/render.jsx'
import en from './en.json'
import nb from './nb.json'

function keys(tree, prefix = '') {
  return Object.entries(tree).flatMap(([key, value]) => {
    if (!prefix && key === '_meta') return [] // documentation only, differs on purpose
    const path = prefix ? `${prefix}.${key}` : key
    return value && typeof value === 'object' ? keys(value, path) : [path]
  })
}

function valueAt(tree, path) {
  return path.split('.').reduce((node, part) => node?.[part], tree)
}

const PLURAL = /_(zero|one|two|few|many|other)$/
const COUNT = /\{\{\s*count\b/

// `{{count}}` stands alone (no noun to agree with), so one form reads right for every count.
const COUNT_WITHOUT_PLURAL = new Set([
  'projects.archivedGroup', // "Archived (3)"
  'projects.deletedGroup', // "Deleted projects (3)"
  'quiz.makeInstead', // "Make 3 instead"
  'flashcards.makeInstead',
])

// The same text in both languages on purpose: names, loanwords the glossary keeps, and fixed labels.
const SAME_IN_BOTH = new Set([
  'login.wordmark', // brand
  'chat.who', // brand
  'footer.credit', // verbatim in both languages
  'tools.quiz', // glossary D6: "Quiz" is kept
  'history.type.quiz',
  'chat.send', // "Send" is Norwegian too
  'mistakes.start', // "Start" is Norwegian too
  'settings.appearance.accentName.cyan', // colour name, the same word in Norwegian
  'flashcards.session.spaceKey', // the key's printed name
  'language.toggle.en', // EN | NO toggle, glossary
  'language.toggle.nb',
  'language.name.en', // each language names itself
  'language.name.nb',
])

const catalogues = { en, nb }

describe('catalogues', () => {
  it('en.json and nb.json have identical key sets', () => {
    expect(keys(nb).sort()).toEqual(keys(en).sort())
  })

  it.each(['en', 'nb'])('%s: every plural key has its _one and _other forms', (lng) => {
    const all = new Set(keys(catalogues[lng]))
    const missing = [...all]
      .filter((key) => PLURAL.test(key))
      .flatMap((key) => [key.replace(PLURAL, '_one'), key.replace(PLURAL, '_other')])
      .filter((pair) => !all.has(pair))
    expect(missing).toEqual([])
  })

  it.each(['en', 'nb'])('%s: every string with {{count}} has singular and plural forms', (lng) => {
    const tree = catalogues[lng]
    const missing = keys(tree).filter(
      (key) =>
        COUNT.test(String(valueAt(tree, key))) &&
        !PLURAL.test(key) &&
        !COUNT_WITHOUT_PLURAL.has(key),
    )
    expect(missing).toEqual([])
  })

  it('every Norwegian string is translated, apart from the named exceptions', () => {
    const untranslated = keys(en).filter(
      (key) => valueAt(nb, key) === valueAt(en, key) && !SAME_IN_BOTH.has(key),
    )
    expect(untranslated).toEqual([])
  })

  it('the allowlists only name keys that still exist', () => {
    const all = new Set(keys(en))
    expect([...COUNT_WITHOUT_PLURAL, ...SAME_IN_BOTH].filter((key) => !all.has(key))).toEqual([])
  })

  it('nb.json is marked as signed off (2026-11-16)', () => {
    expect(nb._meta.status).toBe('signed')
  })

  it('the footer credit is verbatim in both languages', () => {
    const credit = '© 2026 Sherlock and Watson Inc. · All mysteries solved, all rights reserved.'
    expect(en.footer.credit).toBe(credit)
    expect(nb.footer.credit).toBe(credit)
  })

  it.each([
    ['en', 1, '1 message left today'],
    ['en', 3, '3 messages left today'],
    ['nb', 1, '1 melding igjen i dag'],
    ['nb', 3, '3 meldinger igjen i dag'],
  ])('%s with count %i reads "%s"', (lng, count, expected) => {
    expect(i18n.getFixedT(lng)('limits.messagesLeft', { count })).toBe(expected)
  })
})
