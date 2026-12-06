import {sinc} from '../shared/math.js';
import {interferenceTerm} from './model.js';

const degrees = Math.PI / 180;
const fixed = (n, digits = 2) => (Math.abs(n) < 0.5 * 10 ** -digits ? 0 : n).toFixed(digits);

function fringes(canvas, base, balance, coherence, phase) {
  // Use the same linear grey scale (I=0..4) for every setting. The centre is x=0.
  const ctx = canvas.getContext('2d');
  const centre = Math.floor(canvas.width / 2);
  for (let x = 0; x < canvas.width; x++) {
    const angle = (x - centre) * 8 * Math.PI / canvas.width + phase;
    const value = base + interferenceTerm(1, balance, coherence, angle);
    const grey = Math.round(255 * value / 4);
    ctx.fillStyle = 'rgb(' + grey + ',' + grey + ',' + grey + ')';
    ctx.fillRect(x, 0, 1, canvas.height);
  }
}

const experiments = {
  'beat-exposure'({duration}) {
    // Rectangular time average of a phasor at the 10 THz difference frequency.
    return {different: fixed(Math.abs(sinc(duration / 100)), 3), same: '1.000'};
  },
  'explore-interference'({phase, coherence, balance}, card) {
    const base = 1 + balance;
    const cross = interferenceTerm(1, balance, coherence, phase * degrees);
    fringes(card.querySelector('canvas'), base, balance, coherence, phase * degrees);
    return {base: fixed(base), cross: (cross >= 0.005 ? '+' : '') + fixed(cross),
      total: fixed(base + cross), visibility: fixed(2 * Math.sqrt(balance) * coherence / base)};
  },
  'two-frequencies'({delay, fraction}, card) {
    const cycles = 10 * delay * 0.001; // THz × fs
    const angle = 2 * Math.PI * cycles;
    const x = 1 - fraction + fraction * Math.cos(angle), y = fraction * Math.sin(angle);
    const visibility = Math.hypot(x, y);
    for (const [name, length, rotation] of [
      ['first', 1 - fraction, 0], ['second', fraction, angle], ['sum', visibility, Math.atan2(y, x)],
    ]) {
      const arrow = card.querySelector('[data-arrow="' + name + '"]');
      arrow.style.width = (length * 45) + '%';
      arrow.style.transform = 'rotate(' + (-rotation) + 'rad)';
      arrow.hidden = length < 1e-10;
    }
    return {angle: fixed(cycles * 360, 1) + '°', visibility: fixed(visibility)};
  },
  'uniform-source'({spacing}) {
    const q = spacing * .010 / .550;
    return {q: fixed(q), signed: fixed(sinc(q)), visibility: fixed(Math.abs(sinc(q)))};
  },
  'speckle-average'({weight}) {
    const effective = (1 + weight) ** 2 / (1 + weight ** 2);
    return {effective: fixed(effective), contrast: fixed(1 / Math.sqrt(effective), 3)};
  },
  'mode-powers'({fraction}) {
    const first = (1 - fraction) * .80, second = fraction * .20;
    return {first: fixed(first), second: fixed(second), total: fixed(first + second)};
  },
};

for (const card of document.querySelectorAll('[data-experiment]')) {
  const inputs = [...card.querySelectorAll('[data-input]')];
  const params = new URL(location.href).searchParams;
  function render() {
    const state = {};
    for (const input of inputs) {
      state[input.dataset.input] = input.valueAsNumber;
      input.labels[0].querySelector('output').value = input.value + input.dataset.unit;
    }
    const values = experiments[card.dataset.experiment](state, card);
    for (const output of card.querySelectorAll('[data-value]')) output.textContent = values[output.dataset.value];
  }
  for (const input of inputs) {
    const saved = params.get(input.id);
    if (saved !== null && saved.trim() && Number.isFinite(Number(saved))) input.value = saved;
    input.addEventListener('input', render);
  }
  render();
  for (const input of inputs) input.labels[0].hidden = false;
  card.classList.add('eq-running');
  addEventListener('course:language-change', ({detail}) => {
    for (const input of inputs) if (input.value !== input.defaultValue) detail.url.searchParams.set(input.id, input.value);
    else detail.url.searchParams.delete(input.id);
  });
}
