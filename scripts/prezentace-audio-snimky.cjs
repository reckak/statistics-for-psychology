#!/usr/bin/env node
/* Nahrávky přednášek syntetizované po snímcích (R53, docs/TEXT2SPEECH.md).

   Použití:  node scripts/prezentace-audio-snimky.cjs --kapitola 1[,2,3] --vstupy
             node scripts/prezentace-audio-snimky.cjs --kapitola 1[,2,3] --kontrola
             node scripts/prezentace-audio-snimky.cjs --kapitola 1[,2,3] --sloucit --tok 96

   Surové nahrávky jsou místní (Git je ignoruje) ve složce audio/kapitola_NN/:
     slide_NN.txt   přesný text snímku pro syntézu (scénář bez řádku se značkou)
     slide_NN.mp3   výstup služby beze změny
     zaznam.json    číslo úlohy, otisky, kredity a nastavení každého snímku

   --vstupy    ověří otisky scénáře a vstupu podle manifestu a zapíše slide_NN.txt.
   --kontrola  nic nemění. Chyba: chybějící snímek, jiný text nebo nastavení, poškozené MP3.
               Upozornění k poslechu: nezvyklé tempo, dlouhá pauza, náhlý konec, přebuzení
               a odlišná hlasitost. Výslovnost kontrola neověřuje.
   --sloucit   dekóduje snímky, sjednotí jejich hlasitost stálým zesílením, upraví pauzy mezi
               snímky a jednou zakóduje mono MP3 se značkami kapitol do
               presentations/kapitola_NN/<základ>_Adam_<tok>k.mp3; zapíše audio a web_audio
               do manifestu. Lze opakovat po výměně kteréhokoli snímku.
   Cesty k nástrojům: proměnné FFMPEG a FFPROBE, jinak PATH. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { spawnSync } = require('node:child_process');

const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const arg = name => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : undefined; };
const kapitoly = String(arg('--kapitola') || '').split(',').map(Number);
const rezim = ['--vstupy', '--kontrola', '--sloucit'].filter(r => args.includes(r));
const tok = Number(arg('--tok') || 96);
if (rezim.length !== 1 || kapitoly.some(k => !Number.isInteger(k) || k < 1) || !Number.isInteger(tok) || tok < 32) {
  console.error('Použití: node scripts/prezentace-audio-snimky.cjs --kapitola 1[,2,3] --vstupy | --kontrola | --sloucit [--tok 96]');
  process.exit(2);
}

const NASTAVENI = { model: 'speech/elevenlabs-v4', voice_id: 'uYFJyGaibp4N2VwYQshk', language_code: 'cs', apply_saved_pronunciations: false };
const HLAS = 'Adam', HLAS_NAZEV = 'Adam – Velvety and Conversational';
const RELEASE = 'https://github.com/reckak/statistics-for-psychology/releases/download/prezentace-audio/';
const RATE = 44100, HOP = 441, FPS = RATE / HOP;      // rozbor po 10 ms
const SIL = -55;                                      // řeč nad SIL (dBFS)
const HLASITOST = -23, SPICKA = -1.5;                 // cílová hlasitost snímku (LUFS) a nejvyšší špička (dBFS)
const PRED = 0.3, ZA = 0.5;                           // ticho před řečí a po ní; pauza mezi snímky je jejich součet (s)

const ffmpeg = process.env.FFMPEG || (process.env.FFPROBE ? process.env.FFPROBE.replace(/ffprobe(?=[^\\/]*$)/i, 'ffmpeg') : 'ffmpeg');
const ffprobe = process.env.FFPROBE || (process.env.FFMPEG ? process.env.FFMPEG.replace(/ffmpeg(?=[^\\/]*$)/i, 'ffprobe') : 'ffprobe');
const rel = p => path.relative(ROOT, p).split(path.sep).join('/');
const sha = data => crypto.createHash('sha256').update(data).digest('hex');
const p2 = n => String(n).padStart(2, '0');
const zaokr = (x, d) => Math.round(x * 10 ** d) / 10 ** d;
class Chyba extends Error {}
const fail = msg => { throw new Chyba(msg); };
function run(exe, a) {
  const r = spawnSync(exe, a, { maxBuffer: 1024 * 1024 * 1024 });
  if (r.error) fail(`${path.basename(exe)}: ${r.error.message}`);
  if (r.status !== 0) fail(`${path.basename(exe)} skončil s kódem ${r.status}: ${r.stderr.toString('utf8').slice(-400)}`);
  return r;
}

// --- Scénář a manifest -----------------------------------------------------------------
function nacti(kapitola) {
  const nn = p2(kapitola);
  const presDir = path.join(ROOT, `presentations/kapitola_${nn}`);
  const jmena = fs.readdirSync(presDir).filter(f => f.endsWith('_scenar_manifest.json'));
  if (jmena.length !== 1) fail(`ve složce ${rel(presDir)} čekám právě jeden *_scenar_manifest.json`);
  const manifestPath = path.join(presDir, jmena[0]);
  const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
  const scenar = fs.readFileSync(path.join(ROOT, manifest.script), 'utf8');
  if (sha(scenar) !== manifest.script_sha256) fail(`${manifest.script} neodpovídá otisku v manifestu`);
  const casti = scenar.split(/^(\[Snímek \d+: .*\])\n/m);
  if (casti[0] !== '') fail('scénář nezačíná značkou snímku');
  const snimky = [];
  for (let i = 1; i < casti.length; i += 2) {
    const [, cislo, titulek] = casti[i].match(/^\[Snímek (\d+): (.*)\]$/);
    snimky.push({ cislo: Number(cislo), titulek, text: casti[i + 1].trim() });
  }
  if (sha(casti.filter((_, i) => i % 2 === 0).join('')) !== manifest.synthesis_input_sha256) fail('vstup pro syntézu neodpovídá otisku v manifestu');
  if (manifest.slides.length !== snimky.length) fail(`manifest má ${manifest.slides.length} snímků, scénář ${snimky.length}`);
  snimky.forEach((s, i) => {
    if (manifest.slides[i].number !== s.cislo || manifest.slides[i].title !== s.titulek) fail(`snímek ${s.cislo} nesouhlasí s manifestem`);
    if (!s.text || /[\d[\]]/.test(s.text)) fail(`text snímku ${s.cislo} je prázdný nebo obsahuje číslici či značku`);
  });
  return { kapitola, nn, presDir, manifestPath, manifest, snimky, dir: path.join(ROOT, `audio/kapitola_${nn}`) };
}
const soubor = (k, s, ext) => path.join(k.dir, `slide_${p2(s.cislo)}.${ext}`);

// --- Vstupy ------------------------------------------------------------------------
function vstupy(k) {
  fs.mkdirSync(k.dir, { recursive: true });
  let zmen = 0;
  for (const s of k.snimky) {
    const f = soubor(k, s, 'txt');
    if (fs.existsSync(f) && fs.readFileSync(f, 'utf8') === s.text) continue;
    fs.writeFileSync(f, s.text);
    zmen += 1;
  }
  const znaku = k.snimky.reduce((a, s) => a + [...s.text].length, 0);
  const kreditu = k.snimky.reduce((a, s) => a + Math.ceil([...s.text].length / 50), 0);
  console.log(`Kapitola ${k.kapitola}: ${k.snimky.length} snímků, ${znaku} znaků, odhad ${kreditu} kreditů; zapsáno ${zmen} souborů do ${rel(k.dir)}.`);
}

// --- Rozbor zvuku ----------------------------------------------------------------------
// Slabiky češtiny přibližně (stejný odhad jako v prezentace-web-audio.cjs).
const SAMO = 'aáeéěiíoóuúůyý';
function slabiky(text) {
  let n = 0;
  for (const w of text.toLowerCase().match(/\p{L}+/gu) || []) {
    const v = w.replace(/ou|au|eu/g, 'a').match(new RegExp(`[${SAMO}]+`, 'g'));
    let s = v ? v.length : 0;
    s += (w.match(new RegExp(`[^${SAMO}][rl](?=[^${SAMO}]|$)`, 'g')) || []).length;
    if (new RegExp(`[^${SAMO}]m$`).test(w)) s += 1;
    n += Math.max(s, 1);
  }
  return n;
}
function rozbor(mp3, text) {
  const r = run(ffmpeg, ['-hide_banner', '-nostdin', '-v', 'error', '-i', mp3, '-vn', '-ac', '1', '-ar', String(RATE), '-f', 's16le', '-']);
  if (r.stderr.length) fail(`${rel(mp3)}: chyba dekódování: ${r.stderr.toString('utf8').slice(0, 300)}`);
  const x = new Int16Array(r.stdout.buffer.slice(r.stdout.byteOffset, r.stdout.byteOffset + (r.stdout.length & ~1)));
  const nf = Math.floor(x.length / HOP);
  const mluvi = new Uint8Array(nf);
  let max = 0, rada = 0, prebuzeno = 0;
  for (let f = 0; f < nf; f++) {
    let e = 0;
    for (let i = f * HOP; i < (f + 1) * HOP; i++) {
      const a = Math.abs(x[i]);
      e += a * a;
      if (a > max) max = a;
      rada = a >= 32767 ? rada + 1 : 0;
      if (rada === 4) prebuzeno += 1;
    }
    mluvi[f] = 10 * Math.log10(e / HOP / 32768 ** 2 + 1e-12) > SIL ? 1 : 0;
  }
  for (let f = 0; f < nf;) {                          // záblesky kratší než 30 ms nejsou řeč
    if (!mluvi[f]) { f++; continue; }
    let e = f; while (e < nf && mluvi[e]) e++;
    if (e - f < 3) mluvi.fill(0, f, e);
    f = e;
  }
  const od = mluvi.indexOf(1), po = mluvi.lastIndexOf(1) + 1;
  if (od < 0) fail(`${rel(mp3)}: v nahrávce není řeč`);
  const pauzy = [];
  let znelo = 0;
  for (let f = od, t = 0; f < po; f++) {
    if (!mluvi[f]) { t += 1; continue; }
    if (t / FPS >= 2) pauzy.push({ cas: zaokr((f - t) / FPS, 1), delka: zaokr(t / FPS, 1) });
    t = 0;
    znelo += 1;
  }
  const eb = spawnSync(ffmpeg, ['-hide_banner', '-nostdin', '-i', mp3, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], { encoding: 'utf8' });
  const lufs = Number((eb.stderr.match(/I:\s+(-?[\d.]+) LUFS/) || [])[1]);
  if (!Number.isFinite(lufs)) fail(`${rel(mp3)}: nepodařilo se změřit hlasitost`);
  return { x, delka: x.length / RATE, od, po, tichoNaKonci: (nf - po) / FPS, pauzy, prebuzeno, spicka: 20 * Math.log10(Math.max(max, 1) / 32768), lufs, tempo: znelo / FPS / slabiky(text) };
}
const median = a => [...a].sort((p, q) => p - q)[Math.floor(a.length / 2)];

// --- Kontrola snímků ------------------------------------------------------------------------
function kontrola(k, vypis = true) {
  const chyby = [], upozorneni = [];
  const zaznamPath = path.join(k.dir, 'zaznam.json');
  const zaznam = fs.existsSync(zaznamPath) ? JSON.parse(fs.readFileSync(zaznamPath, 'utf8')) : { snimky: {} };
  const data = new Map();
  for (const s of k.snimky) {
    const z = zaznam.snimky[s.cislo], mp3 = soubor(k, s, 'mp3'), txt = soubor(k, s, 'txt');
    if (!fs.existsSync(txt) || fs.readFileSync(txt, 'utf8') !== s.text) chyby.push(`snímek ${s.cislo}: slide_${p2(s.cislo)}.txt chybí nebo se liší od scénáře`);
    if (!fs.existsSync(mp3) || !z) { chyby.push(`snímek ${s.cislo}: chybí nahrávka nebo její záznam`); continue; }
    if (z.text_sha256 !== sha(s.text)) chyby.push(`snímek ${s.cislo}: nahrávka patří k jinému znění textu`);
    if (z.mp3_sha256 !== sha(fs.readFileSync(mp3))) chyby.push(`snímek ${s.cislo}: MP3 neodpovídá záznamu`);
    for (const [klic, hodnota] of Object.entries(NASTAVENI)) if (z.nastaveni[klic] !== hodnota) chyby.push(`snímek ${s.cislo}: nastavení ${klic} je ${z.nastaveni[klic]}`);
    const st = JSON.parse(run(ffprobe, ['-v', 'error', '-show_entries', 'stream=channels,sample_rate,codec_name', '-of', 'json', mp3]).stdout).streams[0];
    if (st.codec_name !== 'mp3' || st.channels !== 1 || Number(st.sample_rate) !== RATE) chyby.push(`snímek ${s.cislo}: neočekávaný formát ${st.codec_name}, kanálů ${st.channels}, ${st.sample_rate} Hz`);
    try { data.set(s.cislo, rozbor(mp3, s.text)); } catch (e) { if (!(e instanceof Chyba)) throw e; chyby.push(e.message); }
  }
  const hodnoty = [...data.values()];
  if (hodnoty.length) {
    const tempo = median(hodnoty.map(r => r.tempo)), lufs = median(hodnoty.map(r => r.lufs));
    for (const [cislo, r] of data) {
      const u = [];
      const pomer = r.tempo / tempo;
      if (pomer < 0.8 || pomer > 1.25) u.push(`tempo ${zaokr(pomer, 2)}× mediánu`);
      if (r.od / FPS > 1.5) u.push(`řeč začíná až po ${zaokr(r.od / FPS, 1)} s`);
      if (r.tichoNaKonci < 0.03) u.push('nahrávka končí bez doznění');
      if (r.tichoNaKonci > 3) u.push(`ticho na konci ${zaokr(r.tichoNaKonci, 1)} s`);
      for (const p of r.pauzy) u.push(`pauza ${p.delka} s v čase ${p.cas} s`);
      if (r.prebuzeno) u.push(`přebuzení na ${r.prebuzeno} místech`);
      if (Math.abs(r.lufs - lufs) > 3) u.push(`hlasitost ${r.lufs} LUFS (medián ${lufs})`);
      if (u.length) upozorneni.push(`snímek ${cislo}: ${u.join(', ')}`);
    }
    if (vypis) {
      const minut = hodnoty.reduce((a, r) => a + r.delka, 0) / 60;
      const kreditu = Object.values(zaznam.snimky).reduce((a, z) => a + (z.kredity || 0), 0);
      console.log(`Kapitola ${k.kapitola}: ${hodnoty.length} z ${k.snimky.length} snímků, ${minut.toFixed(1)} min, ${kreditu} kreditů; hlasitost ${Math.min(...hodnoty.map(r => r.lufs))} až ${Math.max(...hodnoty.map(r => r.lufs))} LUFS, nejvyšší špička ${zaokr(Math.max(...hodnoty.map(r => r.spicka)), 1)} dB.`);
    }
  }
  if (vypis) {
    for (const u of upozorneni) console.log(`  k poslechu – ${u}`);
    for (const c of chyby) console.log(`  CHYBA – ${c}`);
    console.log(chyby.length ? `  Chyb: ${chyby.length}.` : '  Bez chyb. Výslovnost ověří jen poslech.');
  }
  return { chyby, upozorneni, data, zaznam };
}

// --- Sloučení -----------------------------------------------------------------------------
function sloucit(k) {
  const { chyby, data, zaznam } = kontrola(k, false);
  if (chyby.length) fail(`kapitolu ${k.kapitola} nelze sloučit:\n  ${chyby.join('\n  ')}`);
  const FADE = 220, pred = Math.round(PRED * RATE), za = Math.round(ZA * RATE);
  const kusy = [], starty = [], zesileni = [], omezeno = [];
  let pos = 0;
  for (const s of k.snimky) {
    const r = data.get(s.cislo);
    let db = HLASITOST - r.lufs;
    if (r.spicka + db > SPICKA) { db = SPICKA - r.spicka; omezeno.push(s.cislo); }
    const g = 10 ** (db / 20);
    // Ponechá se skutečný okraj nahrávky nejvýš PRED a ZA; co chybí, doplní ticho.
    const a = Math.max(0, r.od * HOP - pred), b = Math.min(r.x.length, r.po * HOP + za);
    const y = new Int16Array(pred + (r.po - r.od) * HOP + za);
    const posun = pred - (r.od * HOP - a);
    for (let i = a; i < b; i++) {
      const okraj = Math.min(1, (i - a) / FADE, (b - 1 - i) / FADE);
      y[posun + i - a] = Math.max(-32768, Math.min(32767, Math.round(r.x[i] * g * okraj)));
    }
    starty.push(pos);
    zesileni.push(zaokr(db, 2));
    kusy.push(Buffer.from(y.buffer));
    pos += y.length;
  }
  const delka = pos / RATE;
  const tmpDir = path.join(ROOT, 'tmp/prezentace-audio');
  fs.mkdirSync(tmpDir, { recursive: true });
  const pcm = path.join(tmpDir, `kapitola_${k.nn}_snimky.pcm`), meta = path.join(tmpDir, `kapitola_${k.nn}_snimky.ffmeta`);
  fs.writeFileSync(pcm, Buffer.concat(kusy));
  const esc = v => String(v).replace(/([=;#\\\n])/g, '\\$1');
  const ms = n => Math.round(n / RATE * 1000);
  const radky = [';FFMETADATA1', `title=${esc(`Kapitola ${k.kapitola} – ${k.snimky[0].titulek}`)}`, `artist=${esc(HLAS_NAZEV)}`, 'album=Základy statistiky pro psychology'];
  k.snimky.forEach((s, i) => radky.push('', '[CHAPTER]', 'TIMEBASE=1/1000', `START=${ms(starty[i])}`, `END=${ms(i + 1 < starty.length ? starty[i + 1] : pos)}`, `title=${esc(`Snímek ${s.cislo}: ${s.titulek}`)}`));
  fs.writeFileSync(meta, radky.join('\n') + '\n');
  const zaklad = path.basename(k.manifest.script).replace(/_scenar\.txt$/, '');
  const cil = path.join(k.presDir, `${zaklad}_${HLAS}_${tok}k.mp3`), tmpMp3 = path.join(tmpDir, path.basename(cil));
  run(ffmpeg, ['-hide_banner', '-nostdin', '-y', '-f', 's16le', '-ar', String(RATE), '-ac', '1', '-i', pcm, '-i', meta,
    '-map', '0:a', '-map_metadata', '1', '-map_chapters', '1', '-c:a', 'libmp3lame', '-b:a', `${tok}k`, '-id3v2_version', '3', tmpMp3]);

  // Kontrola výsledku před nahrazením cílového souboru.
  const q = JSON.parse(run(ffprobe, ['-v', 'error', '-show_entries', 'format=duration,bit_rate:stream=channels,sample_rate', '-show_chapters', '-of', 'json', tmpMp3]).stdout);
  const dur = Number(q.format.duration);
  if (Math.abs(dur - delka) > 0.1) fail(`délka zakódované nahrávky ${dur} s se liší od sestavené (${delka} s)`);
  if (q.streams[0].channels !== 1) fail('výsledek není mono');
  if (q.chapters.length !== k.snimky.length) fail(`výsledek má ${q.chapters.length} značek kapitol místo ${k.snimky.length}`);
  q.chapters.forEach((c, i) => { if (Math.abs(Number(c.start_time) - starty[i] / RATE) > 0.01) fail(`značka ${i + 1} má jiný čas, než odpovídá sestavení`); });
  const dek = run(ffmpeg, ['-hide_banner', '-nostdin', '-v', 'error', '-i', tmpMp3, '-f', 'null', '-']);
  if (dek.stderr.length) fail(`výsledek nelze bez chyb dekódovat: ${dek.stderr.toString('utf8').slice(0, 300)}`);
  fs.copyFileSync(tmpMp3, cil);
  fs.rmSync(pcm);

  // Manifest: údaje o nahrávce staršího scénáře zůstávají v previous_audio.
  const m = k.manifest, bajty = fs.readFileSync(cil), dnes = new Date().toISOString().slice(0, 10);
  if (m.audio && !m.audio.raw_slides && !m.previous_audio) m.previous_audio = m.audio;
  const z = k.snimky.map(s => zaznam.snimky[s.cislo]);
  m.intended_synthesis = { status: 'synthesized', note: 'Nahrávka odpovídá tomuto scénáři; údaje jsou v audio a web_audio.' };
  m.audio = {
    status: 'recording_of_current_script',
    date: dnes,
    provider: 'Creative Claw',
    ...NASTAVENI,
    voice: HLAS_NAZEV,
    script_sha256: m.script_sha256,
    synthesis_input_sha256: m.synthesis_input_sha256,
    raw_slides: `audio/kapitola_${k.nn}/slide_NN.mp3 (místní, mimo Git)`,
    credits_used: z.reduce((a, s) => a + s.kredity, 0),
    slides: k.snimky.map((s, i) => ({ slide: s.cislo, duration_seconds: zaokr(data.get(s.cislo).delka, 2), gain_db: zesileni[i], credits: z[i].kredity, sha256: z[i].mp3_sha256 })),
    assembly: `Každý snímek je samostatná syntéza. Dekódované snímky spojeny v pořadí, stálé zesílení na ${HLASITOST} LUFS (špička nejvýš ${SPICKA} dB), pauza mezi snímky ${zaokr(PRED + ZA, 1)} s, jedno kódování (scripts/prezentace-audio-snimky.cjs).`,
    listening_performed: false,
    path: rel(cil),
    sha256: sha(bajty),
    duration_seconds: dur,
    chapter_starts: k.snimky.map((s, i) => ({ slide: s.cislo, title: s.titulek, start_seconds: zaokr(starty[i] / RATE, 2) })),
  };
  m.web_audio = {
    url: RELEASE + path.basename(cil),
    path: rel(cil),
    sha256: sha(bajty),
    bytes: bajty.length,
    bitrate: Number(q.format.bit_rate),
    channels: 1,
    sample_rate: Number(q.streams[0].sample_rate),
    duration_seconds: dur,
    embedded_chapters: q.chapters.length,
    chapter_starts: m.audio.chapter_starts.map(({ slide, start_seconds }) => ({ slide, start_seconds })),
    date: dnes,
  };
  // Omezení platná před syntézou nahradí stav nahrávky; po poslechu ho upravte ručně.
  const NAHRAVKA = 'Nahrávka prošla jen technickou kontrolou (úplnost, shoda odeslaného textu, délky, pauzy a hlasitost); výslovnost poslechem ověřena není.';
  m.limitations = [...(m.limitations || []).filter(l => l !== NAHRAVKA && !/syntéza.*neproběhly|^Časy snímků .*vzniknou až/.test(l)), NAHRAVKA];
  fs.writeFileSync(k.manifestPath, JSON.stringify(m, null, 2) + '\n');
  console.log(`${rel(cil)}: ${tok} kb/s, ${(dur / 60).toFixed(1)} min, ${zaokr(bajty.length / 1e6, 1)} MB, ${q.chapters.length} značek kapitol, zesílení ${Math.min(...zesileni)} až ${Math.max(...zesileni)} dB.`);
  if (omezeno.length) console.log(`  Zesílení omezila špička u snímků ${omezeno.join(', ')}; zůstanou tišší než ostatní.`);
}

let kod = 0;
for (const n of kapitoly) {
  try {
    const k = nacti(n);
    if (rezim[0] === '--vstupy') vstupy(k);
    else if (rezim[0] === '--kontrola') { if (kontrola(k).chyby.length) kod = 1; }
    else sloucit(k);
  } catch (e) {
    if (!(e instanceof Chyba)) throw e;
    console.error(`Chyba (kapitola ${n}): ${e.message}`);
    kod = 1;
  }
}
process.exitCode = kod;
