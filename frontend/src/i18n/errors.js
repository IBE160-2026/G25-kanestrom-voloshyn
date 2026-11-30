// Render an API error from its code and params in the active language (AD-26).
// The server's `message` is a developer fallback and is never shown.
import i18n from './index.js'

const CODE = /^[a-z0-9_]+$/

/**
 * Accepts the error object `{code, params}` or the whole envelope `{error: {...}}`. A `params.state`
 * picks a variant through i18next context (`project_read_only` + "archived" → `project_read_only_archived`),
 * falling back to the plain key.
 */
export function errorText(t, error) {
  const err = error?.error ?? error
  const code = typeof err?.code === 'string' ? err.code : ''
  const key = `errors.${code}`
  const params = err?.params ?? {}
  const context = typeof params.state === 'string' && CODE.test(params.state) ? params.state : undefined
  if (CODE.test(code) && i18n.exists(key)) return t(key, { ...params, context })
  return t('errors.generic')
}
