import { loadJSON, filterAlums } from './utils/data.js'
import { renderAlumList } from './components/alumList.js'

const listEl = document.querySelector('#alum-list')
const statusEl = document.querySelector('#status')
const filterEl = document.querySelector('#filter')

// single source of truth: every change updates state, then re-renders
const state = {
  alums: [],
  query: ''
}

function render() {
  const visible = filterAlums(state.alums, state.query)
  renderAlumList(listEl, visible)
  statusEl.textContent = `${visible.length} of ${state.alums.length} alums`
}

filterEl.addEventListener('input', e => {
  state.query = e.target.value
  render()
})

try {
  state.alums = await loadJSON('../data/clean/alums.json')
  render()
} catch(err) {
  statusEl.textContent = `Could not load data: ${err.message}`
}
