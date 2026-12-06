import assert from 'node:assert/strict';
import {chromium} from '@playwright/test';

const base = process.env.COURSE_URL || 'http://127.0.0.1:8787/';
const browser = await chromium.launch();
const errors = [];
try {
  for (const language of ['en', 'zh']) for (const width of [320, 1440]) {
    const context = await browser.newContext({viewport: {width, height: 900}, reducedMotion: 'reduce',
      colorScheme: width === 320 ? 'dark' : 'light'});
    const local = new URL(base).origin + '/**';
    await context.route(local, async route => route.fulfill({response: await route.fetch({maxRetries:2})}));
    await context.route('https://www.youtube-nocookie.com/**', route => route.fulfill({body: ''}));
    const page = await context.newPage();
    page.on('pageerror', e => errors.push(e.message));
    page.on('response', r => { if (r.url().includes('/katex/') && !r.ok()) errors.push(r.url()); });
    const url = new URL('e04-coherence/index' + (language === 'zh' ? '.zh' : '') + '.html', base);
    await page.goto(url.href + '?concept=coherence#idea');
    await page.locator('#fringe-equation:visible').waitFor();
    await page.evaluate(() => document.fonts.ready);
    assert.ok(await page.locator('#idea .katex-mathml math').count() >= 10);
    assert.equal(await page.locator('.katex-error').count(), 0);
    const symbol = page.locator('.math-symbol').nth(1);
    await symbol.locator('summary').focus();
    await page.keyboard.press('Enter');
    assert.ok(await symbol.locator('p').isVisible());
    await page.keyboard.press('Escape');
    assert.ok(await symbol.locator('p').isHidden());

    const steps = page.locator('#spectrum-steps');
    assert.deepEqual(await steps.locator(':scope > ol > li:visible').evaluateAll(nodes => nodes.map(n => n.id)),
      ['spectrum-delay', 'spectrum-two-lines', 'spectrum-continuum']);
    assert.ok(await steps.locator('#spectrum-two-lines #two-frequencies-delay').isVisible());
    assert.ok(await steps.locator('#spectrum-continuum #fourier-integral').isVisible());
    await page.locator('#two-frequencies-delay').focus();
    await page.locator('#two-frequencies-delay').press('Home');
    await page.locator('#two-frequencies-delay').press('ArrowRight');
    assert.equal(await page.locator('#two-frequencies-result-angle').textContent(), '3.6°');

    // The formula contains a real slider and updates the main model as well.
    const phaseTerm = page.locator('#lab-fringe-terms [data-eq-control="phase"]');
    await phaseTerm.click();
    const inFormula = page.locator('#lab-fringe-terms .eq-factor').last().locator('input');
    assert.ok(await inFormula.evaluate(n => n === document.activeElement));
    await inFormula.press('End');
    assert.equal(await page.locator('#phase').inputValue(), '180');
    await page.waitForFunction(() => document.querySelector('[data-fringe="normalized"]').textContent === '0.000');
    for (const [key, expected] of Object.entries({background:'2.000', interference:'-2.000', total:'0.000'})) {
      assert.equal(await page.locator('[data-fringe="' + key + '"]').innerText(), expected);
    }
    await page.locator('[data-preset="0"]').click();
    await page.waitForFunction(() => document.querySelector('[data-fringe="normalized"]').textContent === '1.000');
    await page.locator('#reset').click();
    await page.waitForFunction(() => document.querySelector('[data-fringe="normalized"]').textContent === '2.000');

    assert.ok(await page.locator('#camera-terms .eq-caption').first().isVisible());
    const phi = page.locator('#explore-interference-phase');
    await phi.focus();
    await phi.press('Home');
    await page.locator('#explore-interference-coherence').press('Home');
    assert.equal(await page.locator('#explore-interference [data-value="total"]').innerText(), '2.00');
    const flat = await page.locator('.eq-fringes canvas').evaluate(el =>
      [...el.getContext('2d').getImageData(0, 0, el.width, 1).data].filter((v,i) => i % 4 === 0));
    assert.equal(new Set(flat).size, 1);
    async function adjust(id, value) {
      await page.locator(id).evaluate((el, v) => {
        el.value = v; el.dispatchEvent(new Event('input', {bubbles:true}));
      }, String(value));
    }
    const visibility = page.locator('[data-result-source="explore-interference-result-visibility"]').first();
    await adjust('#visibility-factors-input-0', .2);
    await adjust('#visibility-factors-input-1', .5);
    assert.equal(await visibility.textContent(), '0.37');
    assert.equal(await page.locator('#explore-interference-coherence').inputValue(), '0.5');
    await adjust('#explore-interference-balance', 1);
    assert.equal(await page.locator('#visibility-factors-input-0').inputValue(), '1');
    assert.equal(await visibility.textContent(), '0.50');
    const envelope = page.locator('[data-result-source="spectrum-visibility"]');
    await adjust('#fourier-integral-input-0', 30);
    await adjust('#fourier-integral-input-1', 5);
    assert.equal(await envelope.textContent(), '0.417');
    await adjust('#fourier-integral-input-1', 0);
    assert.equal(await envelope.textContent(), '1.000');
    await adjust('#frequency-sum-input-0', .75);
    await adjust('#frequency-sum-input-1', 50);
    assert.equal(await page.locator('[data-result-source="two-frequencies-result-visibility"]').textContent(), '0.50');
    await adjust('#two-frequencies-fraction', .5);
    await adjust('#two-frequencies-delay', 50);
    assert.ok(await page.locator('#two-frequencies [data-arrow=sum]').isHidden());
    await adjust('#two-frequencies-delay', 100);
    assert.ok(await page.locator('#two-frequencies [data-arrow=sum]').isVisible());
    for (const [id, setting, key, expected] of [
      ['#beat-exposure-duration', 100, 'different', '0.000'], ['#beat-exposure-duration', 50, 'different', '0.637'],
      ['#two-frequencies-delay', 50, 'visibility', '0.00'], ['#two-frequencies-delay', 100, 'visibility', '1.00'],
      ['#uniform-source-spacing', 55, 'visibility', '0.00'], ['#uniform-source-spacing', 80, 'signed', '-0.22'],
      ['#speckle-average-weight', 0, 'contrast', '1.000'], ['#speckle-average-weight', 1, 'contrast', '0.707'],
      ['#mode-powers-fraction', 1, 'total', '0.20'], ['#mode-powers-fraction', 0, 'total', '0.80'],
    ]) {
      await adjust(id, setting);
      const card = id.slice(0, id.lastIndexOf('-'));
      assert.equal(await page.locator(card + ' [data-value="' + key + '"]').textContent(), expected);
    }
    for (const family of ['camera-terms','fourier-integral','angular-average','speckle-weights','mutual-modes','output-modes']) {
      const figure = page.locator('#' + family);
      assert.ok(await figure.locator('.eq-term .katex').count() >= 2);
      assert.equal(await figure.locator('.eq-caption').count(), await figure.locator('.eq-note').count());
    }
    await page.evaluate(() => {
      for (const details of document.querySelectorAll('main details')) details.open = true;
    });
    const overflow = await page.locator('.math-lines .katex-html').evaluateAll(nodes => nodes
      .filter(n => n.getClientRects().length && n.scrollWidth > n.closest('.math-lines').clientWidth + 1)
      .map(n => n.parentElement.querySelector('annotation').textContent));
    assert.deepEqual(overflow, [], language + ' displayed equations at ' + width);
    assert.deepEqual(await page.locator('.eq-expression,.eq-piece').evaluateAll(nodes => nodes
      .filter(n => n.clientWidth && n.scrollWidth > n.clientWidth + 2)
      .map(n => n.closest('.annotated-equation').id)), []);
    await page.goto(url.href + '?spectrum-steps=1#guide-spectrum');
    assert.ok(await page.locator('#frequency-pairs').isVisible());
    await page.goto(url.href + '?spectrum-steps=2#spectrum-steps');
    assert.ok(await page.locator('#frequency-sum').isVisible());
    await page.goto(url.href + '#frequency-sum');
    assert.ok(await page.locator('#frequency-sum').isVisible());
    await context.unrouteAll({behavior:'wait'});
    await context.close();

    if (width === 320) {
      const staticPage = await browser.newPage({javaScriptEnabled:false, viewport:{width, height:900}});
      await staticPage.route('https://www.youtube-nocookie.com/**', route => route.fulfill({body:''}));
      await staticPage.goto(url.href + '#guide-spectrum');
      assert.equal(await staticPage.locator('#spectrum-steps > ol > li:visible').count(), 3);
      assert.ok(await staticPage.locator('#spectrum-steps math').count() >= 6);
      assert.ok(await staticPage.locator('#spectrum-two-lines .phasor-sum').isVisible());
      await staticPage.close();
    }
  }
  assert.deepEqual(errors, []);
  console.log('PASS E04 bilingual typesetting, keyboard, numerical readout, mobile equations and static derivation.');
} finally { await browser.close(); }
