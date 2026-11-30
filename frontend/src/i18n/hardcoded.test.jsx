// No interface text outside the catalogues (FR-29, AD-26): every component reads its text through t().
// A source scan, so it also covers screens no other test renders.
import { describe, expect, it } from 'vitest'

const sources = import.meta.glob(['../**/*.jsx', '!../**/*.test.jsx', '!../test/**'], {
  query: '?raw',
  import: 'default',
  eager: true,
})

const LETTER = /\p{L}/u
// A run between two JSX expressions that is code, not text: `) : (`, `return (`, `, topic:`,
// `a && b`, `x ? y : z`. Kept narrow, so text like "Files (3)" or "Save & close" is still flagged.
const CODE_LIKE = /^[)}\],:?]|\breturn\b|\bif\s*\(|\s(&&|\|\|)\s|\s\?\s.*\s:\s|[;=]$/

// Blank out a match but keep its line breaks, so reported line numbers stay right.
const blank = (match) => match.replace(/[^\n]/g, '')

/** Remove comments and JS arrows/comparisons, so only real tag brackets remain. */
function stripCode(source) {
  return source
    .replace(/\{\/\*[\s\S]*?\*\/\}/g, blank) // JSX comments
    .replace(/\/\*[\s\S]*?\*\//g, blank) // block comments
    .replace(/(^|[^:])\/\/.*$/gm, '$1') // line comments (not URLs)
    .replace(/=>|>=|<=/g, '  ')
}

function lineOf(source, index) {
  return source.slice(0, index).split('\n').length
}

/** Literal text between a tag's closing `>` and the next tag, beside any `{expressions}`. */
function jsxText(source) {
  const code = stripCode(source)
  const found = []
  for (const match of code.matchAll(/>((?:[^<>{}]|\{[^{}]*\})+)<\/?[A-Za-z]/g)) {
    const run = match[1].trim()
    const text = run.replace(/\{[^{}]*\}/g, ' ').replace(/\s+/g, ' ').trim()
    if (LETTER.test(text) && !CODE_LIKE.test(run)) found.push({ line: lineOf(code, match.index), text })
  }
  return found
}

/** Literal strings, quoted or in braces, in attributes a person reads or hears. */
function literalAttributes(source) {
  const code = stripCode(source)
  const found = []
  const attribute = /\b(aria-label|aria-description|placeholder|title|alt)=(?:"([^"]*)"|'([^']*)'|\{\s*(["'`])([^"'`]*)\4\s*\})/g
  for (const match of code.matchAll(attribute)) {
    const text = match[2] ?? match[3] ?? match[5]
    if (LETTER.test(text)) found.push({ line: lineOf(code, match.index), text: `${match[1]}="${text}"` })
  }
  return found
}

describe('no hard-coded interface text', () => {
  it('finds the component sources', () => {
    expect(Object.keys(sources).length).toBeGreaterThan(20)
  })

  it('the scan catches literal text and attributes', () => {
    expect(jsxText('<p>Hello</p>')).toHaveLength(1)
    expect(jsxText('<h2>Delete forever?</h2>')).toHaveLength(1)
    expect(jsxText('<p>Hello {name}</p>')).toEqual([{ line: 1, text: 'Hello' }])
    expect(jsxText('<span>{n} files left</span>')).toHaveLength(1)
    expect(jsxText('<p>Files (3)</p>')).toHaveLength(1)
    expect(jsxText('<p>Save & close</p>')).toHaveLength(1)
    expect(jsxText('/* a\nb */\n<p>Late</p>')).toEqual([{ line: 3, text: 'Late' }])
    expect(jsxText('<p>{t("hello")}</p>')).toHaveLength(0)
    expect(jsxText('const ok = a => b; if (n >= 2) x()')).toHaveLength(0)
    expect(jsxText('{a ? <A /> : <B />}\n  return (\n <C />')).toHaveLength(0)
    expect(jsxText('<A />\n  {n > 1 && !merging && <B />}')).toHaveLength(0)
    expect(literalAttributes('<button aria-label="Close">')).toHaveLength(1)
    expect(literalAttributes("<button aria-label={'Close'}>")).toHaveLength(1)
    expect(literalAttributes('<img alt={`Photo`} />')).toHaveLength(1)
    expect(literalAttributes('<button aria-label={t("close")}>')).toHaveLength(0)
  })

  it.each(Object.keys(sources))('%s', (path) => {
    const source = sources[path]
    const found = [...jsxText(source), ...literalAttributes(source)].map(({ line, text }) => `${line}: ${text}`)
    expect(found).toEqual([])
  })
})
