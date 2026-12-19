#!/usr/bin/env node
/* Generátor stránky „Prezentace s výkladem“ pro jednu kapitolu (R96, docs/PREZENTACE_S_VYKLADEM.md).

   Použití:  node scripts/prezentace-prehravac.cjs --kapitola 10 [--kontrola]

   Vstupy (všechny ze složky presentations/kapitola_NN, pokud není uvedeno jinak):
   - snímky a jejich text z assets/prezentace/kapitola_NN/snimky.json (scripts/prezentace-snimky.ps1),
   - podrobné poznámky kapitola_NN_poznamky.docx (nadpisy „Slide N: titulek“, převod přes pandoc),
   - webová verze nahrávky a časy začátků snímků v ní z manifestu *_scenar_manifest.json
     (web_audio, který vytváří scripts/prezentace-web-audio.cjs; titulky snímků při syntéze
     z audio.chapter_starts),
   - soubory ke stažení, pokud existují: doprovodný sešit *_cviceni.xlsx, grafy k jeho řešení
     *_cviceni_grafy.pdf, sešit výkladu *_vyklad.xlsx a grafy k řešení jednotlivé úlohy
     prezentace *_uloha_N_*_grafy.pdf,
   - název kapitoly a její odkazy na interaktivní vizualizace z quarto/kapitola_NN.qmd.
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
const WEB = 'https://reckak.github.io/statistics-for-psychology/quarto/';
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
// Soubory ke stažení; na web je kopírují vzory v `resources` souboru _quarto.yml.
const keStazeni = [
  ['_cviceni.xlsx', 'doprovodný sešit k procvičování (XLSX)'],
  ['_cviceni_grafy.pdf', 'grafy k řešení úloh ze sešitu (PDF)'],
  ['_vyklad.xlsx', 'sešit s daty a výpočty z výkladu (XLSX)'],
].flatMap(([pripona, popis]) => {
  const nalezeno = fs.readdirSync(presDir).filter(f => f.endsWith(pripona) && !f.startsWith('~$'));
  if (nalezeno.length > 1) fail(`ve složce ${rel(presDir)} je více souborů *${pripona}`);
  return nalezeno.map(f => ({ soubor: rel(path.join(presDir, f)), popis }));
});
const kapQmd = path.join(ROOT, `quarto/kapitola_${nn}.qmd`);

const snimky = JSON.parse(fs.readFileSync(snimkyPath, 'utf8').replace(/^﻿/, ''));
if (snimky.sha256 !== sha(pptx)) fail(`obrázky snímků neodpovídají aktuálnímu ${rel(pptx)}; spusťte znovu scripts/prezentace-snimky.ps1 -Kapitola ${kapitola}`);
const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
const web = manifest.web_audio;
if (!web || !web.url || !web.bytes || !web.duration_seconds) fail(`manifest ${rel(manifestPath)} nemá web_audio (url, bytes, duration_seconds); spusťte scripts/prezentace-web-audio.cjs`);
// Časy snímků ve webové verzi (bez oznámení snímků); titulky při syntéze z původní nahrávky.
const starts = web.chapter_starts;
if (!Array.isArray(starts) || !starts.length) fail(`manifest ${rel(manifestPath)} nemá web_audio.chapter_starts`);
const tituly = new Map(((manifest.audio && manifest.audio.chapter_starts) || []).map(c => [c.slide, c.title]));
const kapText = fs.readFileSync(kapQmd, 'utf8');
const nazevKapitoly = (kapText.match(/^# (.+?)\s*\{#sec-kapitola-\d+\}/m) || [])[1];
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
    const t = tituly.get(s.cislo);
    if (t && norm(t) !== s.titulek) console.warn(`Upozornění: titulek snímku ${s.cislo} se od nahrávky změnil: „${norm(t)}“ → „${s.titulek}“`);
  } else if (s.start !== undefined) fail(`snímek ${s.cislo} za koncem rozsahu nahrávky má čas začátku`);
}
const procvicovani = seznam.filter(s => s.cislo > posledniSeZvukem);
// Grafy k řešení jednotlivé úlohy prezentace; popis uvádí snímek, protože úlohy v sešitu mají vlastní čísla.
for (const f of fs.readdirSync(presDir).sort()) {
  const uloha = (f.match(/_uloha_(\d+)_.*_grafy\.pdf$/) || [])[1];
  if (!uloha) continue;
  const snimek = procvicovani.find(s => s.titulek.startsWith(`Úloha ${uloha}:`));
  if (!snimek) fail(`k souboru ${f} chybí snímek „Úloha ${uloha}: …“`);
  keStazeni.push({ soubor: rel(path.join(presDir, f)), popis: `grafy k řešení úlohy ${uloha} na snímku ${snimek.cislo} (PDF)` });
}

// Organizační pokyny pro výuku (odrážky „Organizace: …“ a „Doporučený postup: …“) na webu pro
// samostudium vynecháváme.
const ORGANIZACE = /^- \*?(Organizace|Doporučený postup):/;
// U otázky k zamyšlení („**Otázka k zamyšlení:** *otázka?* odpověď“) zůstane vidět otázka;
// odpověď se zobrazí až po rozbalení (<details>, funguje i bez JavaScriptu).
const OTAZKA = /^- \*\*Otázka k zamyšlení:\*\*/;
const otazka = b => {
  if (!OTAZKA.test(b)) return b;
  const m = b.match(/^- (\*\*Otázka k zamyšlení:\*\* \*[^*\n]+\*)\s+(\S[\s\S]*)$/);
  if (!m) fail(`otázku k zamyšlení se nepodařilo rozdělit na otázku a odpověď: ${b.slice(0, 120)}`);
  return `- ${m[1]}\n\n  <details class="prez-odpoved"><summary>Zobrazit odpověď</summary>\n\n  ${m[2].replace(/\n/g, '\n  ')}\n\n  </details>`;
};
// Odkazy na interaktivní vizualizace mají v DOCX úplnou adresu webu, na stránce vedou na soubor knihy.
// Každá vizualizace smí být v jedné prezentaci odkázána jen jednou.
const vizualizace = new Map();
const naVizualizace = (b, cislo) => b.replace(/\]\(([^)\s]*\bviz_[^)\s]*)\)/g, (_, adresa) => {
  const viz = (adresa.startsWith(WEB) && adresa.slice(WEB.length).match(/^(viz_[a-z0-9_]+)\.html$/) || [])[1];
  if (!viz || !fs.existsSync(path.join(ROOT, `quarto/${viz}.qmd`))) fail(`snímek ${cislo} odkazuje na neznámou vizualizaci: ${adresa}`);
  if (vizualizace.has(viz)) fail(`na vizualizaci ${viz} odkazují snímky ${vizualizace.get(viz)} a ${cislo}; v prezentaci smí být jen jednou`);
  vizualizace.set(viz, cislo);
  return `](${viz}.qmd)`;
});
let otazek = 0, vynechano = 0;
const telo = s => s.telo.split(/\n{2,}/).filter(b => {
  const pokyn = ORGANIZACE.test(b.trim());
  if (pokyn) vynechano += 1;
  return !pokyn;
}).map(b => {
  if (OTAZKA.test(b.trim())) otazek += 1;
  return naVizualizace(otazka(b.trim()), s.cislo);
}).join('\n\n').trim();
// Poznámky k úlohám a k sešitu obsahují řešení, proto jsou sbalené. Ostatní snímky bez zvuku (úvod
// „Procvičování“, popis cvičné studie) řešení nemají a jejich poznámky zůstávají vidět.
const maReseni = s => /^(Úloha \d|Práce v Excelu)/.test(s.titulek);

// --- Stránka ----------------------------------------------------------------------
const delka = web.duration_seconds;
const mb = Math.round(web.bytes / 1e6);
const prvni = seznam[0].cislo, posledni = seznam[seznam.length - 1].cislo;
const krat = nazevKapitoly.split(':')[0].trim();
const out = [];
out.push('---', 'code-copy: false', 'toc: false', 'format:', '  html:', '    grid:', '      body-width: 1200px', '---', '');
out.push(`<!-- Generováno skriptem scripts/prezentace-prehravac.cjs --kapitola ${kapitola}; neupravujte ručně.`);
out.push(`     Zdroje: ${rel(pptx)} (sha256 ${sha(pptx)}),`);
out.push(`     ${rel(docx)} (sha256 ${sha(docx)}),`);
out.push(`     ${rel(manifestPath)} (sha256 ${sha(manifestPath)}). -->`, '');
out.push(`# Kapitola ${kapitola}: ${krat} {#sec-prezentace-${nn} .unnumbered}`, '');
out.push('::: prez-uvod', '');
out.push(`Tato stránka nabízí prezentaci ke [kapitole ${kapitola}](kapitola_${nn}.qmd) se zvukovým výkladem. Vlevo je snímek, vpravo podrobné poznámky k němu a nad nimi ovládání nahrávky. Během poslechu se snímek i poznámky přepínají samy. Když přejdete na jiný snímek tlačítkem nebo v osnově, nahrávka se posune na jeho výklad. Prezentace shrnuje hlavní myšlenky kapitoly; podrobnější výklad, odvození a cvičení s řešením najdete v kapitole samotné.`, '');
out.push(`Zvukový výklad provází snímky ${prvni}–${posledniSeZvukem} a trvá ${Math.round(delka / 60)} minut. Namluvil jej syntetický hlas, výslovnost některých výrazů proto může znít neobvykle.${procvicovani.length ? ` Závěrečné procvičování (snímky ${procvicovani[0].cislo}–${posledni}) je bez zvuku; řešení úloh rozbalíte tlačítkem „Ukázat řešení“ u poznámek.` : ''}`, '');
out.push(`**Ovládání z klávesnice:** mezerník spustí nebo pozastaví nahrávku, šipky vlevo a vpravo přejdou na předchozí nebo další snímek. Prohlížeč si pamatuje, kde jste skončili.`, '');
const ke = [`[nahrávka výkladu (MP3, ${mb} MB)](${web.url})`];
for (const s of keStazeni) ke.push(`[${s.popis}](../${s.soubor})`);
out.push(`**Ke stažení:** ${ke.join(', ')}.`, '');
out.push(':::', '');
out.push(`::: {#prehravac-${nn} .prehravac .viz data-audio="${escAttr(web.url)}" data-delka="${delka}" data-klic="prezentace-${nn}"}`, '');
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
  if (s.start === undefined && maReseni(s) && t) {
    out.push('::: {.callout-note collapse="true" title="Ukázat řešení"}', t, ':::', '');
  } else if (t) out.push(t, '');
  out.push(':::::', '', '::::', '');
}
out.push(':::', '');
out.push('```{=html}', '<script src="../assets/prezentace/prehravac.js" defer></script>', '```', '');
const text = out.join('\n');
for (const viz of new Set([...kapText.matchAll(/\]\((viz_[a-z0-9_]+)\.qmd/g)].map(m => m[1]))) {
  if (!vizualizace.has(viz)) console.warn(`Upozornění: kapitola odkazuje na vizualizaci ${viz}, poznámky prezentace ne.`);
}

const cil = path.join(ROOT, `quarto/prezentace_${nn}.qmd`);
if (jenKontrola) {
  const ulozeno = fs.existsSync(cil) ? fs.readFileSync(cil, 'utf8').replace(/\r\n/g, '\n') : '';
  if (ulozeno !== text) fail(`${rel(cil)} neodpovídá zdrojům; spusťte node scripts/prezentace-prehravac.cjs --kapitola ${kapitola}`);
  console.log(`${rel(cil)} odpovídá zdrojům.`);
} else {
  fs.writeFileSync(cil, text);
  console.log(`${rel(cil)}: ${seznam.length} snímků, se zvukem ${seznam.length - procvicovani.length}, procvičování ${procvicovani.length}, otázek k zamyšlení ${otazek}, vynechaných organizačních pokynů ${vynechano}, odkazů na vizualizace ${vizualizace.size}.`);
  const bezReseni = procvicovani.filter(s => !maReseni(s)).map(s => `${s.cislo} („${s.titulek}“)`);
  if (bezReseni.length) console.log(`  Procvičování s viditelnými poznámkami (bez bloku „Ukázat řešení“): ${bezReseni.join(', ')}.`);
}
