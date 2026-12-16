#!/usr/bin/env node
/* Generátor stránky „Prezentace s výkladem“ pro jednu kapitolu (R96, docs/PREZENTACE_S_VYKLADEM.md).

   Použití:  node scripts/prezentace-prehravac.cjs --kapitola 10 [--kontrola]

   Vstupy (všechny ze složky presentations/kapitola_NN, pokud není uvedeno jinak):
   - snímky a jejich text z assets/prezentace/kapitola_NN/snimky.json (scripts/prezentace-snimky.ps1),
   - podrobné poznámky kapitola_NN_poznamky.docx (nadpisy „Slide N: titulek“, převod přes pandoc),
   - časy začátků snímků v nahrávce a webová verze MP3 z manifestu *_scenar_manifest.json
     (audio.chapter_starts, web_audio),
   - doprovodný sešit *_cviceni.xlsx (nepovinný; odkaz ke stažení),
   - název kapitoly z quarto/kapitola_NN.qmd.
   Webovou verzi MP3 (datový tok vybírá autor, originál zůstává) zapíše do manifestu volba
     --web-audio presentations/kapitola_NN/<soubor>.mp3
   (adresa ve vydání prezentace-audio, velikost, SHA-256, datový tok a délka podle ffprobe;
   cestu k ffprobe lze zadat proměnnou FFPROBE). Soubor se do vydání nahrává zvlášť (docs/PROVOZ.md).
   Výstup: quarto/prezentace_NN.qmd. Stránku negeneruje CI (PowerPoint ani DOCX tam nejsou);
   výsledek se commituje. S --kontrola jen porovná vygenerovaný obsah s uloženým souborem
   a skončí chybou, pokud se liší (zdroje se změnily bez nového vygenerování). */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { execFileSync } = require('node:child_process');

const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const arg = name => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : undefined; };
const kapitola = Number(arg('--kapitola'));
const jenKontrola = args.includes('--kontrola');
if (!Number.isInteger(kapitola) || kapitola < 1) {
  console.error('Použití: node scripts/prezentace-prehravac.cjs --kapitola NN [--kontrola]');
  process.exit(2);
}
const nn = String(kapitola).padStart(2, '0');
const rel = p => path.relative(ROOT, p).split(path.sep).join('/');
const fail = msg => { console.error(`Chyba: ${msg}`); process.exit(1); };
const RELEASE = 'https://github.com/reckak/statistics-for-psychology/releases/download/prezentace-audio/';
// Textové soubory hashujeme s konci řádků LF, aby hash nezávisel na core.autocrlf.
const sha = file => {
  let data = fs.readFileSync(file);
  if (/\.(json|md|txt|qmd)$/.test(file)) data = Buffer.from(data.toString('utf8').replace(/\r\n/g, '\n'));
  return crypto.createHash('sha256').update(data).digest('hex');
};
const one = (dir, test, what) => {
  const found = fs.readdirSync(dir).filter(test);
  if (found.length !== 1) fail(`ve složce ${rel(dir)} čekám právě jeden soubor ${what}, nalezeno ${found.length}`);
  return path.join(dir, found[0]);
};
const norm = s => s.replace(/\s+/g, ' ').trim();
// Markdown z pandocu na prostý text (kurziva, dolní a horní index, escapované znaky).
const plain = s => norm(s.replace(/\\(.)/g, '$1').replace(/[*~^]/g, ''));
const escAttr = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const cas = s => { s = Math.round(s); const m = Math.floor(s / 60); return `${m}:${String(s % 60).padStart(2, '0')}`; };

// --- Vstupy -------------------------------------------------------------------
const presDir = path.join(ROOT, `presentations/kapitola_${nn}`);
const assetsDir = path.join(ROOT, `assets/prezentace/kapitola_${nn}`);
const docx = path.join(presDir, `kapitola_${nn}_poznamky.docx`);
if (!fs.existsSync(docx)) fail(`chybí ${rel(docx)}`);
const manifestPath = one(presDir, f => f.endsWith('_scenar_manifest.json'), '*_scenar_manifest.json');
const pptx = one(presDir, f => f.endsWith('.pptx') && !f.startsWith('~$'), '*.pptx');
const snimkyPath = path.join(assetsDir, 'snimky.json');
if (!fs.existsSync(snimkyPath)) fail(`chybí ${rel(snimkyPath)}; spusťte scripts/prezentace-snimky.ps1 -Kapitola ${kapitola}`);
const sesity = fs.readdirSync(presDir).filter(f => f.endsWith('_cviceni.xlsx'));
const sesit = sesity.length === 1 ? path.join(presDir, sesity[0]) : null;
const kapQmd = path.join(ROOT, `quarto/kapitola_${nn}.qmd`);

const snimky = JSON.parse(fs.readFileSync(snimkyPath, 'utf8').replace(/^﻿/, ''));
if (snimky.sha256 !== sha(pptx)) fail(`obrázky snímků neodpovídají aktuálnímu ${rel(pptx)}; spusťte znovu scripts/prezentace-snimky.ps1 -Kapitola ${kapitola}`);
const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
const webAudio = arg('--web-audio');
if (webAudio) {
  const mp3 = path.resolve(ROOT, webAudio);
  if (!fs.existsSync(mp3) || path.dirname(mp3) !== presDir) fail(`--web-audio: čekám MP3 ve složce ${rel(presDir)}`);
  const ffprobe = process.env.FFPROBE || 'ffprobe';
  const probe = JSON.parse(execFileSync(ffprobe, ['-v', 'error', '-show_entries', 'format=duration,bit_rate:stream=channels,sample_rate', '-show_chapters', '-of', 'json', mp3], { encoding: 'utf8' }));
  const duration = Number(probe.format.duration);
  const original = manifest.audio && manifest.audio.duration_seconds;
  if (original && Math.abs(duration - original) > 0.5) fail(`délka ${duration} s se liší od původní nahrávky (${original} s)`);
  manifest.web_audio = {
    url: RELEASE + path.basename(mp3),
    path: rel(mp3),
    source: manifest.audio && manifest.audio.path,
    sha256: sha(mp3),
    bytes: fs.statSync(mp3).size,
    bitrate: Number(probe.format.bit_rate),
    channels: probe.streams[0].channels,
    sample_rate: Number(probe.streams[0].sample_rate),
    duration_seconds: duration,
    embedded_chapters: probe.chapters.length,
    date: new Date().toISOString().slice(0, 10),
  };
  fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 2) + '\n');
  console.log(`${rel(manifestPath)}: web_audio = ${path.basename(mp3)} (${manifest.web_audio.bitrate / 1000} kb/s, ${manifest.web_audio.bytes} B)`);
}
const starts = manifest.audio && manifest.audio.chapter_starts;
if (!Array.isArray(starts) || !starts.length) fail(`manifest ${rel(manifestPath)} nemá audio.chapter_starts`);
const web = manifest.web_audio;
if (!web || !web.url || !web.bytes || !web.duration_seconds) fail(`manifest ${rel(manifestPath)} nemá web_audio (url, bytes, duration_seconds)`);
const nazevKapitoly = (fs.readFileSync(kapQmd, 'utf8').match(/^# (.+?)\s*\{#sec-kapitola-\d+\}/m) || [])[1];
if (!nazevKapitoly) fail(`v ${rel(kapQmd)} nenalezen nadpis kapitoly`);

// --- Poznámky z DOCX ------------------------------------------------------------
const pandoc = process.env.PANDOC || 'pandoc';
const tmpDir = path.join(ROOT, 'tmp/prezentace-prehravac');
fs.mkdirSync(tmpDir, { recursive: true });
const mdPath = path.join(tmpDir, `kapitola_${nn}_poznamky.md`);
// Výstup jde přes soubor: při čtení z roury pandoc z Quarta ztrácí bloky (viz scripts/tutor/common.cjs).
execFileSync(pandoc, [docx, '-f', 'docx', '-t', 'markdown-smart', '--wrap=none', '-o', mdPath]);
const md = fs.readFileSync(mdPath, 'utf8').replace(/\r\n/g, '\n');
const poznamky = new Map();
const parts = md.split(/^# Slide (\d+):[  ]*(.*)$/m);
for (let i = 1; i < parts.length; i += 3) {
  const cislo = Number(parts[i]);
  if (poznamky.has(cislo)) fail(`DOCX obsahuje dvakrát nadpis Slide ${cislo}`);
  const titulekMd = parts[i + 1].replace(/\s*\{#[^}]*\}\s*$/, '').trim();
  poznamky.set(cislo, { titulekMd, titulek: plain(titulekMd), telo: parts[i + 2].trim() });
}

// --- Spojení a kontroly -----------------------------------------------------------
const startBySlide = new Map(starts.map(c => [c.slide, c.start_seconds]));
const posledniSeZvukem = Math.max(...startBySlide.keys());
const seznam = snimky.snimky.map(s => {
  const p = poznamky.get(s.cislo);
  if (!p) fail(`DOCX nemá poznámky ke snímku ${s.cislo}`);
  if (p.titulek !== norm(s.titulek)) fail(`titulek snímku ${s.cislo} se liší: PPTX „${norm(s.titulek)}“, DOCX „${p.titulek}“`);
  return { ...s, titulek: p.titulek, titulekMd: p.titulekMd, telo: p.telo, start: startBySlide.get(s.cislo) };
});
if (poznamky.size !== seznam.length) fail(`DOCX má poznámky k ${poznamky.size} snímkům, prezentace ${seznam.length}`);
let predchozi = -1;
for (const s of seznam) {
  if (s.cislo <= posledniSeZvukem) {
    if (s.start === undefined) fail(`snímek ${s.cislo} leží v rozsahu nahrávky, ale nemá čas začátku`);
    if (!(s.start > predchozi) || s.start >= web.duration_seconds) fail(`čas snímku ${s.cislo} (${s.start} s) neroste nebo přesahuje délku nahrávky`);
    predchozi = s.start;
    const m = starts.find(c => c.slide === s.cislo);
    if (m.title && norm(m.title) !== s.titulek) console.warn(`Upozornění: titulek snímku ${s.cislo} se od nahrávky změnil: „${norm(m.title)}“ → „${s.titulek}“`);
  } else if (s.start !== undefined) fail(`snímek ${s.cislo} za koncem rozsahu nahrávky má čas začátku`);
}
const procvicovani = seznam.filter(s => s.cislo > posledniSeZvukem);

// Organizační pokyny pro výuku (odrážky „*Organizace:* …“) na webu pro samostudium vynecháváme.
const telo = s => s.telo.split(/\n{2,}/).filter(b => !/^- \*Organizace:\*/.test(b.trim())).join('\n\n').trim();
// Poznámky k úlohám obsahují řešení: kromě úvodního snímku části „Procvičování“ jsou sbalené.
const jeUvodProcvicovani = s => /^procvičování$/i.test(s.titulek);

// --- Stránka ----------------------------------------------------------------------
const delka = web.duration_seconds;
const mb = Math.round(web.bytes / 1e6);
const prvni = seznam[0].cislo, posledni = seznam[seznam.length - 1].cislo;
const krat = nazevKapitoly.split(':')[0].trim();
const out = [];
out.push('---', 'code-copy: false', 'toc: false', '---', '');
out.push(`<!-- Generováno skriptem scripts/prezentace-prehravac.cjs --kapitola ${kapitola}; neupravujte ručně.`);
out.push(`     Zdroje: ${rel(pptx)} (sha256 ${sha(pptx)}),`);
out.push(`     ${rel(docx)} (sha256 ${sha(docx)}),`);
out.push(`     ${rel(manifestPath)} (sha256 ${sha(manifestPath)}). -->`, '');
out.push(`# Kapitola ${kapitola}: ${krat} {#sec-prezentace-${nn} .unnumbered}`, '');
out.push(`Tato stránka nabízí prezentaci ke [kapitole ${kapitola}](kapitola_${nn}.qmd) se zvukovým výkladem. Vlevo je snímek, vpravo podrobné poznámky k němu a nad nimi ovládání nahrávky. Během poslechu se snímek i poznámky přepínají samy. Když přejdete na jiný snímek tlačítkem nebo v osnově, nahrávka se posune na jeho výklad. Prezentace shrnuje hlavní myšlenky kapitoly; podrobnější výklad, odvození a cvičení s řešením najdete v kapitole samotné.`, '');
out.push(`Zvukový výklad provází snímky ${prvni}–${posledniSeZvukem} a trvá ${Math.round(delka / 60)} minut. Namluvil jej syntetický hlas, výslovnost některých výrazů proto může znít neobvykle.${procvicovani.length ? ` Závěrečné procvičování (snímky ${procvicovani[0].cislo}–${posledni}) je bez zvuku; řešení úloh rozbalíte tlačítkem „Ukázat řešení“ u poznámek.` : ''}`, '');
out.push(`**Ovládání z klávesnice:** mezerník spustí nebo pozastaví nahrávku, šipky vlevo a vpravo přejdou na předchozí nebo další snímek. Prohlížeč si pamatuje, kde jste skončili.`, '');
const ke = [`[nahrávka výkladu (MP3, ${mb} MB)](${web.url})`];
if (sesit) ke.push(`[doprovodný sešit k procvičování (XLSX)](../${rel(sesit)})`);
out.push(`**Ke stažení:** ${ke.join(', ')}.`, '');
out.push(`::: {#prehravac-${nn} .prehravac .viz .column-screen-inset-right data-audio="${escAttr(web.url)}" data-delka="${delka}" data-klic="prezentace-${nn}"}`, '');
for (const s of seznam) {
  const id = `snimek-${String(s.cislo).padStart(2, '0')}`;
  const data = [`#${id}`, '.prez-snimek', `data-snimek="${s.cislo}"`, `data-titulek="${escAttr(s.titulek)}"`];
  if (s.start !== undefined) data.push(`data-start="${s.start}"`);
  else data.push('.prez-bez-zvuku');
  out.push(`:::: {${data.join(' ')}}`, '');
  out.push(`## Snímek ${s.cislo}: ${s.titulekMd} {#nadpis-${id} .unnumbered .prez-nadpis}`, '');
  const alt = norm([`Snímek ${s.cislo}: ${s.titulek}${/[.?!:]$/.test(s.titulek) ? '' : '.'}`, ...s.text.map(t => norm(t))].join(' ')).slice(0, 1200);
  out.push('```{=html}');
  out.push(`<div class="prez-obraz"><img src="../assets/prezentace/kapitola_${nn}/${s.soubor}" width="${snimky.sirka}" height="${snimky.vyska}" loading="lazy" decoding="async" alt="${escAttr(alt)}"></div>`);
  out.push('```', '');
  out.push('::::: prez-poznamky', '');
  if (s.start !== undefined) out.push(`[Výklad od ${cas(s.start)}]{.prez-cas-snimku}`, '');
  else out.push('[Bez zvukového výkladu]{.prez-cas-snimku}', '');
  const t = telo(s);
  if (s.start === undefined && !jeUvodProcvicovani(s) && t) {
    out.push('::: {.callout-note collapse="true" title="Ukázat řešení"}', t, ':::', '');
  } else if (t) out.push(t, '');
  out.push(':::::', '', '::::', '');
}
out.push(':::', '');
out.push('```{=html}', '<script src="../assets/prezentace/prehravac.js" defer></script>', '```', '');
const text = out.join('\n');

const cil = path.join(ROOT, `quarto/prezentace_${nn}.qmd`);
if (jenKontrola) {
  const ulozeno = fs.existsSync(cil) ? fs.readFileSync(cil, 'utf8').replace(/\r\n/g, '\n') : '';
  if (ulozeno !== text) fail(`${rel(cil)} neodpovídá zdrojům; spusťte node scripts/prezentace-prehravac.cjs --kapitola ${kapitola}`);
  console.log(`${rel(cil)} odpovídá zdrojům.`);
} else {
  fs.writeFileSync(cil, text);
  console.log(`${rel(cil)}: ${seznam.length} snímků, se zvukem ${seznam.length - procvicovani.length}, procvičování ${procvicovani.length}.`);
}
