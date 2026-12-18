/**
 * Fetch JSON and fail loudly on a bad status.
 *
 * @param {string} url
 * @returns {Promise<any>}
 */
export async function loadJSON(url) {
  const res = await fetch(url)
  if(!res.ok) {
    throw new Error(`Request failed: ${res.status}`)
  }
  return res.json()
}

/**
 * Keep alums whose name or programme contains the query (case-insensitive).
 *
 * @param {object[]} alums
 * @param {string} query
 * @returns {object[]}
 *
 * @example
 * filterAlums([{ name: 'Ada', programme: 'IDP' }], 'idp') // [{ name: 'Ada', ... }]
 */
export function filterAlums(alums, query) {
  const q = query.trim().toLowerCase()
  if(!q) {
    return alums
  }
  return alums.filter(a =>
    [a.name, a.programme].some(v => v && v.toLowerCase().includes(q))
  )
}
