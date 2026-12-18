// Build the static site from the design canvas (Main.dc.html, English.dc.html).
// Usage: node build.mjs <canvasProjectDir> <siteDir>
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import os from 'node:os';

const [src, out] = process.argv.slice(2);
const read = (f) => fs.readFileSync(path.join(src, f), 'utf8');

// ---------- template engine (same code ships to the browser) ----------
const ENGINE = String.raw`
function esc(v){return String(v==null?'':v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function renderTpl(t, vals){
  t = t.replace(/<sc-for list="\{\{(\w+)\}\}" as="(\w+)"[^>]*>([\s\S]*?)<\/sc-for>/g, function(_, list, as, body){
    return (vals[list]||[]).map(function(item, i){
      return body.replace(new RegExp('onClick="\\{\\{'+as+'\\.(\\w+)\\}\\}"','g'), 'data-list="'+list+'" data-i="'+i+'" data-fn="$1"')
                 .replace(new RegExp('\\{\\{'+as+'\\.(\\w+)\\}\\}','g'), function(_, k){return esc(item[k]);});
    }).join('');
  });
  t = t.replace(/onClick="\{\{(\w+)\}\}"/g, 'data-act="$1"');
  return t.replace(/\{\{(\w+)\}\}/g, function(_, k){return esc(vals[k]);});
}`;
const engine = new Function(ENGINE + '; return {renderTpl, esc};')();

// find the full element that starts at index i (tag name from the source)
function elementAt(s, i) {
  const name = /^<([a-z0-9]+)/i.exec(s.slice(i))[1];
  const re = new RegExp('<(/?)' + name + '\\b[^>]*>', 'gi');
  re.lastIndex = i; let depth = 0, m;
  while ((m = re.exec(s))) {
    depth += m[1] ? -1 : 1;
    if (depth === 0) {
      const openEnd = s.indexOf('>', i) + 1;
      return { start: i, openEnd, innerEnd: m.index, end: re.lastIndex };
    }
  }
  throw new Error('unbalanced ' + name);
}

function parseCanvas(file) {
  const s = read(file);
  const helmet = s.slice(s.indexOf('<helmet>') + 8, s.indexOf('</helmet>'));
  const body = s.slice(s.indexOf('</helmet>') + 9, s.indexOf('</x-dc>')).trim();
  const m = /<script type="text\/x-dc"[^>]*>([\s\S]*?)<\/script>/.exec(s);
  return { helmet, body, script: m ? m[1] : '' };
}

// ---------- MAIN PAGE ----------
const main = parseCanvas('Main.dc.html');
let body = main.body;

// islands = parts of the page that change when a visitor clicks
const islandStarts = {
  books: '<section id="books"',
  compass: '<section id="compass"',
  speaking: '<section id="speaking"',
  reesha: '<div style="flex: 999 1 460px; min-width: 0">\n<a data-ep-card'
};
const templates = {};
for (const [name, marker] of Object.entries(islandStarts)) {
  const i = body.indexOf(marker);
  if (i < 0) throw new Error('island not found: ' + name);
  const el = elementAt(body, i);
  templates[name] = body.slice(el.openEnd, el.innerEnd);
  const open = body.slice(el.start, el.openEnd).replace(/^<([a-z]+)/, '<$1 data-island="' + name + '"');
  body = body.slice(0, el.start) + open + '\n@@ISLAND:' + name + '@@\n' + body.slice(el.innerEnd);
}

// evaluate the component with its default state
const ctx = { console };
vm.createContext(ctx);
vm.runInContext('class DCLogic{constructor(p){this.props=p||{};this.state={};}setState(s){Object.assign(this.state,s);}}\n' + main.script + '\nthis.Component = Component;', ctx);
const comp = new ctx.Component({});
const vals = comp.renderVals();

body = engine.renderTpl(body, vals);
for (const name of Object.keys(templates)) body = body.replace('@@ISLAND:' + name + '@@', engine.renderTpl(templates[name], vals));
if (/\{\{|<sc-for/.test(body)) throw new Error('unrendered holes left');

fs.writeFileSync(path.join(out, 'js/islands.js'),
  '// Generated from the design canvas. Interactive parts of the page.\n' +
  '(function(){\n' + ENGINE + '\nclass DCLogic{constructor(p){this.props=p||{};this.state={};}setState(s){Object.assign(this.state,s);window.__rerender&&window.__rerender();}}\n' +
  main.script + '\nvar T=' + JSON.stringify(templates) + ';\n' +
  `var comp=new Component({}), vals=comp.renderVals();
window.__rerender=function(){vals=comp.renderVals();for(var k in T){var el=document.querySelector('[data-island="'+k+'"]');if(el)el.innerHTML=renderTpl(T[k],vals);}};
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-fn],[data-act]');if(!b)return;
  if(b.dataset.act){var f=vals[b.dataset.act];if(typeof f==='function'){e.preventDefault();f();}return;}
  var it=(vals[b.dataset.list]||[])[+b.dataset.i];if(it&&typeof it[b.dataset.fn]==='function'){e.preventDefault();it[b.dataset.fn]();}
});
})();\n`);

export const built = { body, helmet: main.helmet, english: parseCanvas('English.dc.html') };
fs.writeFileSync(process.env.FAB_BUILT || path.join(os.tmpdir(), 'fab-built.json'), JSON.stringify(built));
console.log('main body', body.length, 'islands', Object.keys(templates).join(','));
