// Build the directory upload from the checked ChatGPT package without changing student downloads.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const {root, name, skillName, web, read, hash} = require('./common.cjs');
const {zipDirectory} = require('./archive.cjs');

const manifests = ['plugin.json', '.codex-plugin/plugin.json'];
const notes = {
  '0.4.3': 'Updated textbook chapters 1–10 and study resources. Chapters 11 and 12 are linked to the online textbook only.'
};

function buildSubmission({chatgpt_directory, version, files, chapters}, work, output) {
  assert.match(version, /^\d+\.\d+\.\d+$/);
  const dir = path.join(work, 'submission');
  fs.cpSync(chatgpt_directory, dir, {recursive: true});
  for (const file of manifests) {
    assert.equal(hash(path.join(dir, file)), files.find(f => f.path === file)?.sha256, file);
  }
  const [portable, codex] = manifests.map(file => JSON.parse(read(path.join(dir, file))));
  for (const m of [portable, codex]) {
    assert.equal(m.name, name);
    assert.equal(m.version, version);
    assert(m.apps == null && m.extensions?.['com.openai']?.apps == null, 'Unexpected app binding');
  }
  const openai = portable.extensions['com.openai'];
  const listing = openai.interface;
  assert.deepEqual(listing, codex.interface);
  const cs = {subtitle: 'Český AI tutor statistiky', description: listing.longDescription};
  assert(cs.description.trim() && cs.description.length <= 4000);
  Object.assign(listing, {
    displayName: 'Statistika pro psychology',
    shortDescription: 'Statistics tutor in Czech',
    longDescription: `Study introductory statistics in Czech with a tutor for psychology students. Ask for an explanation, work through an exercise one question at a time, or take a practice quiz with feedback. Includes chapters 1–${chapters} of Základy statistiky pro psychology, exercises, solutions, a glossary, formulas, and Excel guidance.`,
    websiteURL: web + 'quarto/ai_tutor.html',
    privacyPolicyURL: web + 'tutor/soukromi.html',
    termsOfServiceURL: web + 'tutor/podminky.html',
    supportURL: 'https://github.com/reckak/statistics-for-psychology/issues'
  });
  for (const url of [listing.privacyPolicyURL, listing.termsOfServiceURL]) {
    const page = read(path.join(root, url.slice(web.length)));
    assert(page.includes(listing.displayName) && page.includes(listing.developerName), url);
  }
  assert.equal(listing.developerName, 'Karel Rečka');
  assert.equal(listing.category, 'Education & Research');
  assert(listing.displayName.length <= 30 && listing.shortDescription.length <= 30);
  assert(listing.defaultPrompt.length <= 3 && listing.defaultPrompt.every(p => p.trim() && p.length <= 128 && !/[\r\n]/.test(p)));
  assert.equal(listing.logo, './assets/logo.png');
  assert.equal(listing.composerIcon, listing.logo);
  const icon = fs.readFileSync(path.join(dir, listing.logo));
  assert(icon.length <= 5 * 1024 ** 2 && icon.subarray(0, 8).toString('hex') === '89504e470d0a1a0a');
  assert(icon.readUInt32BE(16) >= 256 && icon.readUInt32BE(16) === icon.readUInt32BE(20));

  openai.review = {commerce: false, prompts: [
    'Vysvětli mi na příkladu rozdíl mezi směrodatnou odchylkou a směrodatnou chybou průměru.',
    'Proveď mě úlohou z kapitoly 6. Pokládej mi vždy jen jednu otázku.',
    'Vyzkoušej mě z interpretace korelace a dej mi zpětnou vazbu.'
  ]};
  // An empty allowlist explicitly selects all available countries.
  openai.publication = {countries: [], translations: {'cs-CZ': cs}, release_notes: notes[version]};
  codex.interface = listing;
  codex.extensions = {'com.openai': {review: openai.review, publication: openai.publication}};
  for (const [i, file] of manifests.entries()) {
    fs.writeFileSync(path.join(dir, file), JSON.stringify([portable, codex][i], null, 2) + '\n');
  }
  const filename = `${skillName}-chatGPT-submission-${version}.zip`;
  const staged = path.join(work, filename);
  const inventory = zipDirectory(dir, staged);
  assert(!inventory.some(f => /(^|\/)(\.app|\.?mcp)\.json$/i.test(f.path)), 'Expected a skills-only package');
  const content = rows => rows.filter(f => !manifests.includes(f.path));
  assert.deepEqual(content(inventory), content(files), 'Non-manifest files differ from the ChatGPT export');
  const archive = path.join(output, 'submission', filename);
  fs.mkdirSync(path.dirname(archive), {recursive: true});
  fs.copyFileSync(staged, archive);
  assert.equal(hash(archive), hash(staged));
  return {archive, archive_sha256: hash(archive), files: inventory};
}

if (require.main === module) {
  const report = JSON.parse(read(path.join(root, 'ai-tutor/overeni.json')));
  assert.equal(hash(report.archive), report.archive_sha256, 'ChatGPT ZIP differs from the checked export');
  const work = fs.mkdtempSync(path.join(root, 'tmp/tutor-submission-'));
  try {
    const {archive, archive_sha256} = buildSubmission(report, work, path.join(root, 'ai-tutor'));
    console.log(JSON.stringify({archive, archive_sha256}, null, 2));
  } finally {
    fs.rmSync(work, {recursive: true, force: true});
  }
}

module.exports = {buildSubmission};
