import { expect, it } from 'vitest'
import { connectBoxes, createBoxes, diagramSize, edgePoint } from '../src/utils/diagramLayout.js'

const relationships = ['A', 'B', 'X'].map((target) => ({ target, type: 'association' }))
const boxes = createBoxes(
  [
    { name: 'A', attributes: [], relationships },
    { name: 'B', attributes: [], relationships: [] }
  ],
  { A: { x: 0, y: 0, width: 100, height: 50 }, B: { x: 300, y: 0, width: 100, height: 50 } }
)

it('finds where a line leaves the box', () => {
  expect(edgePoint(boxes[0], { x: 200, y: 25 })).toEqual({ x: 100, y: 25 })
  expect(edgePoint(boxes[0], { x: 50, y: 25 })).toEqual({ x: 50, y: 25 })
})

it('ignores relationships to itself or to unknown classes', () => {
  expect(connectBoxes(boxes)).toEqual([{ id: 'A-B', type: 'association', from: { x: 100, y: 25 }, to: { x: 300, y: 25 } }])
})

it('leaves a margin around the diagram', () => {
  expect(diagramSize(boxes)).toEqual({ width: 440, height: 90 })
})
