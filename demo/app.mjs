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
  if (!['stand-a.jpg', 'stand-b.jpg', 'calibration.png'].includes(filename)) throw Error('Unexpected photo')
  return filename
}
function credit(caption, photo) {
  const source = element('a', photo.creator)
  source.href = plainSource(photo.source)
  const license = element('a', photo.license)
  license.href = plainSource(photo.license_url)
  caption.replaceChildren(source, ' · ', license, ' · ', photo.notes)
}
function linkedCredit(photo) {
  const source = element('a', photo.creator)
  source.href = plainSource(photo.source)
  const license = element('a', photo.license)
  license.href = plainSource(photo.license_url)
  const wrap = element('span')
  wrap.append(source, ' · ', license)
  return wrap
}
function showFinding(headline, sources) {
  const board = headline.calibration
  const stands = headline.stands
  const photo = sources.calibration
  if (!board || !stands || !photo) throw Error('Missing headline')
  const floor = headline.min_marker_side_px
  if (!Number.isFinite(board.at_or_above_floor) || !Number.isFinite(board.below_floor)) {
    throw Error('Missing size-floor count')
  }
  byId('finding-kicker').textContent = `${headline.dictionary} · real photograph`
  byId('finding-figure').textContent = `${board.at_or_above_floor} of ${board.decoded_markers}`
  byId('finding-title').textContent = 'decoded tags are large enough to score.'
  byId('finding-lead').textContent = [
    `On this ${board.width_px}×${board.height_px} crop, OpenCV decodes ${board.decoded_markers} tags`,
    `and rejects ${board.rejected_candidates} other square candidates.`,
    `Mean sides run from ${board.min_side_px} px to ${board.max_side_px} px.`,
    `The kit scores a tag only at ${floor} px or larger, so ${board.at_or_above_floor} of ${board.decoded_markers} clear that floor`,
    `and ${board.below_floor} sit under it.`,
    'The board is a detector reference, not a Desk Ledge assembly, and it is not marked complete.',
  ].join(' ')
  const findingSource = byId('finding-source')
  findingSource.replaceChildren('Photograph by ', linkedCredit(photo), '. Crop analyzed as committed; no tags were drawn on afterwards.')
  const hero = byId('hero-board')
  hero.src = photoPath(photo.filename)
  hero.alt = photo.alt
  hero.width = board.width_px
  hero.height = board.height_px
  credit(byId('hero-credit'), photo)
  const standPhotos = ['stand-a', 'stand-b'].map(id => sources[id])
  if (standPhotos.some(item => !item)) throw Error('Missing stand photograph')
  if (![stands.decoded_markers, stands.rejected_candidates, stands.completed_reports, stands.step_reports].every(Number.isFinite)) {
    throw Error('Missing measured count')
  }
  byId('stand-title').textContent = `${stands.completed_reports} of ${stands.step_reports} kit checks complete on ${stands.photograph_count} real stand photographs.`
  const standLead = byId('stand-lead')
  const tagWord = stands.decoded_markers === 1 ? 'tag' : 'tags'
  standLead.replaceChildren(document.createTextNode(
    `The same dictionary decodes ${stands.decoded_markers} ${tagWord} and rejects ${stands.rejected_candidates} square candidates. Every step report stays incomplete and asks for the missing view. Photographs by `,
  ), linkedCredit(standPhotos[0]), document.createTextNode('. Files: '))
  standPhotos.forEach((item, index) => {
    if (index) standLead.append(' · ')
    const link = element('a', item.title)
    link.href = plainSource(item.source)
    standLead.append(link)
  })
  standLead.append('.')
  document.title = `BuildCoach | ${board.at_or_above_floor} of ${board.decoded_markers} decoded tags are large enough to score`
}

try {
  const response = await fetch('evidence.json')
  if (!response.ok) throw Error('Missing report')
  const evidence = await response.json()
  const {reports, sources, calibration, schema_version: schemaVersion, headline} = evidence
  if (schemaVersion !== '2') throw Error('Report schema mismatch')
  showFinding(headline, sources)
  step.replaceChildren(...Object.entries(reports).map(([id, pair]) => option(id, pair.one.step_title)))
  step.value = 'seat-upright'
  const render = () => {
    const report = reports[step.value][second.checked ? 'both' : 'one']
    if (report.completed) throw Error('Out-of-scope evidence cannot pass')
    byId('result-title').textContent = report.step_title
    byId('request').textContent = report.findings.find(item => item.request)?.request.prompt
      ?? 'No view request could be established from this evidence.'
    byId('rules').replaceChildren(...report.findings.map(item => element('li',
      `${item.rule_id}: ${item.status.replaceAll('_', ' ')}.`)))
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
    const side = Number.isFinite(item.side_px) ? ` Mean side ${item.side_px} px.` : ''
    byId('corners').textContent = `Tag ${item.id}; four image corners (x, y) in pixels: ${item.corners_px.map(
      pair => `(${pair.join(', ')})`).join(' · ')}.${side}`
  }
  marker.addEventListener('change', paint)
  render()
  paint()
  byId('studio').hidden = false
} catch {
  status.textContent = 'Evidence could not be displayed. Download the report below or try reloading.'
  byId('finding-kicker').textContent = 'The measured counts could not be loaded.'
  byId('finding-title').textContent = 'The report did not load.'
}
