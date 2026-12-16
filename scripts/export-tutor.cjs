// Windows authoring command; student use requires neither these tools nor local files.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const c = require('./tutor/common.cjs');
const {root, name, source, web, posix, read, hash, files, run, quarto, pandoc,
  parseSource, nodes, attr, text, str, para, link, documents, skillName, claudeSkill, withoutImages, textSkill, geminiSkill,
  figureRegister, figuresLine, inlineMd, imageLine, pngName, geminiRenames, geminiNames, figureDataChapters, hasData, registerPath, registerRanges, registerDataStarts} = c;
const {bookChapters, cardFor, createPlan} = require('./tutor/plans.cjs');
const args = process.argv.slice(2);
const option = flag => args.includes(flag) ? args[args.indexOf(flag) + 1] : undefined;
for (const arg of args.filter(x => x.startsWith('--'))) {
  assert(['--quarto', '--rscript', '--skip-figures'].includes(arg), `Unknown option: ${arg}`);
}
const q = quarto(option('--quarto'));
const book = bookChapters(q);
const bundled = book.filter(d => documents.some(x => x.kind === 'chapter' && x.id === d.id));
assert.deepEqual(bundled.map(d => d.id), documents.filter(d => d.kind === 'chapter').map(d => d.id), 'Export order must follow the book');
const manifest = JSON.parse(read(path.join(source, 'plugin.json')));
const version = manifest.version;
assert.equal(manifest.name, name);
assert.match(version, /^\d+\.\d+\.\d+$/);
assert(manifest.extensions['com.openai'].interface.shortDescription.length <= 30);
const workRoot = path.join(root, 'tmp');
fs.mkdirSync(workRoot, {recursive: true});
const work = fs.mkdtempSync(path.join(workRoot, 'tutor-export-'));
const stage = path.join(work, name);
fs.cpSync(source, stage, {recursive: true});
const refs = path.join(stage, 'skills/statistika-tutor/references');
const write = (relative, body) => {
  const target = path.join(refs, relative);
  fs.mkdirSync(path.dirname(target), {recursive: true});
  fs.writeFileSync(target, body, 'utf8');
};

if (!args.includes('--skip-figures')) {
  const r = option('--rscript') || (fs.existsSync('C:/Program Files/R/R-4.5.1/bin/Rscript.exe') ?
    'C:/Program Files/R/R-4.5.1/bin/Rscript.exe' : 'Rscript');
  for (const d of bundled) {
    console.log(`Obrázky kapitoly ${d.number}/${bundled.length}`);
    if (figureDataChapters.includes(d.id)) fs.rmSync(path.join(root, 'tmp/tutor-figures', d.id), {recursive: true, force: true});
    run(r, ['--vanilla', '-e', `Sys.setlocale('LC_CTYPE', '.UTF-8'); source('scripts/${d.id}.R', encoding='UTF-8')`]);
  }
}
// Czech wording of the bundled range, e.g. "1–10"; chapters outside it stay web-only.
const webOnly = book.filter(d => !bundled.some(b => b.id === d.id));
assert.deepEqual(bundled.map(d => d.number), bundled.map((_, i) => i + 1), 'Bundled chapters form the range 1–n');
const bundledRange = `1–${bundled.length}`;
// Two chapters read "11 a 12", a longer run "11–13".
const webOnlyRange = webOnly.length === 2 ? `${webOnly[0].number} a ${webOnly[1].number}` :
  webOnly.length ? `${webOnly[0].number}–${webOnly.at(-1).number}` : '';

const sourceRevision = run('git', ['rev-parse', 'HEAD']).trim();
const inputPaths = [...new Set([...documents.map(d => d.source), ...book.map(d => d.source),
  '_quarto.yml', ...bundled.map(d => cardFor(d.number)),
  ...bundled.map(d => `scripts/${d.id}.R`),
  'references.bib', 'styles/apa.csl', 'LICENSE-TEXT.md',
  'LICENSE', 'scripts/export-tutor.cjs', 'scripts/check-tutor.cjs', 'scripts/tutor/common.cjs', 'scripts/tutor/prepare.lua', 'scripts/tutor/plans.cjs',
  'scripts/tutor/svg-to-png.cjs', 'scripts/tutor/figure-data.R',
  ...files(source).map(f => posix(path.relative(root, f)))])];
const inputs = Object.fromEntries(inputPaths.map(f => [f, hash(path.join(root, f))]));
const sourceDirty = run('git', ['status', '--porcelain', '--', ...inputPaths]).trim() !== '';
const stamp = new Intl.DateTimeFormat('sv-SE', {timeZone: 'Europe/Prague', dateStyle: 'short'}).format(new Date());
const docs = documents.map(d => ({...d, ast: parseSource(q, d.source)}));
const idMap = new Map();
const pages = new Map(docs.map(d => [d.id, d]));

// A missing chapter may still be an authored cross-reference target, never bundled content.
for (const d of book.filter(d => !pages.has(d.id))) {
  pages.set(d.id, {...d, external: true, ast: parseSource(q, d.source)});
}
for (const d of pages.values()) {
  let figure = 0, table = 0;
  d.title = text(nodes(d.ast.blocks, 'Header')[0].c[2]);
  d.ids = new Set();
  for (const node of nodes(d.ast.blocks)) {
    const a = attr(node);
    if (!a?.[0]) continue;
    const id = a[0];
    assert(!d.ids.has(id), `${d.source}: duplicate identifier ${id}`);
    d.ids.add(id);
    const record = {doc: d, id};
    if (id.startsWith('fig-')) Object.assign(record, {label: 'Obrázek', number: `${d.number}.${++figure}`});
    if (id.startsWith('tbl-')) Object.assign(record, {label: 'Tabulka', number: d.number ? `${d.number}.${++table}` : ''});
    if (node.t === 'Header') record.title = text(node.c[2]);
    if (!idMap.has(id)) idMap.set(id, []);
    idMap.get(id).push(record);
  }
}

function targetFor(from, to, fragment = '') {
  if (to.external) return `${web}quarto/${to.id}.html${fragment ? '#' + fragment : ''}`;
  const relative = from.output === to.output ? '' : posix(path.relative(path.dirname(from.output), to.output));
  return `${relative}${fragment ? '#' + fragment : ''}` || path.basename(to.output);
}
function crossReferences(value, d) {
  if (Array.isArray(value)) {
    const result = [];
    for (const item of value) {
      const changed = crossReferences(item, d);
      if (item?.t === 'Cite' && Array.isArray(changed)) result.push(...changed);
      else result.push(changed);
    }
    return result;
  }
  if (!value || typeof value !== 'object') return value;
  if (value.t === 'Cite') {
    const flags = value.c[0].map(x => /^(fig|tbl|sec|eq|lst)-/.test(x.citationId));
    if (flags.some(Boolean)) {
      assert(flags.every(Boolean), `${d.source}: mixed bibliographic and cross-reference citation`);
      return value.c[0].flatMap((citation, i) => {
        const matches = idMap.get(citation.citationId) || [];
        const r = matches.find(m => m.doc.id === d.id) || (matches.length === 1 ? matches[0] : null);
        assert(r, `${d.source}: missing cross-reference ${citation.citationId}`);
        const label = r.number ? (citation.citationMode.t === 'SuppressAuthor' ? r.number : `${r.label} ${r.number}`) : r.title;
        assert(label, `Missing cross-reference label: ${r.id}`);
        return [...(i ? [str('; ')] : []), ...citation.citationPrefix,
          link(label, targetFor(d, r.doc, r.id)), ...citation.citationSuffix];
      });
    }
    return value;
  }
  return Object.fromEntries(Object.entries(value).map(([key, v]) => [key, crossReferences(v, d)]));
}

for (const d of docs) d.ast.blocks = crossReferences(d.ast.blocks, d);
const citedKeys = [...new Set(docs.flatMap(d => nodes(d.ast.blocks, 'Cite').flatMap(n => n.c[0].map(x => x.citationId))))].sort();
// One citeproc pass keeps name/year disambiguation identical across all files and the book.
const combined = {
  'pandoc-api-version': docs[0].ast['pandoc-api-version'],
  meta: {
    bibliography: {t: 'MetaString', c: 'references.bib'},
    csl: {t: 'MetaString', c: 'styles/apa.csl'},
    lang: {t: 'MetaString', c: 'cs'},
    'link-citations': {t: 'MetaBool', c: true},
    nocite: {t: 'MetaInlines', c: [{t: 'Cite', c: [[{citationId: '*', citationPrefix: [], citationSuffix: [],
      citationMode: {t: 'NormalCitation'}, citationNoteNum: 0, citationHash: 0}], [str('[@*]')]]}]}
  },
  blocks: docs.map(d => ({t: 'Div', c: [[`tutor-document-${d.id}`, [], []], d.ast.blocks]}))
};
const cited = JSON.parse(pandoc(q, ['--from=json', '--to=json', '--citeproc'], JSON.stringify(combined)));
const bibliography = cited.blocks.find(b => b.t === 'Div' && b.c[0][0] === 'refs');
assert(bibliography, 'Citation processor did not produce a bibliography');
bibliography.c[1] = bibliography.c[1].filter(b => citedKeys.includes(b.c?.[0]?.[0]?.replace(/^ref-/, '')));
assert.equal(bibliography.c[1].length, citedKeys.length, 'Incomplete bibliography');
// Pandoc's Markdown writer deliberately suppresses a generated Div named "refs".
// Keep the entry anchors, but serialize the already formatted bibliography as prose.
bibliography.c[0] = ['literatura-zdroje', [], []];
for (const item of bibliography.c[1]) item.c[0][1] = [];
const literature = {id: 'literatura', output: 'literatura.md', title: 'Literatura citovaná v přibalených materiálech', ids: new Set(['literatura-zdroje', ...citedKeys.map(k => `ref-${k}`)])};
pages.set(literature.id, literature);

function rewriteTarget(target, d) {
  if (/^[a-z][a-z0-9+.-]*:|^\/\//i.test(target)) return target;
  const [part, fragment = ''] = target.split('#');
  if (!part) {
    if (fragment.startsWith('ref-')) return targetFor(d, literature, fragment);
    assert(d.ids.has(fragment), `${d.id}: missing local anchor ${fragment}`);
    return target;
  }
  const page = path.basename(part).replace(/\.(qmd|html)$/, '');
  if (pages.has(page)) return targetFor(d, pages.get(page), fragment);
  // Interactive visualizations, statistical apps and the tutor download page are not bundled; they live only on the web.
  if ((/^(viz|app)_[a-z0-9_]+$/.test(page) || page === 'ai_tutor') &&fs.existsSync(path.join(root, 'quarto', `${page}.qmd`))) return `${web}quarto/${page}.html${fragment ? '#' + fragment : ''}`;
  if (/\.xlsx$/i.test(part) && /(?:^|\/)data\//.test(part)) return `${web}data/${path.basename(part)}`;
  // Chapter 11 data (JASP, SPSS, CSV) and JASP solution files are published on the web under data/kapitola_11/ (R90, R91).
  if (/\.(jasp|sav|csv)$/i.test(part) && /(?:^|\/)data\/kapitola_11\//.test(part)) return `${web}${part.slice(part.indexOf('data/kapitola_11/'))}`;
  if (/\.md$/.test(part)) return target; // Already rewritten cross-reference.
  throw new Error(`${d.source || d.id}: unhandled relative link ${target}`);
}

const assetFiles = new Map();
function finish(value, d) {
  if (Array.isArray(value)) return value.map(x => finish(x, d));
  if (!value || typeof value !== 'object') return value;
  if (value.t === 'Cite') {
    return {t: 'Span', c: [['', ['citation'], [['data-cites', value.c[0].map(x => x.citationId).join(' ')]]], finish(value.c[1], d)]};
  }
  const copy = Object.fromEntries(Object.entries(value).map(([k, v]) => [k, finish(v, d)]));
  if (copy.t === 'Link') copy.c[2][0] = rewriteTarget(copy.c[2][0], d);
  if (copy.t === 'Image') {
    const sourceFile = path.resolve(root, path.dirname(d.source), copy.c[2][0]);
    const relative = posix(path.relative(path.join(root, 'assets'), sourceFile));
    assert(relative && !relative.startsWith('../') && !path.isAbsolute(relative), `Image outside assets/: ${sourceFile}`);
    assert(/\.svg$/i.test(relative), `Chapter figures are SVG sources: ${sourceFile}`);
    const output = `assets/${relative}`;
    assetFiles.set(output, sourceFile);
    copy.c[2][0] = posix(path.relative(path.dirname(d.output), output));
  }
  if (copy.t === 'Figure') {
    for (const image of nodes(copy.c[2], 'Image')) {
      const alt = image.c[0][2].find(([key]) => key === 'fig-alt')?.[1];
      assert(alt, `${d.source}: figure without a text description`);
      copy.c[2].push(para(`Textový popis obrázku: ${alt}`));
    }
    const record = idMap.get(copy.c[0][0])?.find(r => r.doc.id === d.id);
    const label = record?.number ? `${record.label} ${record.number}: ` : '';
    const captions = copy.c[1][1].map(block => ({t: 'Para', c: [str(label), ...block.c]}));
    // A multi-block Figure would be emitted as raw HTML, hiding math and anchors
    // from Markdown readers. A fenced Div keeps the original figure identifier.
    return {t: 'Div', c: [copy.c[0], [...copy.c[2], ...captions]]};
  }
  if (copy.t === 'Table') {
    const record = idMap.get(copy.c[0][0])?.find(r => r.doc.id === d.id);
    if (record?.number && copy.c[1][1][0]) {
      copy.c[1][1][0].c.unshift(str(`${record.label} ${record.number}: `));
    }
  }
  return copy;
}

const writer = ['--from=json', '--to=markdown-smart+pipe_tables-simple_tables-multiline_tables-grid_tables+tex_math_dollars+fenced_divs+bracketed_spans',
  '--wrap=none', '--columns=120'];
const exported = [];
for (const d of docs) {
  const wrapper = cited.blocks.find(b => b.t === 'Div' && b.c[0][0] === `tutor-document-${d.id}`);
  assert(wrapper, `Document lost during citation processing: ${d.id}`);
  const out = {...d.ast, meta: {}, blocks: finish(wrapper.c[1], d)};
  const markdown = pandoc(q, writer, JSON.stringify(out));
  write(d.output, markdown);
  exported.push({...d, markdown, out});
}
write(literature.output, pandoc(q, writer, JSON.stringify({
  'pandoc-api-version': cited['pandoc-api-version'], meta: {},
  blocks: [{t: 'Header', c: [1, ['literatura-tutora', [], []], [str(literature.title)]]}, finish(bibliography, literature)]
})));
// The plugin (ChatGPT) ships the SVG sources of the book; the Claude variant gets PNG renderings below.
for (const [output, input] of assetFiles) {
  fs.mkdirSync(path.dirname(path.join(refs, output)), {recursive: true});
  fs.copyFileSync(input, path.join(refs, output));
}
fs.copyFileSync(path.join(root, 'LICENSE-TEXT.md'), path.join(refs, 'LICENCE.md'));
fs.copyFileSync(path.join(root, 'LICENSE'), path.join(refs, 'LICENSE'));
fs.writeFileSync(path.join(stage, 'README.md'), `# Statistika pro psychology – AI tutor\n\n` +
  `Verze ${version}; autor Karel Rečka.\n\n` +
  'Vyber plugin v ChatGPT a uveď téma a režim: vysvětlení, sokratovské vedení, procvičování nebo zkoušení.\n\n' +
  `Kapitoly ${bundledRange} a tři celé aktuální přehledy jsou přibalené; nemusíš je nahrávat.` +
  (webOnly.length ? ` Úplné kapitoly ${webOnlyRange} nejsou přibalené; najdeš je ve webové učebnici.` : '') + '\n\n' +
  '[Obsah podkladů](skills/statistika-tutor/references/INDEX.md) · ' +
  '[Původ a licence](skills/statistika-tutor/references/LICENCE.md)\n\n' +
  'Instrukce usměrňují jazykový model, nezaručují bezchybnost odpovědí. Zkoušení je formativní nácvik.\n', 'utf8');

const entry = d => ({id: d.id, title: d.title, path: d.output, source: d.source,
  sha256: hash(path.join(refs, d.output)), bytes: Buffer.byteLength(d.markdown),
  headings: nodes(d.out.blocks, 'Header').map(h => ({id: h.c[1][0], title: text(h.c[2]), level: h.c[0]}))});
// One figure register per chapter, shipped in all variants.
const exportedChapters = exported.filter(d => d.kind === 'chapter');
const figures = [];
for (const d of exportedChapters) {
  const blocks = nodes(d.out.blocks, 'Div').filter(div => div.c[0][0].startsWith('fig-') && nodes(div.c[1], 'Image').length);
  for (const div of blocks) {
    const images = nodes(div.c[1], 'Image');
    assert.equal(images.length, 1, `${d.id}/${div.c[0][0]}: one image per figure`);
    const record = idMap.get(div.c[0][0]).find(r => r.doc.id === d.id);
    const alt = images[0].c[0][2].find(([key]) => key === 'fig-alt')?.[1];
    assert(record?.number && alt, `${d.id}/${div.c[0][0]}: number and text description`);
    const file = posix(path.join(path.dirname(d.output), images[0].c[2][0]));
    const sourceSvg = posix(path.relative(root, assetFiles.get(file)));
    // Data for redrawing come from the chapter's R script (scripts/tutor/figure-data.R).
    const dataFile = path.join(root, 'tmp/tutor-figures', d.id, `${path.basename(sourceSvg, '.svg')}.json`);
    const data = figureDataChapters.includes(d.id) ? JSON.parse(read(dataFile)) : null;
    assert(figureDataChapters.includes(d.id) || !fs.existsSync(dataFile), `Unexpected figure data: ${dataFile}`);
    figures.push({chapter: d.id, id: div.c[0][0], number: record.number,
      caption: inlineMd(images[0].c[1]), alt, file, data,
      web: `${web}quarto/${d.id}.html#${div.c[0][0]}`, image: `${web}${sourceSvg}`});
  }
}
assert.equal(figures.length, nodes(exportedChapters.map(d => d.out.blocks), 'Image').length,
  'Every chapter image has a register entry');
for (const d of exportedChapters) {
  const own = figures.filter(f => f.chapter === d.id);
  assert.equal(new Set(own.map(f => f.id)).size, own.length, `${d.id}: unique figure identifiers`);
  const registerText = figureRegister(d, own, true);
  write(registerPath(d.id), registerText);
  // The text-only variant keeps the same lines, so the ranges hold in every package.
  const ranges = registerRanges(registerText);
  const dataStarts = registerDataStarts(registerText);
  for (const f of own) {
    f.register = registerPath(d.id); f.range = ranges.get(f.id); f.dataStart = dataStarts.get(f.id);
    assert(f.range && Boolean(f.dataStart) === hasData(f), `${d.id}/${f.id}: register range and data block`);
  }
}

const plans = [];
for (const d of exportedChapters) {
  const plan = createPlan({d, exported, pages, q, writer, version, stamp, sourceRevision,
    figures: figures.filter(f => f.chapter === d.id)});
  const output = `plany/${d.id}.md`;
  write(output, plan.markdown);
  plans.push({chapter: d.id, path: output, card: plan.card, sha256: hash(path.join(refs, output)),
    concepts: plan.concepts,
    optional_blocks: plan.scope.optionalBlocks.map(x => x.id),
    headings: plan.scope.headings, ranges: plan.ranges});
}
const chapterEntries = book.map(b => {
  const d = exported.find(d => d.id === b.id);
  const page = pages.get(b.id);
  return {...(d ? entry(d) : {id: b.id, title: page.title, source: b.source, path: null}),
    number: b.number, availability: d ? 'bundled' : 'web_only',
    web_url: `${web}quarto/${b.id}.html`, plan: plans.find(p => p.chapter === b.id)?.path || null};
});
const chapterMenu = chapterEntries.filter(d => d.availability === 'bundled')
  .map(d => `${d.number}. **${d.title}** — [výukový plán](references/${d.plan})`).join('\n');
const skillPath = path.join(stage, 'skills/statistika-tutor/SKILL.md');
const template = read(skillPath);
assert.equal(template.split('<!-- tutor:chapter-menu -->').length, 2, 'One generated chapter-menu slot required');
fs.writeFileSync(skillPath, template.replace('<!-- tutor:chapter-menu -->', chapterMenu), 'utf8');
// The packaged registry is a small catalog with the release version and revision;
// the tutor chooses chapters from INDEX.md. Headings, concept inventories, line
// ranges and checksums are verification data and stay outside the package.
const slim = ({id, title, path: file, source}) => ({id, title, path: file, source});
const catalog = {
  schema_version: 3, package_version: version, updated: stamp, status: 'chapters_available',
  source_revision: sourceRevision, source_dirty: sourceDirty, reference_package: 'REFERENCE.md', index: 'INDEX.md',
  notice: `Úplný výklad kapitol ${bundledRange} a celé aktuální přehledy.` +
    (webOnly.length ? ` Úplné kapitoly ${webOnlyRange} nejsou přibalené; přehledy obsahují i jejich hesla.` : '') +
    ' Kapitolu a oddíl vybírej podle INDEX.md a výukových plánů; tento registr uvádí verzi a revizi vydání.',
  chapters: chapterEntries.map(d => ({id: d.id, number: d.number, title: d.title, path: d.path, plan: d.plan,
    source: d.source, availability: d.availability, web_url: d.web_url})),
  overviews: exported.filter(d => d.kind === 'overview').map(slim),
  introduction: slim(exported.find(d => d.kind === 'introduction')),
  bibliography: {path: literature.output},
  figures: {count: figures.length, registers: exportedChapters.map(d => registerPath(d.id)),
    with_data: figures.filter(hasData).length}
};
write('KAPITOLY.json', JSON.stringify(catalog, null, 2) + '\n');
const checkData = {
  package_version: version, source_revision: sourceRevision,
  chapters: chapterEntries, plans,
  overviews: exported.filter(d => d.kind === 'overview').map(entry),
  introduction: entry(exported.find(d => d.kind === 'introduction')),
  bibliography: {path: literature.output, citation_keys: citedKeys, sha256: hash(path.join(refs, literature.output))},
  figures: {count: figures.length,
    registers: exportedChapters.map(d => ({chapter: d.id, path: registerPath(d.id), sha256: hash(path.join(refs, registerPath(d.id)))})),
    entries: figures.map(({chapter, id, number, file, range, dataStart, image, data}) => ({chapter, id, number, file, range, dataStart, image,
      sha256: hash(path.join(refs, file)), data}))},
  source_hashes: inputs
};
const index = [`# Obsah podkladů AI tutora`, '', `Verze ${version}; snímek učebnice z ${stamp}.`, '',
  `Student nemusí nahrávat kapitoly ${bundledRange} ani tři přehledy. Načítej potřebný oddíl, nikoli všechny soubory najednou; rozsahy řádků oddílů, zadání a řešení uvádí výukový plán kapitoly.`, '',
  ...(webOnly.length ? [`Úplné kapitoly ${webOnlyRange} nejsou přibalené. Hesla, která tyto kapitoly zavádějí, jsou ve třech přehledech; jejich odkazy na výklad vedou na web. Na dotaz k těmto kapitolám uveď adresu z katalogu; tvrzení o jejich obsahu nevydávej za přečtený text učebnice.`, ''] : []),
  '[O učebnici a původu dat](uvod.md) · [Krátká reference](REFERENCE.md) · [Literatura](literatura.md) · [Licence](LICENCE.md)', '',
  '## Výkladové kapitoly', ''];
index.push('### Katalog celé učebnice', '', '| Kapitola | Dostupnost |', '|---|---|');
for (const d of chapterEntries) index.push(`| ${d.number}. ${d.title} | ${d.availability === 'bundled' ? `[Úplný text](${d.path}) · [výukový plán](${d.plan})` : `[Kapitola na webu](${d.web_url}); úplný text v balíčku není`} |`);
index.push('', '### Oddíly přibalených kapitol', '');
for (const d of exported.filter(d => d.kind === 'chapter')) {
  index.push(`### ${d.number}. ${d.title}`, '', `[Celá kapitola](${d.output}) · [Výukový plán](plany/${d.id}.md)`, '');
  for (const h of nodes(d.out.blocks, 'Header').filter(h => h.c[0] === 2)) {
    index.push(`- [${text(h.c[2])}](${d.output}#${h.c[1][0]})`);
  }
  index.push('');
}
index.push('## Celé aktuální přehledy', '');
for (const d of exported.filter(d => d.kind === 'overview')) {
  const count = nodes(d.out.blocks, 'Header').filter(h => h.c[0] === 2).length;
  index.push(`- [${d.title}](${d.output}) — ${count} hesel; vyhledej název, značku nebo funkci a načti konkrétní heslo.`);
}
index.push('', '## Obrázky', '', figuresLine(true), '');
for (const d of exportedChapters) {
  const own = figures.filter(f => f.chapter === d.id);
  index.push(`- [Obrázky kapitoly ${d.number}](${registerPath(d.id)}) — ${own.length} obrázků${own.some(hasData) ? `, ${own.filter(hasData).length} s daty pro překreslení` : ''}`);
}
index.push('',
  'Katalogem pro nabídku kapitol je tento index. Registr KAPITOLY.json slouží ke zjištění verze a zdrojové revize vydání.', '');
write('INDEX.md', index.join('\n'));

// Claude skill upload: one folder named after the skill, the same references,
// YAML frontmatter and no plugin manifests or logo.
const claudeStage = path.join(work, 'claude');
const claudeDir = path.join(claudeStage, skillName);
fs.cpSync(path.join(stage, 'skills', skillName), claudeDir, {recursive: true});
fs.writeFileSync(path.join(claudeDir, 'SKILL.md'), claudeSkill(read(path.join(claudeDir, 'SKILL.md'))), 'utf8');
// Claude shows a PNG as a file card but not an SVG, so its variant swaps every figure
// for a PNG rendering; chapters and registers follow the new file names line by line.
const claudeRefs = path.join(claudeDir, 'references');
const pngJobs = path.join(work, 'png-jobs.json');
fs.writeFileSync(pngJobs, JSON.stringify([...assetFiles].map(([output, input]) => ({input, output: path.join(claudeRefs, pngName(output))}))), 'utf8');
const pngSizes = new Map(JSON.parse(run(process.execPath, ['scripts/tutor/svg-to-png.cjs', pngJobs]))
  .map(r => [posix(path.relative(claudeRefs, r.output)), {width: r.width, height: r.height}]));
fs.rmSync(pngJobs);
for (const output of assetFiles.keys()) {
  assert(pngSizes.has(pngName(output)) && fs.statSync(path.join(claudeRefs, pngName(output))).size > 1000, `PNG not rendered: ${output}`);
  fs.rmSync(path.join(claudeRefs, output));
}
for (const d of exportedChapters) {
  const file = path.join(claudeRefs, d.output);
  fs.writeFileSync(file, read(file).split('\n').map(line => imageLine.test(line) ? pngName(line) : line).join('\n'), 'utf8');
  fs.writeFileSync(path.join(claudeRefs, registerPath(d.id)),
    figureRegister(d, figures.filter(f => f.chapter === d.id).map(f => ({...f, file: pngName(f.file)})), true), 'utf8');
}
checkData.claude = {
  figures: Object.fromEntries(figures.map(f => [`${f.chapter}/${f.id}`, {file: pngName(f.file), ...pngSizes.get(pngName(f.file)),
    sha256: hash(path.join(claudeRefs, pngName(f.file)))}])),
  chapters: Object.fromEntries(exportedChapters.map(d => [d.id, hash(path.join(claudeRefs, d.output))])),
  registers: Object.fromEntries(exportedChapters.map(d => [d.id, hash(path.join(claudeRefs, registerPath(d.id)))]))
};

// Gemini skill upload: the Claude folder without image files (only CSV, PY, TXT and MD
// are accepted), web links instead of images and registers without file links.
const geminiStage = path.join(work, 'gemini');
const geminiDir = path.join(geminiStage, skillName);
const geminiRefs = path.join(geminiDir, 'references');
fs.cpSync(claudeDir, geminiDir, {recursive: true});
fs.rmSync(path.join(geminiRefs, 'assets'), {recursive: true});
fs.writeFileSync(path.join(geminiDir, 'SKILL.md'), geminiSkill(read(path.join(geminiDir, 'SKILL.md'))), 'utf8');
for (const d of exportedChapters) {
  const file = path.join(geminiRefs, d.output);
  const {markdown, ids} = withoutImages(read(file));
  fs.writeFileSync(file, markdown, 'utf8');
  assert.deepEqual(ids, figures.filter(f => f.chapter === d.id).map(f => f.id), `${d.id}: figure blocks and replaced images`);
}
for (const d of exportedChapters) {
  fs.writeFileSync(path.join(geminiRefs, registerPath(d.id)), figureRegister(d, figures.filter(f => f.chapter === d.id), false), 'utf8');
}
const geminiIndex = read(path.join(geminiRefs, 'INDEX.md'));
assert.equal(geminiIndex.split(figuresLine(true)).length, 2, 'One figure-register line in INDEX.md');
fs.writeFileSync(path.join(geminiRefs, 'INDEX.md'), geminiNames(geminiIndex.replace(figuresLine(true), figuresLine(false))), 'utf8');
const geminiCatalog = JSON.parse(read(path.join(geminiRefs, 'KAPITOLY.json')));
geminiCatalog.images = 'web_only';
fs.writeFileSync(path.join(geminiRefs, 'KAPITOLY.json'), JSON.stringify(geminiCatalog, null, 2) + '\n', 'utf8');
// ChatGPT plugin: the staged plugin without figure files, with the same text-only chapters,
// registers and figure instructions as Gemini (ChatGPT cannot show a bundled SVG or PNG in a reply).
const chatgptDir = path.join(work, 'chatgpt', name);
const chatgptSkill = path.join(chatgptDir, 'skills', skillName);
const chatgptRefs = path.join(chatgptSkill, 'references');
fs.cpSync(stage, chatgptDir, {recursive: true});
fs.rmSync(path.join(chatgptRefs, 'assets'), {recursive: true});
fs.writeFileSync(path.join(chatgptSkill, 'SKILL.md'), textSkill(read(skillPath)), 'utf8');
for (const d of exportedChapters) for (const f of [d.output, registerPath(d.id)]) fs.copyFileSync(path.join(geminiRefs, f), path.join(chatgptRefs, f));
fs.writeFileSync(path.join(chatgptRefs, 'INDEX.md'), read(path.join(refs, 'INDEX.md')).replace(figuresLine(true), figuresLine(false)), 'utf8');
fs.copyFileSync(path.join(geminiRefs, 'KAPITOLY.json'), path.join(chatgptRefs, 'KAPITOLY.json'));
// Only CSV, PY, TXT and MD files are accepted: rename the rest and follow the links.
for (const [from, to] of Object.entries(geminiRenames)) fs.renameSync(path.join(geminiRefs, from), path.join(geminiRefs, to));
fs.writeFileSync(path.join(geminiRefs, 'LICENCE.md'), geminiNames(read(path.join(geminiRefs, 'LICENCE.md'))), 'utf8');
checkData.gemini = {
  chapters: Object.fromEntries(exportedChapters.map(d => [d.id, hash(path.join(geminiRefs, d.output))])),
  registers: Object.fromEntries(exportedChapters.map(d => [d.id, hash(path.join(geminiRefs, registerPath(d.id)))]))
};
const checkDataPath = path.join(work, 'kontrola.json');
fs.writeFileSync(checkDataPath, JSON.stringify(checkData, null, 2) + '\n', 'utf8');

// Validate the complete staged packages before replacing a previous release artifact.
const validation = JSON.parse(run(process.execPath, ['scripts/check-tutor.cjs', '--package', stage, '--claude', claudeDir, '--gemini', geminiDir, '--chatgpt', chatgptDir, '--data', checkDataPath, '--quarto', q]));
console.log(JSON.stringify(validation));
for (const [file, digest] of Object.entries(inputs)) assert.equal(hash(path.join(root, file)), digest, `Input changed during export: ${file}`);

const psQuote = s => `'${s.replace(/'/g, "''")}'`;
const inventoryOf = base => files(base).map(f => ({path: posix(path.relative(base, f)), bytes: fs.statSync(f).size, sha256: hash(f)}));
function zipDirectory(base, zipPath) {
  const inventory = inventoryOf(base);
  // Windows PowerShell's older .NET writes backslashes with CreateFromDirectory.
  // Explicit POSIX entry names make the same archive portable to cloud clients.
  const createZip = `$ErrorActionPreference='Stop'; Add-Type -AssemblyName System.IO.Compression; Add-Type -AssemblyName System.IO.Compression.FileSystem; $base=${psQuote(base)}; $zip=[IO.Compression.ZipFile]::Open(${psQuote(zipPath)}, [IO.Compression.ZipArchiveMode]::Create); try { foreach($file in Get-ChildItem -LiteralPath $base -File -Recurse -Force) { $relative=$file.FullName.Substring($base.Length+1).Replace([char]92,[char]47); [IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, $file.FullName, $relative, [IO.Compression.CompressionLevel]::Optimal) | Out-Null } } finally { $zip.Dispose() }`;
  run('powershell.exe', ['-NoProfile', '-Command', createZip]);
  // Read every archive member independently with .NET, including hidden compatibility files.
  const checkZip = `$ErrorActionPreference='Stop'; Add-Type -AssemblyName System.IO.Compression.FileSystem; $zip=[IO.Compression.ZipFile]::OpenRead(${psQuote(zipPath)}); try { $rows=@(foreach($entry in $zip.Entries) { $stream=$entry.Open(); try { $sha=[Security.Cryptography.SHA256]::Create(); $digest=([BitConverter]::ToString($sha.ComputeHash($stream))).Replace('-','').ToLowerInvariant(); [pscustomobject]@{path=$entry.FullName; bytes=$entry.Length; sha256=$digest} } finally { $stream.Dispose() } }); ConvertTo-Json -InputObject $rows -Compress } finally { $zip.Dispose() }`;
  const archiveMembers = JSON.parse(run('powershell.exe', ['-NoProfile', '-Command', checkZip]));
  archiveMembers.sort((a, b) => a.path.localeCompare(b.path));
  inventory.sort((a, b) => a.path.localeCompare(b.path));
  assert.equal(archiveMembers.length, inventory.length, `Archive member count: ${zipPath}`);
  for (let i = 0; i < inventory.length; i++) assert.deepEqual(archiveMembers[i], inventory[i], `Archive member ${inventory[i].path}`);
  return inventory;
}
// Student-facing names follow the pattern statistika-tutor-<platform>-<version>.zip;
// the plugin name inside the manifests stays unchanged.
const chatgptArchiveName = `${skillName}-chatGPT-${version}.zip`;
const stageArchive = path.join(work, chatgptArchiveName);
const inventory = zipDirectory(chatgptDir, stageArchive);
assert(!inventory.some(f => /\.svg$/i.test(f.path)), 'ChatGPT archive ships no figure files');
const claudeArchiveName = `${skillName}-claude-${version}.zip`;
const claudeStageArchive = path.join(work, claudeArchiveName);
const claudeInventory = zipDirectory(claudeStage, claudeStageArchive);
assert(claudeInventory.every(f => f.path.startsWith(`${skillName}/`)), 'Claude archive must have one skill folder at its root');
const geminiArchiveName = `${skillName}-gemini-${version}.zip`;
const geminiStageArchive = path.join(work, geminiArchiveName);
// Gemini expects SKILL.md at the first level of the archive, without a wrapping folder.
const geminiInventory = zipDirectory(geminiDir, geminiStageArchive);
assert(geminiInventory.some(f => f.path === 'SKILL.md') && geminiInventory.every(f => f.path === 'SKILL.md' || f.path.startsWith('references/')),
  'Gemini archive must have SKILL.md and references/ at its root');
const report = {version, source_revision: sourceRevision, source_dirty: sourceDirty, date: stamp, package_directory: stage,
  files: inventory, chapters: bundled.length, catalog_chapters: catalog.chapters.length, plans: plans.length, overviews: catalog.overviews.length,
  check_data: checkDataPath,
  overview_entries: checkData.overviews.map(d => ({id: d.id, entries: d.headings.filter(h => h.level === 2).length})),
  images: assetFiles.size, citations: citedKeys.length, validation, archive_sha256: hash(stageArchive), chatgpt_directory: chatgptDir,
  claude: {skill_directory: claudeDir, files: claudeInventory, archive_sha256: hash(claudeStageArchive)},
  gemini: {skill_directory: geminiDir, files: geminiInventory, figures: figures.length, archive_sha256: hash(geminiStageArchive)}};
fs.writeFileSync(path.join(work, 'inventory.json'), JSON.stringify(report, null, 2) + '\n');
// Finished packages live in ai-tutor/<platform>/; the shared report sits in ai-tutor/.
const output = path.join(root, 'ai-tutor');
const target = platform => {
  const dir = path.join(output, platform);
  fs.mkdirSync(dir, {recursive: true});
  return dir;
};
const archive = path.join(target('chatgpt'), chatgptArchiveName);
const claudeArchive = path.join(target('claude'), claudeArchiveName);
const geminiArchive = path.join(target('gemini'), geminiArchiveName);
fs.copyFileSync(stageArchive, archive);
fs.copyFileSync(claudeStageArchive, claudeArchive);
fs.copyFileSync(geminiStageArchive, geminiArchive);
report.claude.archive = claudeArchive;
report.gemini.archive = geminiArchive;
fs.writeFileSync(path.join(output, 'overeni.json'), JSON.stringify({...report, archive}, null, 2) + '\n');
// Only after success: earlier work folders are superseded; overeni.json points to this one.
for (const entry of fs.readdirSync(workRoot, {withFileTypes: true})) {
  if (entry.isDirectory() && entry.name.startsWith('tutor-export-') && entry.name !== path.basename(work)) {
    fs.rmSync(path.join(workRoot, entry.name), {recursive: true, force: true});
  }
}
console.log(JSON.stringify({archive, claudeArchive, geminiArchive, geminiFiles: geminiInventory.length, figures: figures.length,
  package: stage, version, chapters: report.chapters,
  overviews: report.overview_entries, images: report.images, citations: report.citations}, null, 2));
