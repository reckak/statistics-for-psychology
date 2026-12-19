#!/usr/bin/env node
/* Kontrola stránek „Prezentace s výkladem“ (R96, docs/PREZENTACE_S_VYKLADEM.md) ve vykresleném webu.

   Použití:  node scripts/check-prehravac.cjs [--kapitola 1,10] [--prohlizece chromium,webkit] [--github]
   Bez --kapitola zkontroluje postupně všechny stránky quarto/prezentace_NN.qmd.

   Spouští se po `quarto render` nad složkou _book. Testovací server ve stránce nahradí adresu
   nahrávky ve vydání na GitHubu svou adresou, která jako GitHub přesměruje (z jiného původu) na
   „podepsanou“ adresu místní webové verze MP3 z manifestu a podává ji s HTTP Range. Přesměrování
   v serveru místo zachytávání požadavků Playwrightem: WebKit požadavky přehrávače nezachytí. Ověří:
   - shodu stránky se zdroji: počet snímků, obrázky, titulky a časy podle manifestu, poznámky z DOCX;
   - odkazy na interaktivní vizualizace: každá z kapitoly právě jednou a cíl je ve webu;
   - synchronizaci: čas nahrávky zobrazí snímek a poznámky, přechod na snímek posune nahrávku;
   - ovládání tlačítky, osnovou, posuvníkem, rychlostí a klávesnicí;
   - procvičování bez zvuku se sbalenými řešeními a událost „prez-zobraz“;
   - konec nahrávky, obnovení po vypršení podepsané adresy (HTTP 403) a uložení pozice;
   - souběhy při obnově zdroje: pozastavená nahrávka stojí a posun po obnově se vždy dokončí;
   - rozložení vedle sebe na počítači, pod sebou na mobilu a bez vodorovného přetečení.
   S --github navíc přehraje a posune skutečnou nahrávku z vydání na GitHubu (potřebuje síť).
   Bez místní MP3 (v CI se nahrávky necommitují) ověří vše kromě přehrávání.
   Snímky obrazovky ukládá do tmp/verification/. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const pw = require(process.env.PLAYWRIGHT_MODULE || path.resolve('node_modules/playwright'));

const args = process.argv.slice(2);
const arg = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const kapitoly = arg('--kapitola', fs.readdirSync('quarto').map(f => (f.match(/^prezentace_(\d+)\.qmd$/) || [])[1]).filter(Boolean).join(',')).split(',').map(Number);
if (kapitoly.length > 1) {
  // Každá kapitola ve vlastním procesu; chyba jedné nezastaví kontrolu ostatních.
  const zbytek = args.filter((a, i) => a !== '--kapitola' && args[i - 1] !== '--kapitola');
  const chybne = kapitoly.filter(k => spawnSync(process.execPath, [__filename, '--kapitola', String(k), ...zbytek], { stdio: 'inherit' }).status !== 0);
  if (chybne.length) console.error(`Kontrola neprošla u kapitol: ${chybne.join(', ')}`);
  process.exit(chybne.length ? 1 : 0);
}
const kapitola = kapitoly[0];
const nn = String(kapitola).padStart(2, '0');
const prohlizece = arg('--prohlizece', 'chromium').split(',');
const github = args.includes('--github');
const root = path.resolve('_book');
const prefix = '/statistics-for-psychology/';
const stranka = `quarto/prezentace_${nn}.html`;
const presDir = path.resolve(`presentations/kapitola_${nn}`);
const manifest = JSON.parse(fs.readFileSync(path.join(presDir, fs.readdirSync(presDir).find(f => f.endsWith('_scenar_manifest.json'))), 'utf8'));
const snimkyJson = JSON.parse(fs.readFileSync(path.resolve(`assets/prezentace/kapitola_${nn}/snimky.json`), 'utf8').replace(/^﻿/, ''));
const web = manifest.web_audio;
// Časy snímků ve webové verzi (bez oznámení snímků).
const starts = web.chapter_starts;
const mp3 = path.resolve(web.path);
// Snímek pro zkoušku osnovy: za ním musí být ještě aspoň dva snímky s výkladem.
const zkusebni = Math.min(30, starts.length - 2);
const maMp3 = github || fs.existsSync(mp3);
if (!maMp3) console.log(`Místní nahrávka ${web.path} chybí; přehrávání se neověří.`);
fs.mkdirSync('tmp/verification', { recursive: true });

// --- Místní server: kniha pod prefixem a nahrávka s HTTP Range a „podepsanými“ adresami -------------
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.mp3': 'application/octet-stream' };
const vyprsele = new Set();
let podpis = 0;
const pozadavkyAudia = [];
const server = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://localhost');
  if (u.pathname.startsWith('/github/')) {
    podpis += 1;
    res.writeHead(302, { location: `http://127.0.0.1:${server.address().port}/media/audio.mp3?sig=${podpis}` });
    return res.end();
  }
  if (u.pathname === '/media/audio.mp3') {
    const sig = u.searchParams.get('sig');
    const zaznam = { sig, range: req.headers.range || '', od: 0, odeslano: 0 };
    pozadavkyAudia.push(zaznam);
    if (vyprsele.has(sig)) { res.writeHead(403); return res.end(); }
    // Bez místní nahrávky (CI) odpoví 404; WebKit si zdroj načítá i bez spuštění přehrávání.
    if (!maMp3) { res.writeHead(404); return res.end(); }
    const size = fs.statSync(mp3).size;
    const m = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
    let start = 0, end = size - 1, status = 200;
    if (m) { start = m[1] ? Number(m[1]) : 0; end = m[2] ? Math.min(Number(m[2]), size - 1) : size - 1; status = 206; }
    zaznam.od = start;
    // Stejně jako úložiště vydání GitHubu: obecný typ obsahu a podpora rozsahů. Data posíláme
    // zpomaleně (asi 320 kB/s), aby prohlížeč nenačetl celou nahrávku a posun vyvolal nový požadavek.
    res.writeHead(status, { 'Content-Type': 'application/octet-stream', 'Accept-Ranges': 'bytes', 'Content-Length': end - start + 1, ...(status === 206 ? { 'Content-Range': `bytes ${start}-${end}/${size}` } : {}) });
    const stream = fs.createReadStream(mp3, { start, end, highWaterMark: 64 * 1024 });
    stream.on('data', chunk => { zaznam.odeslano += chunk.length; stream.pause(); res.write(chunk, () => setTimeout(() => stream.resume(), 200)); });
    stream.on('end', () => res.end());
    res.on('close', () => stream.destroy());
    return;
  }
  let route = decodeURIComponent(u.pathname);
  if (!route.startsWith(prefix)) { res.writeHead(404); return res.end(); }
  route = route.slice(prefix.length) || 'index.html';
  const file = path.resolve(root, route);
  if (!file.startsWith(root + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()) { res.writeHead(404); return res.end(); }
  res.setHeader('Content-Type', types[path.extname(file)] || 'application/octet-stream');
  if (!github && route === stranka) {
    const html = fs.readFileSync(file, 'utf8');
    const zdroj = `data-audio="${web.url}"`;
    if (!html.includes(zdroj)) { res.writeHead(500); return res.end('Stránka nemá data-audio s adresou z manifestu'); }
    return res.end(html.replace(zdroj, `data-audio="http://localhost:${server.address().port}/github/${path.basename(web.url)}"`));
  }
  fs.createReadStream(file).pipe(res);
});

const stav = page => page.evaluate(() => {
  const r = document.querySelector('.prehravac');
  const vid = [...r.querySelectorAll(':scope > .prez-snimek')].filter(s => !s.hidden);
  const a = r.querySelector('audio');
  return { viditelne: vid.map(s => Number(s.dataset.snimek)), cas: a.currentTime, paused: a.paused, rate: a.playbackRate, ready: a.readyState, posuvnik: Number(r.querySelector('.prez-osa input').value), osnova: r.querySelector('.prez-osnova select').selectedOptions[0].textContent, stav: r.querySelector('.prez-stav').textContent };
});
const cekej = async (page, fn, arg, popis, timeout = 15000) => {
  try { await page.waitForFunction(fn, arg, { timeout }); } catch (e) { throw new Error(`Nesplněno: ${popis}\n${JSON.stringify(await stav(page))}`); }
};
const startOf = n => starts.find(c => c.slide === n).start_seconds;

// Pole rychlosti: zápis s čárkou i tečkou, meze, neplatný zápis, klávesy a tlačítka po 0,01.
async function zkontrolujRychlost(page) {
  const pole = page.locator('input[aria-label="Rychlost přehrávání"]');
  const over = async (hodnota, popis) => {
    const r = await page.evaluate(() => { const p = document.querySelector('.prez-rychlost input'); return [p.value, document.querySelector('.prehravac audio').playbackRate, Number(p.getAttribute('aria-valuenow'))]; });
    assert.deepEqual(r, [hodnota.toFixed(2).replace('.', ','), hodnota, hodnota], popis);
  };
  const zapis = async (text, hodnota) => { await pole.fill(text); await pole.press('Enter'); await over(hodnota, `Rychlost zapsaná jako „${text}“`); };
  await over(1, 'Výchozí rychlost');
  for (const [text, hodnota] of [['1,37', 1.37], ['1.5', 1.5], ['1,256', 1.26], ['3', 2], ['0,1', 0.75], ['abc', 0.75], ['', 0.75], ['1,25×', 1.25]]) await zapis(text, hodnota);
  // Platná hodnota platí už při psaní, rozepsaná ne.
  await pole.fill('1,4');
  assert.equal((await stav(page)).rate, 1.4, 'Rychlost se mění už při psaní');
  await pole.fill('0');
  assert.equal((await stav(page)).rate, 1.4, 'Rozepsaná hodnota mimo rozmezí se nepoužije');
  await zapis('1,25', 1.25);
  for (const [klavesa, hodnota] of [['ArrowUp', 1.26], ['ArrowDown', 1.25], ['PageUp', 1.35], ['PageDown', 1.25]]) { await pole.press(klavesa); await over(hodnota, `Klávesa ${klavesa}`); }
  const [rychleji, pomaleji] = ['Zrychlit o 0,01', 'Zpomalit o 0,01'].map(name => page.getByRole('button', { name }));
  await rychleji.click(); await over(1.26, 'Tlačítko přidá 0,01');
  await pomaleji.click(); await pomaleji.click(); await over(1.24, 'Tlačítko ubere 0,01');
  // Podržené tlačítko krokuje opakovaně, zastaví se na mezi a po uvolnění už rychlost nemění.
  await zapis('1,95', 1.95);
  await rychleji.hover();
  await page.mouse.down();
  await cekej(page, () => document.querySelector('.prehravac audio').playbackRate === 2, null, 'podržené tlačítko dojde na mez 2×');
  await page.mouse.up();
  assert(await rychleji.isDisabled(), 'Na horní mezi je zrychlení vypnuté');
  await pomaleji.click(); await over(1.99, 'Po podržení tlačítka krok zpět');
  await page.waitForTimeout(300); await over(1.99, 'Krokování po uvolnění skončilo');
  // Zvolená rychlost se uloží a po novém načtení obnoví.
  await zapis('1,33', 1.33);
  await page.reload();
  await page.waitForSelector('.prez-aktivni');
  await over(1.33, 'Obnovení uložené rychlosti');
  await zapis('1', 1);
}

async function zkontroluj(nazev) {
  const browser = await pw[nazev].launch({ headless: true });
  const base = `http://127.0.0.1:${server.address().port}`;
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const errors = [];
  const page = await context.newPage();
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error' && !/403|Failed to load resource/.test(m.text())) errors.push(m.text()); });
  await page.goto(base + prefix + stranka);
  await page.waitForSelector('.prez-aktivni');
  const mp3Ok = await page.evaluate(() => document.createElement('audio').canPlayType('audio/mpeg'));
  console.log(`${nazev}: canPlayType('audio/mpeg') = „${mp3Ok}“`);

  // Stránka odpovídá zdrojům.
  const data = await page.evaluate(() => [...document.querySelectorAll('.prez-snimek')].map(s => ({
    n: Number(s.dataset.snimek), t: s.dataset.titulek, start: s.dataset.start === undefined ? null : Number(s.dataset.start),
    img: s.querySelector('img').getAttribute('src'), alt: s.querySelector('img').alt, poz: s.querySelector('.prez-poznamky').textContent.trim().length,
    reseni: s.querySelectorAll('.callout[title="Ukázat řešení"]').length,
  })));
  assert.equal(data.length, snimkyJson.snimky.length, 'Počet snímků');
  for (const [i, s] of data.entries()) {
    assert.equal(s.n, i + 1, 'Pořadí snímků');
    assert(s.img.endsWith(snimkyJson.snimky[i].soubor), `Obrázek snímku ${s.n}`);
    assert(s.alt.startsWith(`Snímek ${s.n}:`) && s.alt.length > 20, `Alternativní text snímku ${s.n}`);
    assert(s.poz > 20, `Poznámky snímku ${s.n}`);
    const c = starts.find(x => x.slide === s.n);
    if (c) assert.equal(s.start, c.start_seconds, `Čas snímku ${s.n}`);
    else assert.equal(s.start, null, `Snímek ${s.n} bez zvuku`);
  }
  assert.equal(data.filter(s => s.start !== null).length, starts.length, 'Snímky se zvukem');
  const procvicovani = data.filter(s => s.start === null);
  assert(procvicovani.every(s => s.reseni === (/^(Úloha \d|Práce v Excelu)/.test(s.t) ? 1 : 0)), 'Řešení úloh ve sbaleném bloku');
  const loaded = await page.evaluate(async () => {
    const imgs = [...document.querySelectorAll('.prez-snimek img')];
    return Promise.all(imgs.map(i => new Promise(res => { const x = new Image(); x.onload = () => res(x.naturalWidth); x.onerror = () => res(0); x.src = i.src; })));
  });
  assert(loaded.every(w => w === snimkyJson.sirka), 'Všechny obrázky snímků se načtou');
  // Soubory ke stažení: stránka nabízí právě ty, které kapitola má (kapitola 1 doprovodný sešit nemá).
  const keStazeni = fs.readdirSync(presDir).filter(f => /(_cviceni\.xlsx|_cviceni_grafy\.pdf|_vyklad\.xlsx|_uloha_\d+_.*_grafy\.pdf)$/.test(f) && !f.startsWith('~$')).sort();
  const odkazy = await page.evaluate(() => [...document.querySelectorAll('.prez-uvod a[href*="/presentations/"]')].map(a => a.href));
  assert.deepEqual(odkazy.map(h => path.posix.basename(new URL(h).pathname)).sort(), keStazeni, 'Odkazy na soubory ke stažení');
  for (const h of odkazy) assert.equal((await page.request.get(h)).status(), 200, `Soubor ke stažení je ve webu: ${h}`);
  assert.equal(await page.locator('a', { hasText: 'nahrávka výkladu' }).getAttribute('href'), web.url, 'Odkaz na nahrávku');

  // Otázky k zamyšlení: otázka je vidět, odpověď až po rozbalení.
  const otazky = await page.evaluate(() => [...document.querySelectorAll('.prez-poznamky li')]
    .filter(li => /^Otázka k zamyšlení:/.test(li.textContent.trim()))
    .map(li => ({ id: li.closest('.prez-snimek').id, odpoved: !!li.querySelector(':scope > details.prez-odpoved:not([open]) > summary') })));
  assert(otazky.length > 0 && otazky.every(o => o.odpoved), 'Každá otázka k zamyšlení má sbalenou odpověď');

  // Interaktivní vizualizace: poznámky odkazují na každou vizualizaci kapitoly právě jednou.
  const vizKapitoly = [...new Set([...fs.readFileSync(`quarto/kapitola_${nn}.qmd`, 'utf8').matchAll(/\]\((viz_[a-z0-9_]+)\.qmd/g)].map(m => `${m[1]}.html`))].sort();
  const vizOdkazy = await page.evaluate(() => [...document.querySelectorAll('.prez-poznamky a[href*="viz_"]')].map(a => a.href));
  assert.deepEqual(vizOdkazy.map(h => path.posix.basename(new URL(h).pathname)).sort(), vizKapitoly, 'Odkazy na interaktivní vizualizace');
  for (const h of vizOdkazy) {
    assert(h.startsWith(base + prefix), `Odkaz na vizualizaci vede uvnitř knihy: ${h}`);
    assert.equal((await page.request.get(h)).status(), 200, `Vizualizace je ve webu: ${h}`);
  }

  // Výchozí stav a rozložení na počítači.
  let s = await stav(page);
  assert.deepEqual(s.viditelne, [1], 'Na začátku je vidět jen snímek 1');
  assert.equal(await page.locator('.prez-osnova optgroup').count(), procvicovani.length ? 2 : 1);
  assert.equal(await page.locator('.prez-znacky > span').count(), starts.length - 1, 'Značky snímků na časové ose');
  const box = sel => page.locator(`#snimek-01 ${sel}`).boundingBox();
  const [img, poz] = [await box('.prez-obraz'), await box('.prez-poznamky')];
  assert(poz.x > img.x + img.width - 1 && Math.abs(poz.y - img.y) < 2 && Math.abs(poz.height - img.height) < 2, 'Na počítači jsou poznámky vedle snímku a mají jeho výšku');
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), 'Bez přetečení na počítači');
  await page.locator('.prehravac').screenshot({ path: `tmp/verification/prezentace-${nn}-${nazev}-desktop.png` });

  // Tlačítko „Další snímek“ a přehrání: nahrávka začne na výkladu snímku 2.
  // Pruh se šipkami pod snímkem: nezakrývá obrázek; na prvním snímku je neaktivní šipka zpět, na posledním vpřed.
  const sipky = n => page.evaluate(n => [...document.querySelectorAll(`#snimek-${n} .prez-navigace .prez-sipka`)].map(b => `${b.getAttribute('aria-label')}${b.disabled ? ' (neaktivní)' : ''}`), n);
  assert.deepEqual(await sipky('01'), ['Předchozí snímek (neaktivní)', 'Další snímek'], 'Šipky na snímku 1');
  assert.deepEqual(await sipky(String(data.length).padStart(2, '0')), ['Předchozí snímek', 'Další snímek (neaktivní)'], 'Šipky na posledním snímku');
  const [obr1, pruh1] = [await page.locator('#snimek-01 .prez-obraz img').boundingBox(), await page.locator('#snimek-01 .prez-navigace').boundingBox()];
  assert(pruh1.y >= obr1.y + obr1.height, 'Pruh se šipkami je pod obrázkem snímku');
  const sirky = await page.evaluate(() => [...document.querySelectorAll('#snimek-01 .prez-navigace .prez-sipka')].map(b => b.getBoundingClientRect().width));
  assert(Math.abs(sirky[0] - sirky[1]) < 0.5, `Obě šipky mají stejnou šířku (${sirky})`);
  assert.equal((await page.locator('#snimek-01 .prez-navigace .prez-sipka').allInnerTexts()).join('').trim(), '', 'Tlačítka v pruhu mají jen šipku');
  // Ukazatel postupu zabírá všechno místo mezi tlačítky kromě mezer.
  const volnoVPruhu = () => page.evaluate(() => {
    const w = e => e.getBoundingClientRect().width, pruh = document.querySelector('#snimek-01 .prez-navigace');
    return w(pruh) - w(pruh.querySelector('.prez-postup')) - [...pruh.querySelectorAll('.prez-sipka')].reduce((a, b) => a + w(b), 0);
  });
  assert(await volnoVPruhu() < 32, 'Ukazatel postupu vyplňuje pruh na počítači');
  assert.equal((await page.locator('#snimek-01 .prez-navigace-cislo').innerText()).trim(), `Snímek 1 z ${data.length}`, 'Číslo snímku v pruhu na počítači');
  // Ukazatel postupu pod číslem snímku: podíl odpovídá pořadí snímku.
  const postup = await page.evaluate(() => [...document.querySelectorAll('.prez-postup')].map(p => [Number(p.getAttribute('aria-valuenow')), p.firstElementChild.style.width]));
  assert(postup.length === data.length && postup.every(([n, w], i) => n === i + 1 && Math.abs(parseFloat(w) - 100 * (i + 1) / data.length) < 0.01), 'Ukazatel postupu u každého snímku');
  await zkontrolujRychlost(page);
  const sipka = (n, smer) => page.locator(`#snimek-${String(n).padStart(2, '0')} .prez-sipka-${smer}`);
  await page.locator('.prez-ovladani').getByRole('button', { name: 'Další snímek' }).click();
  s = await stav(page);
  assert.deepEqual(s.viditelne, [2]);
  assert.equal(s.posuvnik, Math.floor(startOf(2)), 'Posuvník na začátku snímku 2');
  if (mp3Ok && maMp3) {
    await page.getByRole('button', { name: 'Přehrát výklad' }).click();
    await cekej(page, t => { const a = document.querySelector('.prehravac audio'); return !a.paused && a.currentTime >= t && a.currentTime < t + 5; }, startOf(2) - 0.1, 'přehrávání od snímku 2');
    assert.deepEqual((await stav(page)).viditelne, [2]);
    // Časy snímků platí jen pro verzi nahrávky, pro kterou je stránka vytvořena (s --github: verze ve vydání).
    const delkaAudia = await page.evaluate(() => document.querySelector('.prehravac audio').duration);
    assert(Math.abs(delkaAudia - web.duration_seconds) < 0.5, `Nahrávka má ${delkaAudia} s, stránka počítá s ${web.duration_seconds} s (je ve vydání jiná verze?)`);
    assert(await page.locator('.prez-varovani').isHidden(), 'Bez varování o jiné délce nahrávky');
    // Šipka na snímku během přehrávání: další snímek, nahrávka na jeho výkladu a hraje dál.
    await sipka(2, 'vpravo').click();
    await cekej(page, t => { const a = document.querySelector('.prehravac audio'); return !document.querySelector('#snimek-03').hidden && !a.paused && a.currentTime >= t - 0.1 && a.currentTime < t + 5; }, startOf(3), 'šipka vpravo při přehrávání: snímek 3 a nahrávka hraje dál');
    // Při pozastavené nahrávce: předchozí snímek, nahrávka na jeho začátku a zůstane pozastavená.
    await page.evaluate(() => document.querySelector('.prehravac audio').pause());
    await sipka(3, 'vlevo').click();
    await cekej(page, t => { const a = document.querySelector('.prehravac audio'); return !document.querySelector('#snimek-02').hidden && !a.seeking && Math.abs(a.currentTime - t) < 0.5; }, startOf(2), 'šipka vlevo při pozastavení: snímek 2 na začátku výkladu');
    await page.waitForTimeout(800);
    assert.equal((await stav(page)).paused, true, 'Šipka nespustí pozastavenou nahrávku');
    await page.getByRole('button', { name: 'Přehrát výklad' }).click();
    await cekej(page, () => !document.querySelector('.prehravac audio').paused, null, 'přehrávání znovu spuštěno');
    // Posun nahrávky zobrazí odpovídající snímek i poznámky.
    await page.evaluate(t => { document.querySelector('.prehravac audio').currentTime = t; }, startOf(14) + 1);
    await cekej(page, () => !document.querySelector('#snimek-14').hidden, null, 'snímek 14 podle času');
    assert(await page.locator('#snimek-14 .prez-poznamky').isVisible(), 'Poznámky snímku 14');
    // Osnova posune nahrávku na začátek snímku.
    await page.locator('.prez-osnova select').selectOption({ label: `${zkusebni}. ${data[zkusebni - 1].t}` });
    await cekej(page, t => Math.abs(document.querySelector('.prehravac audio').currentTime - t) < 1.5, startOf(zkusebni), `osnova posune nahrávku na snímek ${zkusebni}`);
    // −10 s vrátí nahrávku před začátek zvoleného snímku, tedy do výkladu některého z předchozích.
    const zpet = [...starts].reverse().find(c => c.start_seconds <= startOf(zkusebni) - 10).slide;
    await page.getByRole('button', { name: 'O 10 sekund zpět' }).click();
    await cekej(page, n => !document.querySelector(`#snimek-${n}`).hidden, String(zpet).padStart(2, '0'), `zpět o 10 s na snímek ${zpet}`);
    // Rychlost během přehrávání: šipky a mezerník v poli nemění snímek ani nepozastaví nahrávku.
    const rychlost = page.locator('input[aria-label="Rychlost přehrávání"]');
    const predRychlosti = (await stav(page)).viditelne;
    await rychlost.fill('1,5');
    for (const k of ['ArrowLeft', 'ArrowRight', ' ', 'Enter']) await page.keyboard.press(k);
    s = await stav(page);
    assert.equal(s.rate, 1.5, 'Rychlost 1,5×');
    assert.equal(s.paused, false, 'Mezerník v poli rychlosti nepozastaví nahrávku');
    assert.deepEqual(s.viditelne, predRychlosti, 'Šipky v poli rychlosti nemění snímek');
    // Klávesnice: šipka vpravo a mezerník (fokus mimo ovládací prvky).
    await page.evaluate(() => document.activeElement && document.activeElement.blur());
    await page.keyboard.press('ArrowRight');
    await cekej(page, n => !document.querySelector(`#snimek-${n}`).hidden, String(zpet + 1).padStart(2, '0'), `šipka vpravo na snímek ${zpet + 1}`);
    await page.keyboard.press(' ');
    await cekej(page, () => document.querySelector('.prehravac audio').paused, null, 'mezerník pozastaví');
    await page.keyboard.press(' ');
    await cekej(page, () => !document.querySelector('.prehravac audio').paused, null, 'mezerník spustí');

    // Vypršení podepsané adresy: další požadavek na rozsah skončí 403, přehrávač zdroj obnoví.
    const predtim = podpis;
    if (!github) {
      for (let i = 1; i <= podpis; i++) vyprsele.add(String(i));
      // Cílem je snímek, jehož data server ještě neposlal, aby prohlížeč musel poslat nový požadavek
      // (WebKit pro Windows nehlásí audio.buffered, proto podle odeslaných bajtů).
      const bajt = t => Math.floor(t * web.bitrate / 8);
      const okraj = 256 * 1024;
      const cilovy = starts.find(c => c.slide > 2 && pozadavkyAudia.every(p => bajt(c.start_seconds) < p.od - okraj || bajt(c.start_seconds) > p.od + p.odeslano + okraj));
      const cil = cilovy && cilovy.slide;
      assert(cil, 'Nalezen snímek mimo načtenou část nahrávky');
      const cilId = String(cil).padStart(2, '0');
      await page.locator('.prez-osnova select').selectOption({ label: `${cil}. ${data[cil - 1].t}` });
      await cekej(page, n => !document.querySelector(`#snimek-${n}`).hidden, cilId, `snímek ${cil} po vypršení`);
      // Přehrávání musí skutečně pokračovat (čas postoupí aspoň o 1 s), ne jen hlásit stav.
      await cekej(page, t => { const a = document.querySelector('.prehravac audio'); return !a.paused && a.currentTime >= t + 1 && a.currentTime < t + 8; }, startOf(cil), `obnovení po vypršení adresy (403) na snímku ${cil}`, 30000);
      if (process.env.LADENI) console.log(nazev, 'cil', cil, 'podpis', predtim, '->', podpis, JSON.stringify(pozadavkyAudia.slice(-8)), JSON.stringify(await page.evaluate(() => { const b = document.querySelector('.prehravac audio').buffered; return [...Array(b.length)].map((_, i) => [b.start(i), b.end(i)]); })));
      assert(podpis > predtim, 'Po chybě se zdroj načetl znovu přes adresu ve vydání');
      assert.equal((await stav(page)).rate, 1.5, 'Obnova zdroje zachová zvolenou rychlost');
      assert(pozadavkyAudia.some(p => vyprsele.has(p.sig)), 'Test opravdu narazil na vypršenou adresu');
    }

    // Procvičování: zvuk se pozastaví, řešení jsou sbalená.
    if (procvicovani.length) {
      const prvni = procvicovani.find(x => x.reseni) || procvicovani[0];
      await page.locator('.prez-osnova select').selectOption({ label: `${prvni.n}. ${prvni.t}` });
      await cekej(page, n => !document.querySelector(`#snimek-${String(n).padStart(2, '0')}`).hidden && document.querySelector('.prehravac audio').paused, prvni.n, 'snímek procvičování pozastaví nahrávku');
      const callout = page.locator(`#snimek-${String(prvni.n).padStart(2, '0')} .callout[title="Ukázat řešení"]`);
      assert.equal(await callout.locator('[data-bs-toggle="collapse"]').getAttribute('aria-expanded'), 'false');
      assert.equal(await callout.locator('.callout-collapse').isVisible(), false, 'Řešení je na začátku skryté');
      await callout.locator('[data-bs-toggle="collapse"]').click();
      await callout.locator('.callout-collapse').waitFor({ state: 'visible' });
      // Šipkou mezi snímky procvičování; nahrávka zůstane pozastavená.
      if (data[prvni.n]) {
        await sipka(prvni.n, 'vpravo').click();
        assert.deepEqual((await stav(page)).viditelne, [prvni.n + 1], 'Šipka vpravo v procvičování');
        assert.equal((await stav(page)).paused, true);
        await sipka(prvni.n + 1, 'vlevo').click();
        assert.deepEqual((await stav(page)).viditelne, [prvni.n], 'Šipka vlevo v procvičování');
      }
      // Událost „prez-zobraz“ zobrazí skrytý snímek (používá ji check-html.cjs).
      const posledni = procvicovani[procvicovani.length - 1];
      await page.evaluate(n => document.querySelector(`#snimek-${n} .prez-poznamky`).dispatchEvent(new CustomEvent('prez-zobraz', { bubbles: true })), String(posledni.n).padStart(2, '0'));
      assert.deepEqual((await stav(page)).viditelne, [posledni.n], 'Událost prez-zobraz');
      // Konec nahrávky nabídne procvičování.
      await page.evaluate(t => { const a = document.querySelector('.prehravac audio'); a.currentTime = t; a.play(); }, web.duration_seconds - 1.5);
      await cekej(page, () => /skončil/.test(document.querySelector('.prez-stav').textContent), null, 'konec nahrávky', 20000);
      assert.deepEqual((await stav(page)).viditelne, [starts[starts.length - 1].slide], 'Po konci zůstane poslední snímek s výkladem');
      await page.getByRole('button', { name: 'Pokračovat procvičováním' }).click();
      assert.deepEqual((await stav(page)).viditelne, [procvicovani[0].n]);
    }
  } else {
    console.log(`${nazev}: ${mp3Ok ? 'bez místní nahrávky' : 'prohlížeč neumí MP3'}; ověřeno jen ovládání bez přehrávání.`);
    await page.locator('.prez-osnova select').selectOption({ label: `${zkusebni}. ${data[zkusebni - 1].t}` });
    s = await stav(page);
    assert.deepEqual(s.viditelne, [zkusebni]);
    assert.equal(s.posuvnik, Math.floor(startOf(zkusebni)));
    await page.evaluate(() => document.activeElement && document.activeElement.blur());
    await page.keyboard.press('ArrowRight');
    assert.deepEqual((await stav(page)).viditelne, [zkusebni + 1]);
    await sipka(zkusebni + 1, 'vpravo').click();
    s = await stav(page);
    assert.deepEqual(s.viditelne, [zkusebni + 2], 'Šipka vpravo na snímku');
    assert.equal(s.posuvnik, Math.floor(startOf(zkusebni + 2)), 'Šipka posune nahrávku na výklad snímku');
  }

  // Uložená pozice a odkaz #snimek-NN po novém načtení.
  await page.locator('.prez-osnova select').selectOption({ label: `20. ${data[19].t}` });
  await page.reload();
  await page.waitForSelector('.prez-aktivni');
  s = await stav(page);
  assert.deepEqual(s.viditelne, [20], 'Obnovení uložené pozice');
  // Bez nahrávky WebKit zdroj načte hned (preload="none" nedodrží) a zprávu přepíše hlášení chyby.
  assert.match(s.stav, maMp3 ? /Pokračujete tam, kde jste skončili: snímek 20/ : /Pokračujete tam, kde jste skončili: snímek 20|nepodařilo načíst/);
  // Změna jen hashe stránku znovu nenačte; WebKit pošle hashchange až po návratu goto, proto se čeká.
  await page.goto(base + prefix + stranka + '#snimek-07');
  await page.waitForSelector('.prez-aktivni');
  await cekej(page, () => !document.querySelector('#snimek-07').hidden, null, 'odkaz #snimek-07');
  assert.deepEqual((await stav(page)).viditelne, [7], 'Odkaz #snimek-07');

  // Odpověď na otázku k zamyšlení: rozbalí se kliknutím i mezerníkem, mezerník přitom nespustí nahrávku.
  await page.locator('.prez-osnova select').selectOption({ label: `1. ${data[0].t}` });
  const odpoved = page.locator('#snimek-01 details.prez-odpoved').first();
  assert.equal(await odpoved.locator(':scope > p').first().isVisible(), false, 'Odpověď je na začátku skrytá');
  await odpoved.locator('summary').click();
  assert(await odpoved.locator(':scope > p').first().isVisible(), 'Kliknutí zobrazí odpověď');
  await odpoved.locator('summary').focus();
  await page.keyboard.press(' ');
  await cekej(page, () => !document.querySelector('#snimek-01 details.prez-odpoved').open, null, 'mezerník na „Zobrazit odpověď“ odpověď sbalí');
  assert.equal((await stav(page)).paused, true, 'Mezerník na „Zobrazit odpověď“ nespustí nahrávku');

  // Široké okno: hlavní sloupec s přehrávačem je spolu s nabídkou na středu (bez přetékání doprava).
  await page.setViewportSize({ width: 2400, height: 1300 });
  const okraje = await page.evaluate(() => {
    const nab = document.querySelector('#quarto-sidebar').getBoundingClientRect();
    const pr = document.querySelector('.prehravac').getBoundingClientRect();
    return { vlevo: nab.left, vpravo: innerWidth - pr.right, sirka: pr.width };
  });
  assert(Math.abs(okraje.vlevo - okraje.vpravo) < 80 && okraje.sirka > 1000, `Rozvržení je na středu (${JSON.stringify(okraje)})`);
  await page.setViewportSize({ width: 1440, height: 900 });

  // Mobil: snímek nad poznámkami, bez vodorovného přetečení.
  await page.setViewportSize({ width: 375, height: 812 });
  const [mi, mp] = [await page.locator('#snimek-01 .prez-obraz').boundingBox(), await page.locator('#snimek-01 .prez-poznamky').boundingBox()];
  assert(mp.y >= mi.y + mi.height - 1, 'Na mobilu jsou poznámky pod snímkem');
  assert.equal((await page.locator('#snimek-01 .prez-navigace-cislo').innerText()).trim(), `Snímek 1 z ${data.length}`, 'Číslo snímku v pruhu na mobilu');
  assert(await volnoVPruhu() < 32, 'Ukazatel postupu vyplňuje pruh na mobilu');
  const [mn, mt] = [await page.locator('#snimek-01 .prez-navigace').boundingBox(), await page.locator('#snimek-01 .prez-sipka-vpravo').boundingBox()];
  assert(mn.height < 50 && Math.abs(mt.height - mn.height) < 12, `Pruh se šipkami se na mobilu vejde na jeden řádek (${JSON.stringify([mn, mt])})`);
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), 'Bez přetečení na mobilu');
  await page.locator('.prehravac').screenshot({ path: `tmp/verification/prezentace-${nn}-${nazev}-mobile.png` });

  // Nahrávka jiné délky, než pro jakou je stránka (např. jiná verze ve vydání): přehrávač varuje.
  if (mp3Ok && maMp3) {
    const jina = await context.newPage();
    jina.on('pageerror', e => errors.push(e.message));
    await jina.route(u => u.pathname.endsWith(stranka), async route => {
      const r = await route.fetch();
      route.fulfill({ response: r, body: (await r.text()).replace(/data-delka="[^"]*"/, 'data-delka="1800"') });
    });
    await jina.goto(base + prefix + stranka);
    await jina.waitForSelector('.prez-aktivni');
    // WebKit načte údaje nahrávky hned (preload="none" nedodrží), Chromium až po spuštění.
    await jina.getByRole('button', { name: 'Přehrát výklad' }).click();
    await jina.locator('.prez-varovani').waitFor({ state: 'visible', timeout: 15000 });
    const text = await jina.locator('.prez-varovani').textContent();
    assert(text.includes('30:00') && text.includes(`(${Math.floor(web.duration_seconds / 60)}:`), `Varování uvádí obě délky: ${text}`);
    await jina.close();
  }

  // Souběhy při obnově zdroje. Samy nastanou jen zřídka, proto je test vyvolá uměle: obnovu spustí
  // událost „error“ a první posun po novém načtení nahrávky se na pokyn testu neprovede.
  if (mp3Ok && maMp3) {
    const obnova = await context.newPage();
    obnova.on('pageerror', e => errors.push(e.message));
    await obnova.addInitScript(() => {
      const d = Object.getOwnPropertyDescriptor(HTMLMediaElement.prototype, 'currentTime');
      Object.defineProperty(HTMLMediaElement.prototype, 'currentTime', { ...d, set(v) { if (window.zahoditPosun) window.zahoditPosun = false; else d.set.call(this, v); } });
    });
    const otevri = async n => {
      await obnova.goto('about:blank');
      await obnova.goto(base + prefix + stranka);
      await obnova.waitForSelector('.prez-aktivni');
      await obnova.locator('.prez-osnova select').selectOption({ label: `${n}. ${data[n - 1].t}` });
      await obnova.getByRole('button', { name: 'Přehrát výklad' }).click();
      await cekej(obnova, t => { const a = document.querySelector('.prehravac audio'); return !a.paused && a.currentTime > t + 0.3 && a.currentTime < t + 10; }, startOf(n), `přehrávání od snímku ${n}`, 30000);
    };
    // První požadavek na nahrávku skončí 403: přehrávač načte zdroj znovu a hraje.
    if (!github) vyprsele.add(String(podpis + 1));
    await otevri(3);
    // Obnova hned po pozastavení, ještě před událostí „pause“: nahrávka zůstane stát na svém místě.
    // Pozastavení zvenčí (ovládání systému) bez chyby nahrávky a tlačítkem při chybě sítě.
    for (const tlacitkem of [false, true]) {
      if (tlacitkem) await otevri(3);
      const pozice = await obnova.evaluate(tlacitkem => {
        const a = document.querySelector('.prehravac audio');
        if (tlacitkem) {
          document.querySelector('.prez-play').click();
          Object.defineProperty(a, 'error', { value: { code: 2 }, configurable: true });
        } else a.pause();
        const t = a.currentTime;
        a.dispatchEvent(new Event('error'));
        delete a.error;
        return t;
      }, tlacitkem);
      const popis = tlacitkem ? 'pozastavení tlačítkem' : 'pozastavení zvenčí';
      await cekej(obnova, t => { const a = document.querySelector('.prehravac audio'); return a.readyState >= 1 && !a.seeking && Math.abs(a.currentTime - t) < 1.5; }, pozice, `obnova po pozastavení: nahrávka na svém místě (${popis})`);
      await obnova.waitForTimeout(800);
      assert.equal((await stav(obnova)).paused, true, `Obnova zdroje nespustí pozastavenou nahrávku (${popis})`);
      assert(await obnova.getByRole('button', { name: 'Přehrát výklad' }).isVisible(), `Po obnově pozastavené nahrávky tlačítko nabízí přehrání (${popis})`);
    }
    // Posun po obnově se neprovede: přehrávač to pozná a pokračuje na správném místě, ne od začátku.
    await otevri(5);
    await obnova.evaluate(() => { window.zahoditPosun = true; document.querySelector('.prehravac audio').dispatchEvent(new Event('error')); });
    await cekej(obnova, () => !window.zahoditPosun, null, 'posun po obnově se neprovedl');
    await cekej(obnova, t => { const a = document.querySelector('.prehravac audio'); return !a.paused && !a.seeking && a.currentTime >= t && a.currentTime < t + 30 && !document.querySelector('#snimek-05').hidden; }, startOf(5), 'po neprovedeném posunu hraje dál snímek 5');
    await obnova.close();
  }

  assert.deepEqual(errors, [], `Chyby na stránce (${nazev})`);
  await browser.close();
  console.log(`${nazev}: přehrávač kapitoly ${kapitola} v pořádku${github ? ' (nahrávka z GitHubu)' : maMp3 ? '' : ' (bez přehrávání)'}.`);
}

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  try {
    for (const p of prohlizece) await zkontroluj(p);
  } finally {
    server.close();
  }
})().catch(e => { console.error(e); process.exit(1); });
