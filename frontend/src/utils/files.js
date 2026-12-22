export function downloadText(content, fileName, type) {
  const url = URL.createObjectURL(new Blob([content], { type }))
  const link = Object.assign(document.createElement('a'), { href: url, download: fileName })
  link.click()
  URL.revokeObjectURL(url)
}

/** draw.io reads the diagram from the part after "#", which never reaches its server. */
export const drawioUrl = (xml) => `https://app.diagrams.net/#R${encodeURIComponent(xml)}`
