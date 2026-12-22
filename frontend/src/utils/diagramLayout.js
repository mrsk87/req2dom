/** Sizes shared with backend/req2dom/export/layout.py, which decides the positions. */
export const HEADER_HEIGHT = 30
export const ROW_HEIGHT = 26
const MARGIN = 40

/** Joins each class with its position. */
export const createBoxes = (classes, layout) => classes.map((item) => ({ ...item, ...layout[item.name] }))

const center = (box) => ({ x: box.x + box.width / 2, y: box.y + box.height / 2 })

/** The point where the line from the centre of the box to `target` leaves the box. */
export function edgePoint(box, target) {
  const from = center(box)
  const dx = target.x - from.x
  const dy = target.y - from.y
  if (dx === 0 && dy === 0) return from
  const scale = Math.min(box.width / 2 / Math.abs(dx || 1e-9), box.height / 2 / Math.abs(dy || 1e-9))
  return { x: from.x + dx * scale, y: from.y + dy * scale }
}

export function connectBoxes(boxes) {
  const byName = new Map(boxes.map((box) => [box.name, box]))
  return boxes.flatMap((source) =>
    source.relationships
      .filter(({ target }) => byName.has(target) && target !== source.name)
      .map((relationship) => {
        const target = byName.get(relationship.target)
        return {
          id: `${source.name}-${target.name}`,
          type: relationship.type,
          from: edgePoint(source, center(target)),
          to: edgePoint(target, center(source))
        }
      })
  )
}

export function diagramSize(boxes) {
  return {
    width: Math.max(...boxes.map((box) => box.x + box.width)) + MARGIN,
    height: Math.max(...boxes.map((box) => box.y + box.height)) + MARGIN
  }
}
