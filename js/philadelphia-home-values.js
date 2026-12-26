// Block-group estimates use the course shapefile and the team's adaptive GWR results.
const tip = document.querySelector('.housing-tip');
const palette = ['#dce8f1', '#b2c9df', '#879ecc', '#666ca5', '#414574'];
const signed = (v, digits = 3) => (v < 0 ? '−' : v > 0 ? '+' : '') + Math.abs(v).toFixed(digits);
const dollars = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
const area = d => 'Census tract ' + Number(d.id.slice(5, 9)) +
  (d.id.slice(9, 11) === '00' ? '' : '.' + d.id.slice(9, 11)) + ' · Block group ' + d.id.at(-1);

function svgNode(tag, attributes, text) {
  const el = document.createElementNS('http://www.w3.org/2000/svg', tag);
  for (const [key, value] of Object.entries(attributes)) el.setAttribute(key, value);
  if (text) el.textContent = text;
  return el;
}

let selected;
function hide() {
  tip.hidden = true;
  selected?.classList.remove('selected');
  selected = null;
}

function show(el, content, event) {
  if (selected !== el) {
    hide();
    selected = el;
    el.classList.add('selected');
  }
  if (tip.textContent !== content) tip.textContent = content;
  tip.hidden = false;
  const bounds = event ? null : el.getBoundingClientRect();
  const x = event?.clientX ?? bounds.left + bounds.width / 2;
  const y = event?.clientY ?? bounds.top + bounds.height / 2;
  const top = y - tip.offsetHeight - 16;
  tip.style.left = Math.max(6, Math.min(x - tip.offsetWidth / 2, innerWidth - tip.offsetWidth - 6)) + 'px';
  tip.style.top = (top < 6 ? y + 18 : top) + 'px';
}

document.addEventListener('pointerdown', hide);
document.addEventListener('keydown', e => { if (e.key === 'Escape') hide(); });
document.addEventListener('scroll', hide, true);
window.addEventListener('resize', hide);

// One keyboard stop per figure. Arrow keys step through observations in source order.
function inspect(svg, marks, describe, pick = e => e.target.dataset.index) {
  let index = 0;
  svg.setAttribute('tabindex', '0');
  svg.setAttribute('role', 'group');
  svg.setAttribute('aria-description', 'Use arrow keys to inspect block groups. Escape dismisses the tooltip.');
  function inspectPoint(e) {
    const next = pick(e);
    if (next == null) return hide();
    index = Number(next);
    show(marks[index], describe(index), e);
  }
  svg.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') inspectPoint(e); });
  svg.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') hide(); });
  svg.addEventListener('click', inspectPoint);
  svg.addEventListener('blur', hide);
  svg.addEventListener('keydown', e => {
    const step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -1, ArrowDown: 1 }[e.key];
    if (!step) return;
    e.preventDefault();
    index = (index + step + marks.length) % marks.length;
    show(marks[index], describe(index));
  });
}

function drawMap(id, rows, initial, cuts, labels, describe) {
  const panel = document.getElementById(id);
  const svg = panel.querySelector('svg');
  svg.setAttribute('viewBox', '-3 -3 1848 2006');
  const marks = rows.map(({ path }, i) => svgNode('path', { d: path, 'fill-rule': 'evenodd', 'data-index': i }));
  svg.append(...marks);
  const bins = panel.querySelector('.map-bins');
  [...labels, 'No data'].forEach((label, i) => {
    const li = document.createElement('li');
    li.style.setProperty('--swatch', palette[i] ?? 'var(--paper)');
    li.textContent = label;
    bins.append(li);
  });
  function paint(field) {
    marks.forEach((el, i) => {
      const v = rows[i][field];
      el.setAttribute('fill', v == null ? 'var(--paper)' : palette[cuts.filter(x => v >= x).length]);
    });
  }
  const switches = panel.querySelectorAll('[data-field]');
  for (const btn of switches) {
    btn.addEventListener('click', () => {
      hide();
      switches.forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
      svg.setAttribute('aria-label', btn.textContent + ' residuals by block group');
      paint(btn.dataset.field);
    });
  }
  paint(initial);
  inspect(svg, marks, i => area(rows[i]) + '\n' + describe(rows[i]));
}

function drawScatter(rows) {
  const svg = document.querySelector('.moran-plot');
  const x = v => 291 + 34 * v;
  const y = v => 187 - 47 * v;
  function line(x1, y1, x2, y2, stroke, width = 1) {
    svg.append(svgNode('line', { x1, y1, x2, y2, stroke, 'stroke-width': width }));
  }
  function label(px, py, value, extra = {}) {
    svg.append(svgNode('text', { x: px, y: py, 'text-anchor': 'middle', ...extra }, String(value)));
  }
  for (const v of [-6, -3, 0, 3, 6]) {
    line(x(v), 22, x(v), 302, v ? '#dce2ee' : '#99a6bf');
    label(x(v), 324, v);
  }
  for (const v of [-2, 0, 2]) {
    line(65, y(v), 517, y(v), v ? '#dce2ee' : '#99a6bf');
    label(48, y(v) + 5, v);
  }
  label(291, 355, 'Standardized OLS residual');
  label(0, 0, 'Neighbor mean', { transform: 'translate(19 162) rotate(-90)' });
  const slope = rows.reduce((s, d) => s + d.z * d.neighbor, 0) / rows.reduce((s, d) => s + d.z ** 2, 0);
  label(150, 57, 'Moran’s I = ' + slope.toFixed(3), { 'font-weight': 'bold' });
  const marks = rows.map(d => svgNode('circle', { cx: x(d.z), cy: y(d.neighbor), r: 3.1 }));
  svg.append(...marks);
  line(x(-6.35), y(-6.35 * slope), x(6.35), y(6.35 * slope), '#383e72', 2.5);
  inspect(svg, marks, i => area(rows[i]) + '\nOLS residual ' + signed(rows[i].z) +
    ' SD\nNeighbor mean ' + signed(rows[i].neighbor) + ' SD', e => {
    const pt = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse());
    let nearest, distance = 18 ** 2;
    rows.forEach((d, i) => {
      const dist = (x(d.z) - pt.x) ** 2 + (y(d.neighbor) - pt.y) ** 2;
      if (dist < distance) { distance = dist; nearest = i; }
    });
    return nearest;
  });
}

function drawModels() {
  const plot = document.querySelector('.model-plot');
  const position = v => (v + .15) * 200 + '%';
  for (const [model, value] of [['OLS', .312401], ['Spatial lag', -.082412],
    ['Spatial error', -.094532], ['Adaptive GWR', .033425]]) {
    const row = document.createElement('button');
    row.type = 'button';
    row.style.setProperty('--point', position(value));
    row.innerHTML = '<span>' + model + '</span><strong>' + signed(value) + '</strong><span class="bar"></span>';
    const display = e => show(row, model + ' · 1,720 groups\nMoran’s I ' + signed(value, 5) + ' (unitless)', e);
    row.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') display(e); });
    row.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') hide(); });
    row.addEventListener('click', e => display(e.detail ? e : null));
    row.addEventListener('focus', () => display());
    row.addEventListener('blur', hide);
    plot.append(row);
  }
  const axis = document.createElement('div');
  axis.className = 'model-axis';
  axis.innerHTML = '<span>' + [-.1, 0, .3].map(v => '<b style="left:' + position(v) + '">' + v + '</b>').join('') + '</span>';
  plot.append(axis);
}

drawModels();
fetch(new URL('../assets/projects/philadelphia-home-values.json', import.meta.url))
  .then(response => {
    if (!response.ok) throw new Error('Block group data unavailable');
    return response.json();
  })
  .then(rows => {
    drawMap('values', rows, 'value', [30000, 50000, 75000, 125000],
      ['Under $30k', '$30k to <$50k', '$50k to <$75k', '$75k to <$125k', '$125k or more'],
      d => 'Median value ' + dollars.format(d.value) + ' USD');
    drawScatter(rows);
    drawMap('errors', rows, 'ols', [-.3, -.1, .1, .3],
      ['Below −0.3', '−0.3 to <−0.1', '−0.1 to <0.1', '0.1 to <0.3', '0.3 or more'],
      d => 'OLS ' + signed(d.ols) + ' log units\nSpatial lag ' + signed(d.lag) + ' log units');
    drawMap('local-fit', rows, 'local', [.4, .5, .65, .8],
      ['Below 0.40', '0.40 to <0.50', '0.50 to <0.65', '0.65 to <0.80', '0.80 or more'],
      d => 'Local R² ' + d.local.toFixed(3) + ' (unitless)');
  })
  .catch(error => {
    console.error(error);
    document.querySelectorAll('.housing-chart svg').forEach(svg => {
      svg.replaceWith('Chart data could not load. Please refresh the page.');
    });
  });
