const layoutSection = document.querySelector('#strip-layouts');
const collateral = 'https://www.orthoinfo.org/diseases--conditions/collateral-ligament-injuries/';
const layouts = {
  hex: {
    title: 'Default · Hexagonal strip layout',
    anatomy: 'Six PANI–PAMPSA strips leave small corner gaps and outline a hexagon around the front of the knee.',
    prototype: 'Both 3D models use this arrangement.',
    measure: 'Compare knee flexion and strip retention after repeated bending.',
    outline: true,
    source: '#beta-comparison'
  },
  front: {
    title: 'Patella · Frontal impact',
    anatomy: 'A direct blow to the front can injure the kneecap.',
    prototype: 'Compare three staggered horizontal strips over the patellar footprint, embedded under a continuous foam face, with a perimeter-only layout using the same polymer mass.',
    measure: 'Measure peak transmitted force and map pressure at the center and strip edges.',
    strips: [[135,101,65],[121,121,69],[139,141,62]], marker: [168,120], arrow: 'M170 45 V86 l-6 -9 m6 9 l6 -9',
    source: 'https://www.orthoinfo.org/diseases--conditions/common-knee-injuries/'
  },
  mcl: {
    title: 'MCL · Blow from the lateral side',
    anatomy: 'The MCL is on the medial side. A blow from the lateral side can push the knee inward (valgus) and load the MCL.',
    prototype: 'Test a three-strip array on the lateral impact-facing flank. Compare with the centered layout. The red marker shows the medial ligament region.',
    measure: 'Measure flank pressure, peak transmitted force and valgus rotation on an articulated knee surrogate.',
    strips: [[108,97,32],[100,120,32],[108,143,32]], marker: [221,121], arrow: 'M23 121 H93 l-9 -6 m9 6 l-9 6',
    source: collateral
  },
  lcl: {
    title: 'LCL · Blow from the medial side',
    anatomy: 'The LCL is on the lateral side. A blow from the medial side can push the knee outward (varus) and load the LCL.',
    prototype: 'Mirror the three-strip flank array onto the medial impact-facing side. Compare with the centered layout.',
    measure: 'Measure flank pressure, peak transmitted force and varus rotation on an articulated knee surrogate.',
    strips: [[200,97,32],[208,120,32],[200,143,32]], marker: [119,121], arrow: 'M317 121 H247 l9 -6 m-9 6 l9 6',
    source: collateral
  },
  twist: {
    title: 'ACL / meniscus · Pivoting and twisting',
    anatomy: 'The ACL and menisci are inside the joint. Cutting or landing can load the ACL, while twisting under load can injure a meniscus.',
    prototype: 'Keep the centered layout as an impact-test reference. A targeted external strip layout for these internal loads has no established benefit.',
    measure: 'Use a separate torsion test to measure joint rotation and torque. A soccer-ball impact cannot answer the pivoting question.',
    strips: [[135,101,65],[121,121,69],[139,141,62]], marker: [170,120], arrow: 'M142 76 Q169 49 197 76 l-10 -2 m10 2 l-2 -10',
    source: 'https://orthoinfo.aaos.org/globalassets/pdfs/about-your-knee.pdf'
  }
};
const layoutButtons = [...layoutSection.querySelectorAll('button[data-layout]')];
function showLayout(key) {
  const layout = layouts[key];
  layoutButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.layout === key)));
  for (const field of ['title', 'anatomy', 'prototype', 'measure']) {
    layoutSection.querySelector(`[data-field="${field}"]`).textContent = layout[field];
  }
  const source = layoutSection.querySelector('[data-field="source"]');
  source.href = layout.source;
  source.textContent = layout.outline ? 'Beta design comparison' : 'AAOS injury mechanism ↗';
  layoutSection.querySelector('svg').setAttribute('aria-label', layout.title + '. Teal strips, red injury region and amber load direction.');
  if (layout.outline) {
    layoutSection.querySelector('svg').setAttribute('aria-label', 'Six strips forming a hexagonal outline around the front of the knee');
    const corners = [[205,120],[188,95],[152,95],[135,120],[152,145],[188,145]];
    layoutSection.querySelector('[data-diagram]').innerHTML = corners.map(([x,y], i) => {
      const [nextX,nextY] = corners[(i+1)%corners.length];
      const dx = (nextX-x)*.10, dy = (nextY-y)*.10;
      return '<path d="M'+(x+dx)+' '+(y+dy)+' L'+(nextX-dx)+' '+(nextY-dy)+'" stroke="#64e8d6" stroke-width="6" stroke-linecap="butt"/>';
    }).join('');
    return;
  }
  layoutSection.querySelector('[data-diagram]').innerHTML =
    layout.strips.map(([x,y,width]) => `<rect x="${x}" y="${y}" width="${width}" height="11" rx="4" fill="#64e8d6"/>`).join('') +
    `<circle cx="${layout.marker[0]}" cy="${layout.marker[1]}" r="14" fill="none" stroke="#ff8389" stroke-width="3" stroke-dasharray="4 3"/>
    <path d="${layout.arrow}" fill="none" stroke="#ffd17a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>`;
}
layoutButtons.forEach(button => button.addEventListener('click', () => showLayout(button.dataset.layout)));
showLayout('hex');
