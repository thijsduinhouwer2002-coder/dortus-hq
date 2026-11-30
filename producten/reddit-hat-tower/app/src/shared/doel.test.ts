import assert from 'node:assert/strict'
import {test} from 'node:test'
import {doelRijen, doelStand, ingehaald, kortNaam} from './doel.ts'

const top = [
  {naam: 'anna', hoeden: 30, reeks: 4},
  {naam: 'bo', hoeden: 12, reeks: 2},
  {naam: 'jij', hoeden: 18, reeks: 3},
  {naam: 'cas', hoeden: 7, reeks: 1},
]

test('dagbeurt: eigen rij telt niet, hoogste eerst', () => {
  const r = doelRijen(top, 'jij', true, 0)
  assert.deepEqual(
    r.map(x => x.naam),
    ['u/anna', 'u/bo', 'u/cas'],
  )
})

test('oefenen: je speelt ook tegen je eigen uitslag van vandaag', () => {
  const r = doelRijen(top, 'jij', false, 0)
  assert.equal(r[1]?.naam, 'your run today')
  assert.equal(r[1]?.jij, true)
})

test('lege ranglijst: tegen je beste ooit, of niets', () => {
  assert.deepEqual(doelRijen([], 'jij', true, 21), [
    {naam: 'your best ever', hoeden: 21, jij: true},
  ])
  assert.deepEqual(doelRijen([], undefined, true, 0), [])
})

test('stand: wie is de volgende en welke plek', () => {
  const r = doelRijen(top, 'jij', true, 0)
  assert.deepEqual(doelStand(r, 0), {
    plek: 4,
    volgende: r[2],
    plekVolgende: 3,
  })
  // Gelijk is nog niet voorbij.
  assert.equal(doelStand(r, 7).plek, 4)
  assert.equal(doelStand(r, 8).plek, 3)
  assert.equal(doelStand(r, 8).volgende?.naam, 'u/bo')
  const boven = doelStand(r, 31)
  assert.equal(boven.plek, 1)
  assert.equal(boven.volgende, undefined)
})

test('ingehaald: een sprong van +3 kan er twee tegelijk passeren', () => {
  const r = doelRijen(
    [
      {naam: 'a', hoeden: 10, reeks: 0},
      {naam: 'b', hoeden: 11, reeks: 0},
    ],
    undefined,
    true,
    0,
  )
  assert.deepEqual(
    ingehaald(r, 10, 12).map(x => x.naam),
    ['u/b', 'u/a'],
  )
  assert.deepEqual(ingehaald(r, 9, 10), [])
})

test('korte naam', () => {
  assert.equal(kortNaam('u/kort'), 'u/kort')
  assert.equal(kortNaam('u/een_heel_lange_naam').length, 14)
})
