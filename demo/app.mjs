const byId = selector => document.getElementById(selector)
const status = byId('status')
const step = byId('step')
const second = byId('second')
const marker = byId('marker')
const element = (tag, value = '') => {
  const node = document.createElement(tag)
  node.textContent = value
  return node
}
const option = (id, label) => {
  const entry = element('option', label)
  entry.value = id
  return entry
}

function plainSource(url) {
  const parsed = new URL(url)
  if (parsed.protocol !== 'https:' || !['commons.wikimedia.org', 'creativecommons.org', 'github.com'].includes(parsed.hostname)
      || parsed.username || parsed.password || parsed.port) throw Error('Unsupported source')
  return parsed.href
}
function photoPath(filename) {
  if (!['stand-a.jpg','stand-b.jpg','calibration.png'].includes(filename)) throw Error('Unexpected photo')
  return filename
}
function credit(caption, photo) {
  const source = element('a', photo.creator)
  source.href = plainSource(photo.source)
  const license = element('a', photo.license)
  license.href = plainSource(photo.license_url)
  caption.replaceChildren(source, ' · ', license, ' · ', photo.notes)
}

try {
  const response = await fetch('evidence.json')
  if (!response.ok) throw Error('Missing report')
  const {reports, sources, calibration, schema_version} = await response.json()
  if (schema_version !== '1') throw Error('Report schema mismatch')
  step.replaceChildren(...Object.entries(reports).map(([id, pair]) => option(id, pair.one.step_title)))
  step.value = 'seat-upright'
  const render = () => {
    const report = reports[step.value][second.checked ? 'both' : 'one']
    if (report.completed) throw Error('Out-of-scope evidence cannot pass')
    byId('result-title').textContent = report.step_title
    byId('request').textContent = report.findings.find(item => item.request)?.request.prompt
      ?? 'No view request could be established from this evidence.'
    byId('rules').replaceChildren(...report.findings.map(item => element('li',
      `${item.rule_id}: ${item.status.replaceAll('_',' ')}.`)))
    byId('photos').replaceChildren(...report.inputs.map(input => {
      const photo = sources[input.image_id]
      const img = element('img')
      img.alt = photo.alt
      img.src = photoPath(photo.filename)
      const caption = element('figcaption')
      credit(caption, photo)
      const figure = element('figure')
      figure.append(img, caption)
      return figure
    }))
    status.textContent = `${report.step_title}: not verified with ${report.inputs.length} photograph${report.inputs.length === 1 ? '' : 's'}.`
  }
  step.addEventListener('change', render)
  second.addEventListener('change', render)
  const board = byId('board')
  board.src = photoPath(calibration.photo.filename)
  board.alt = calibration.photo.alt
  board.width = calibration.width_px
  board.height = calibration.height_px
  credit(byId('board-credit'), calibration.photo)
  byId('overlay').setAttribute('viewBox', `0 0 ${calibration.width_px} ${calibration.height_px}`)
  marker.replaceChildren(...calibration.markers.map((item, i) => option(i, `Tag ${item.id}`)))
  const paint = () => {
    const item = calibration.markers[Number(marker.value)]
    byId('outline').setAttribute('points', item.corners_px.map(pair => pair.join(',')).join(' '))
    byId('corners').textContent = `Tag ${item.id}; four image corners (x, y) in pixels: ${item.corners_px.map(
      pair => `(${pair.join(', ')})`).join(' · ')}.`
  }
  marker.addEventListener('change', paint)
  render()
  paint()
  byId('studio').hidden = false
} catch {
  status.textContent = 'Evidence could not be displayed. Download the report below or try reloading.'
}
