for (const derivation of document.querySelectorAll('.math-derivation')) {
  const panels = [...derivation.querySelector('ol').children];
  const nav = derivation.querySelector('.math-navigation');
  const back = nav.querySelector('[data-back]');
  const next = nav.querySelector('[data-next]');
  const key = derivation.id;
  let active = 0;
  function show(index) {
    active = Math.max(0, Math.min(panels.length - 1, index));
    panels.forEach((panel, i) => { panel.hidden = i !== active; });
    back.disabled = active === 0;
    next.disabled = active === panels.length - 1;
    nav.querySelector('output').textContent = (active + 1) + ' / ' + panels.length + ' · ' + panels[active].querySelector('h4').textContent;
  }
  back.addEventListener('click', () => { show(active - 1); if (back.disabled) next.focus(); });
  next.addEventListener('click', () => { show(active + 1); if (next.disabled) back.focus(); });
  const initial = Number(new URL(location.href).searchParams.get(key));
  show(Number.isInteger(initial) ? initial : 0);
  function revealFragment() {
    const target = document.getElementById(location.hash.slice(1));
    const index = target ? panels.findIndex(panel => panel.contains(target)) : -1;
    if (index >= 0) show(index);
  }
  revealFragment();
  addEventListener('hashchange', revealFragment);
  nav.hidden = false;
  addEventListener('course:language-change', ({detail}) => { detail.url.searchParams.set(key, active); });
}

// Native disclosure handles touch and keyboard. A mouse can preview a symbol
// without pinning it; a click keeps the definition open when the pointer leaves.
for (const item of document.querySelectorAll('.math-symbol')) {
  let preview = false;
  item.addEventListener('pointerenter', event => {
    if (event.pointerType === 'mouse' && !item.open) { item.open = true; preview = true; }
  });
  item.addEventListener('pointerleave', () => {
    if (preview) item.open = false;
    preview = false;
  });
  item.querySelector('summary').addEventListener('click', event => {
    if (preview) { event.preventDefault(); preview = false; }
  });
  item.addEventListener('keydown', event => {
    if (event.key === 'Escape') { item.open = false; preview = false; item.querySelector('summary').focus(); }
  });
}

for (const link of document.querySelectorAll('[data-math-plot] .math-control, [data-math-plot] .katex a[href^="#"]')) {
  const input = document.getElementById(link.hash.slice(1));
  // The labelled link below the equation is the keyboard/screen-reader equivalent.
  if (link.closest('.katex-html')) link.tabIndex = -1;
  const control = input.closest('.control');
  const highlight = on => {
    control.classList.toggle('math-selected', on);
    document.querySelector(link.closest('[data-math-plot]').dataset.mathPlot)?.classList.toggle('math-selected', on);
  };
  link.addEventListener('pointerenter', () => highlight(true));
  link.addEventListener('pointerleave', () => highlight(false));
  link.addEventListener('focus', () => highlight(true));
  link.addEventListener('blur', () => highlight(false));
  input.addEventListener('focus', () => highlight(true));
  input.addEventListener('blur', () => highlight(false));
}

// Keep the physical label attached to the expression, including on narrow screens.
// Without scripts the caption links to the same explanation lower in the figure.
for (const equation of document.querySelectorAll('.annotated-equation')) {
  const terms = [...equation.querySelectorAll('.eq-term')];
  const notes = terms.map(term => document.getElementById(term.getAttribute('aria-controls')));
  function selectTerm(selected) {
    terms.forEach((term, index) => {
      term.setAttribute('aria-pressed', String(index === selected));
      notes[index].hidden = index !== selected;
    });
  }
  terms.forEach((term, index) => {
    term.setAttribute('role', 'button');
    term.setAttribute('aria-describedby', notes[index].id);
    term.addEventListener('click', event => {
      event.preventDefault();
      selectTerm(index);
      term.parentElement.querySelector('input')?.focus({preventScroll: true});
    });
    term.addEventListener('keydown', event => {
      if (event.key === ' ') { event.preventDefault(); term.click(); }
    });
    const control = document.getElementById(term.dataset.eqControl);
    if (!control) return;
    control.addEventListener('input', () => selectTerm(index));
    const factor = term.parentElement;
    if (!factor.contains(control)) {
      const label = document.createElement('label');
      label.className = 'eq-inline-slider';
      const name = document.createElement('span'), number = document.createElement('output');
      const units = document.getElementById('eq-unit-' + control.id);
      if (units) name.append(units.content.cloneNode(true));
      const slider = document.createElement('input');
      slider.type = 'range';
      slider.id = equation.id + '-input-' + index;
      label.htmlFor = slider.id;
      slider.dataset.controlSource = control.id;
      number.htmlFor.add(slider.id);
      for (const property of ['min', 'max', 'step']) slider[property] = control[property];
      const sourceLabel = control.labels[0]?.cloneNode(true);
      sourceLabel?.querySelectorAll('.katex,output,input').forEach(node => node.remove());
      const spoken = sourceLabel?.textContent.trim() || term.querySelector('.eq-caption').textContent;
      slider.setAttribute('aria-label', spoken);
      slider.setAttribute('aria-describedby', notes[index].id);
      const refresh = () => { slider.value = control.value; number.value = control.value; };
      slider.addEventListener('input', () => {
        control.value = slider.value;
        control.dispatchEvent(new Event('input', {bubbles:true}));
      });
      control.addEventListener('input', refresh);
      addEventListener('pageshow', refresh);
      if (control.closest('#lab')) document.addEventListener('course:lab-result', refresh);
      refresh();
      label.append(name, number, slider);
      factor.append(label);
    }
  });
  selectTerm(Number(equation.dataset.initialTerm));
}

// Every copy displays the value produced by the original experiment, including
// values restored from a shared link. No model is evaluated again for a copy.
for (const output of document.querySelectorAll('output[data-result-source]')) {
  const source = document.getElementById(output.dataset.resultSource);
  const refresh = () => {
    if (source.textContent && output.value !== source.textContent) output.value = source.textContent;
  };
  new MutationObserver(refresh).observe(source, {childList:true, characterData:true, subtree:true});
  refresh();
}
