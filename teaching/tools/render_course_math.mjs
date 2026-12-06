// Typeset authored lesson text at build time. Readers need neither JS nor a CDN.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import katex from 'katex';

const root = fileURLToPath(new URL('../', import.meta.url));
const dist = path.join(root, 'node_modules/katex/dist');
const assets = path.join(root, 'shared/katex');
fs.mkdirSync(path.join(assets, 'fonts'), {recursive: true});
for (const font of fs.readdirSync(path.join(dist, 'fonts')).filter(f => f.endsWith('.woff2'))) {
  fs.copyFileSync(path.join(dist, 'fonts', font), path.join(assets, 'fonts', font));
}
const css = fs.readFileSync(path.join(dist, 'katex.min.css'), 'utf8')
  .replace(/,url\([^)]*\.(?:ttf|woff)\) format\("[^"]+"\)/g, '');
fs.writeFileSync(path.join(assets, 'katex.min.css'), css);
fs.copyFileSync(path.join(dist, '../LICENSE'), path.join(assets, 'LICENSE.txt'));

const expressions = new Map();
function typeset(tex, displayMode) {
  const key = JSON.stringify([tex, displayMode]);
  if (!expressions.has(key)) {
    const markup = katex.renderToString(tex, {
      displayMode, output: 'htmlAndMathml', throwOnError: true,
      macros: {
        '\\bgterm': '\\htmlClass{math-base}{#1}',
        '\\signal': '\\htmlClass{math-signal}{#1}',
        '\\widthterm': '\\htmlClass{math-width}{#1}',
      },
      strict: code => code === 'htmlExtension' ? 'ignore' : 'error',
      trust: ctx => (ctx.command === '\\htmlClass' && ['math-base','math-signal','math-width'].includes(ctx.class))
        || (ctx.command === '\\href' && /^#[A-Za-z][\w-]*$/.test(ctx.url)),
    });
    expressions.set(key, markup);
  }
  return expressions.get(key);
}
const notations = JSON.parse(fs.readFileSync(0, 'utf8'));
for (const file of process.argv.slice(2)) {
  const aliases = notations[path.basename(path.dirname(file))] ?? {};
  const tokens = Object.keys(aliases).sort((a, b) => b.length - a.length)
    .map(token => token.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  const pattern = new RegExp([/\\\((.*?)\\\)|\\\[(.*?)\\\]/.source, ...tokens].join('|'), 'gs');
  const html = fs.readFileSync(file, 'utf8');
  // Delimiters are permitted only in text. Leave JSON, attributes, and code alone.
  const parts = html.split(/(<(?:script|style|pre|code)\b[^>]*>[\s\S]*?<\/(?:script|style|pre|code)>|<!--[\s\S]*?-->|<[^>]+>)/gi);
  for (let i = 0; i < parts.length; i += 2) {
    parts[i] = parts[i].replace(pattern, (matched, small, large) => {
      const tex = (large ?? small ?? aliases[matched]).replaceAll('&amp;', '&').replaceAll('&lt;', '<').replaceAll('&gt;', '>');
      return typeset(tex, large !== undefined);
    });
  }
  fs.writeFileSync(file, parts.join(''));
}
