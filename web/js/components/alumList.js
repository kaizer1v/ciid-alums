/**
 * Re-draw the list from data. The DOM is output only: state lives in main.js.
 *
 * @param {HTMLElement} el - the <ul> to fill
 * @param {object[]} alums
 */
export function renderAlumList(el, alums) {
  el.replaceChildren(...alums.map(alumItem))
}

function alumItem(alum) {
  const li = document.createElement('li')
  li.className = 'alum'

  const name = document.createElement(alum.profile_url ? 'a' : 'strong')
  name.textContent = alum.name ?? 'Unknown'
  if(alum.profile_url) {
    name.href = alum.profile_url
  }

  const meta = document.createElement('div')
  meta.className = 'alum-meta'
  // join only the parts we actually have, e.g. "IDP · 2014"
  meta.textContent = [alum.programme, alum.year].filter(Boolean).join(' · ')

  li.append(name, meta)
  return li
}
