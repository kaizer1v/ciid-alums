import { describe, it } from 'node:test'
import assert from 'node:assert/strict'
import { filterAlums } from '../js/utils/data.js'

const alums = [
  { name: 'Ada Lovelace', programme: 'IDP' },
  { name: 'Alan Turing', programme: null }
]

describe('filterAlums', () => {
  it('returns everyone for an empty query', () => {
    assert.equal(filterAlums(alums, '  ').length, 2)
  })

  it('matches name or programme, ignoring case', () => {
    assert.deepEqual(filterAlums(alums, 'idp').map(a => a.name), ['Ada Lovelace'])
    assert.deepEqual(filterAlums(alums, 'turing').map(a => a.name), ['Alan Turing'])
  })

  it('skips missing fields without crashing', () => {
    assert.equal(filterAlums(alums, 'xyz').length, 0)
  })
})
