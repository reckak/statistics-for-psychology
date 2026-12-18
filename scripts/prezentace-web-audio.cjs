#!/usr/bin/env node
/* Webová verze nahrávky pro stránku „Prezentace s výkladem“ (R96, docs/PREZENTACE_S_VYKLADEM.md).

   Použití:  node scripts/prezentace-web-audio.cjs --kapitola 10 --tok 96 [--vynechat "věta"]... [--ukazky]

   Z originální nahrávky (manifest audio.path, ověřený SHA-256) vytvoří mono MP3 s daným datovým
   tokem, ze které jsou vystřižená oznámení snímků („Snímek dvacet tři.“). Na webu se snímky
   přepínají samy, oznámení jsou tam nadbytečná; originál k samostatnému poslechu je zachovává.
   Volba --vynechat odstraní i celé věty, které na prvním snímku hned za oznámením vysvětlují
   práci s čísly snímků (text musí přesně odpovídat scénáři; lze ji zadat opakovaně).

   Postup: originál se dekóduje do PCM v tmp/prezentace-audio/. Řeč a pauzy se určí z hlasitosti
   po 10 ms (řeč nad −55 dBFS, pauza aspoň 0,25 s). Oznámení je první úsek řeči za pauzou před
   začátkem snímku podle manifestu (audio.chapter_starts; ten bývá o desetiny sekundy posunutý); vynechané věty jsou následující úseky, jejichž délka
   nejlépe odpovídá textu. Délka každého vystřiženého úseku se porovná s očekávanou délkou podle
   počtu slabik a tempa řeči daného snímku; při nesouladu skript skončí chybou. Střih vede tichem
   (pod −70 dBFS) 30 ms před nástupem řeči, takže zůstane pauza před oznámením a výklad snímku
   začne hned za ní. Časy snímků ve webové verzi se přepočtou a vloží jako značky kapitol.

   Výstup: presentations/kapitola_NN/<originál>_<tok>k.mp3 (necommituje se, nahrává se do vydání)
   a v manifestu web_audio včetně chapter_starts a seznamu vystřižených úseků. S --ukazky vznikne
   tmp/prezentace-audio/kapitola_NN_prechody.mp3 se všemi místy střihu za sebou k poslechové kontrole.
   Cesty k nástrojům: proměnné FFMPEG a FFPROBE (jinak ffmpeg a ffprobe z PATH, případně ffmpeg
   ze stejné složky jako FFPROBE). */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { execFileSync } = require('node:child_process');

const ROOT = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const arg = name => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : undefined; };
const kapitola = Number(arg('--kapitola'));
const tok = Number(arg('--tok'));
const vynechat = args.flatMap((a, i) => (a === '--vynechat' ? [args[i + 1]] : []));
if (!Number.isInteger(kapitola) || kapitola < 1 || !Number.isInteger(tok) || tok < 32) {
  console.error('Použití: node scripts/prezentace-web-audio.cjs --kapitola NN --tok 96 [--vynechat "věta"]... [--ukazky]');
  process.exit(2);
}
const nn = String(kapitola).padStart(2, '0');
const rel = p => path.relative(ROOT, p).split(path.sep).join('/');
const fail = msg => { console.error(`Chyba: ${msg}`); process.exit(1); };
const RELEASE = 'https://github.com/reckak/statistics-for-psychology/releases/download/prezentace-audio/';
const sha = file => crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
const ffprobe = process.env.FFPROBE || 'ffprobe';
const ffmpeg = process.env.FFMPEG || (process.env.FFPROBE ? path.join(path.dirname(process.env.FFPROBE), path.basename(process.env.FFPROBE).replace(/ffprobe/i, 'ffmpeg')) : 'ffmpeg');
const run = (exe, a) => execFileSync(exe, a, { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024, stdio: ['ignore', 'pipe', 'pipe'] });

// --- Vstupy ----------------------------------------------------------------------------
const presDir = path.join(ROOT, `presentations/kapitola_${nn}`);
const manifestName = fs.readdirSync(presDir).filter(f => f.endsWith('_scenar_manifest.json'));
if (manifestName.length !== 1) fail(`ve složce ${rel(presDir)} čekám právě jeden *_scenar_manifest.json`);
const manifestPath = path.join(presDir, manifestName[0]);
const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
const audio = manifest.audio;
if (audio && audio.raw_slides) fail('nahrávka je po snímcích bez oznámení; použijte scripts/prezentace-audio-snimky.cjs --sloucit');
if (!audio || !audio.path || !Array.isArray(audio.chapter_starts)) fail('manifest nemá audio.path a audio.chapter_starts');
const zdroj = path.join(ROOT, audio.path);
if (!fs.existsSync(zdroj)) fail(`chybí originální nahrávka ${audio.path}`);
if (audio.sha256 && sha(zdroj) !== audio.sha256) fail(`${audio.path} neodpovídá SHA-256 v manifestu`);
const scenar = fs.readFileSync(path.join(ROOT, manifest.script), 'utf8').replace(/\r\n/g, '\n');
const slidy = new Map((manifest.slides || []).map(s => [s.number, s]));
const starts = audio.chapter_starts;

// --- Dekódování a hlasitost po 10 ms ----------------------------------------------------------
const RATE = 44100, HOP = 441, FPS = RATE / HOP;
const SIL = -55, FLOOR = -70;                    // řeč nad SIL, ticho pro střih pod FLOOR (dBFS)
const PAUZA = 25, PAUZA_PRED = 12, OKRAJ = 3;     // po 10 ms: pauza mezi větami 0,25 s, před oznámením 0,12 s, okraj 30 ms
const MIN_PRECHOD = 0.6, MIN_UVOD = 0.3;         // nejkratší pauza na přechodu snímků a na začátku nahrávky (s)
const tmpDir = path.join(ROOT, 'tmp/prezentace-audio');
fs.mkdirSync(tmpDir, { recursive: true });
const pcmPath = path.join(tmpDir, `kapitola_${nn}.pcm`);
run(ffmpeg, ['-hide_banner', '-nostdin', '-y', '-i', zdroj, '-vn', '-ac', '1', '-ar', String(RATE), '-f', 's16le', pcmPath]);
const buf = fs.readFileSync(pcmPath);
const x = new Int16Array(buf.buffer, buf.byteOffset, buf.length / 2);
const nf = Math.floor(x.length / HOP);
const db = new Float64Array(nf);
for (let f = 0; f < nf; f++) {
  let s = 0;
  for (let i = f * HOP, e = i + HOP; i < e; i++) s += x[i] * x[i];
  db[f] = 10 * Math.log10(s / HOP / 32768 / 32768 + 1e-12);
}
// Maska řeči bez záblesků kratších než 30 ms (cvaknutí na spojích částí syntézy).
const mluvi = new Uint8Array(nf);
for (let f = 0; f < nf; f++) mluvi[f] = db[f] > SIL ? 1 : 0;
for (let f = 0; f < nf;) {
  if (!mluvi[f]) { f++; continue; }
  let e = f; while (e < nf && mluvi[e]) e++;
  if (e - f < 3) mluvi.fill(0, f, e);
  f = e;
}
const delkaOrig = x.length / RATE;
if (Math.abs(delkaOrig - (audio.sum_parts_seconds || audio.duration_seconds)) > 0.2) fail(`délka dekódovaného originálu ${delkaOrig} s neodpovídá manifestu`);

// Úseky řeči v rozmezí snímků [f0, f1): souvislé snímky nad SIL, mezery kratší než PAUZA se slučují.
function useky(f0, f1) {
  const out = [];
  let cur = null, ticho = 0;
  for (let f = Math.max(0, f0); f < Math.min(nf, f1); f++) {
    if (mluvi[f]) {
      if (cur && ticho < PAUZA) cur.b = f + 1;
      else { cur = { a: f, b: f + 1 }; out.push(cur); }
      ticho = 0;
    } else ticho += 1;
  }
  return out;
}
// Slabiky češtiny přibližně: skupiny samohlásek (ou, au, eu jako jedna) a slabikotvorné r, l, m.
const SAMO = 'aáeéěiíoóuúůyý';
function slabiky(text) {
  let n = 0;
  for (const w of text.toLowerCase().match(/\p{L}+/gu) || []) {
    const v = w.replace(/ou|au|eu/g, 'a').match(new RegExp(`[${SAMO}]+`, 'g'));
    let k = v ? v.length : 0;
    k += (w.match(new RegExp(`[^${SAMO}][rl](?=[^${SAMO}]|$)`, 'g')) || []).length;
    if (new RegExp(`[^${SAMO}]m$`).test(w)) k += 1;   // sedm, osm
    n += Math.max(k, 1);
  }
  return n;
}
const casS = f => Math.round(f / FPS * 1000) / 1000;
// Skutečný nástup řeči: od prvního snímku nad SIL zpět, dokud hlasitost neklesne pod FLOOR.
const nastup = (f, dolni) => { while (f > dolni && db[f - 1] > FLOOR) f--; return f; };

// --- Vyhledání oznámení a vynechaných vět ---------------------------------------------------------
// 1. Pro každý snímek: nástup oznámení, úseky řeči do dalšího snímku a tempo řeči (znějící čas na slabiku).
const kandidati = starts.map((c, k) => {
  const s = slidy.get(c.slide);
  if (!s || !s.announcement) fail(`manifest nemá text oznámení snímku ${c.slide}`);
  const text = scenar.slice(s.start_character, s.end_character).trim();
  if (!text.startsWith(s.announcement)) fail(`text snímku ${c.slide} ve scénáři nezačíná oznámením „${s.announcement}“`);
  const konec = k + 1 < starts.length ? Math.round(starts[k + 1].start_seconds * FPS) : nf;
  // Časy v manifestu pocházejí z časování slov a mohou být o desetiny sekundy posunuté (i doprostřed
  // oznámení). Nástup oznámení proto leží za nejbližší pauzou (aspoň PAUZA_PRED) před tímto časem.
  let f = Math.min(Math.round(c.start_seconds * FPS), nf - 1), tichych = 0;
  while (f > 0 && tichych < PAUZA_PRED) { tichych = mluvi[f] ? 0 : tichych + 1; f--; }
  const f0 = f > 0 ? f + tichych : 0;
  let predchozi = f0 - 1;   // poslední snímek předchozí řeči
  while (predchozi >= 0 && !mluvi[predchozi]) predchozi--;
  const seg = useky(f0, konec);
  if (seg.length < 2) fail(`snímek ${c.slide}: nenalezeny úseky řeči`);
  if (seg[0].a / FPS < c.start_seconds - 0.6 || seg[0].a / FPS > c.start_seconds + 0.4) fail(`snímek ${c.slide}: řeč nezačíná u času podle manifestu (${c.start_seconds} s)`);
  const tempo = seg.reduce((a, u) => a + (u.b - u.a), 0) / FPS / slabiky(text);
  const vety = [s.announcement];
  if (k === 0 && vynechat.length) {
    if (!text.slice(s.announcement.length).trim().startsWith(vynechat.join(' '))) fail(`věty k vynechání nenásledují na snímku ${c.slide} hned za oznámením (podle scénáře)`);
    vety.push(...vynechat);
  }
  return { c, s, f0, predchozi, seg, tempo, vety, cekam: slabiky(s.announcement) * tempo };
});
// Oznámení čte hlas pomaleji než výklad; měřítkem je medián poměru délky oznámení k odhadu z tempa.
const median = (a => a[Math.floor(a.length / 2)])(kandidati.map(k => (k.seg[0].b - k.seg[0].a) / FPS / k.cekam).sort((a, b) => a - b));

// 2. Oznámení, za kterým hlas skoro nezastavil, splývá s výkladem v jeden úsek. Ten rozdělíme
//    v pauze aspoň 0,1 s, po které délka oznámení nejlépe odpovídá odhadu.
const strihy = [];
const zaznamy = [];
for (const kd of kandidati) {
  const { c, f0, predchozi, tempo } = kd;
  const seg = kd.seg.map(u => ({ ...u }));
  const cil = kd.cekam * median;
  if ((seg[0].b - seg[0].a) / FPS > 1.5 * cil) {
    let best = null;
    for (let f = seg[0].a + 1, t0 = -1; f < seg[0].b; f++) {
      if (!mluvi[f]) { if (t0 < 0) t0 = f; continue; }
      if (t0 >= 0 && f - t0 >= 10) {
        const d = Math.abs((t0 - seg[0].a) / FPS - cil);
        if (!best || d < best.d) best = { d, konec: t0, dalsi: f };
      }
      t0 = -1;
    }
    if (best) seg.splice(0, 1, { a: seg[0].a, b: best.konec }, { a: best.dalsi, b: seg[0].b });
  }
  let i = 0;
  const casti = [];
  for (const veta of kd.vety) {
    const oznameni = veta === kd.s.announcement;
    const cekam = oznameni ? cil : slabiky(veta) * tempo;
    // Oznámení je jeden úsek; větu tvoří tolik úseků, aby délka co nejlépe odpovídala textu.
    let pocet = 1;
    if (!oznameni) {
      let chyba = Infinity;
      for (let j = 1; i + j < seg.length && j <= 6; j++) {
        const d = Math.abs((seg[i + j - 1].b - seg[i].a) / FPS - cekam);
        if (d < chyba) { chyba = d; pocet = j; }
      }
    }
    const a = seg[i].a, b = seg[i + pocet - 1].b;
    casti.push({ veta, delka: (b - a) / FPS, cekam, pomer: (b - a) / FPS / cekam });
    i += pocet;
  }
  if (i >= seg.length) fail(`snímek ${c.slide}: za vystřiženým textem nenásleduje výklad`);
  const pauza = (seg[i].a - seg[i - 1].b) / FPS;
  // Střih vede tichem: začíná OKRAJ před nástupem oznámení (posunutý dřív, pokud tam ještě doznívá
  // předchozí řeč nebo je cvaknutí) a končí před nástupem výkladu tak, aby pauza na přechodu měla
  // aspoň MIN_PRECHOD (na začátku nahrávky MIN_UVOD); chybějící část se vezme z pauzy za oznámením.
  const oRef = nastup(seg[0].a, Math.max(0, predchozi + 1));
  let cutA = Math.max(0, oRef - OKRAJ);
  while (cutA > predchozi + 1 && cutA > 0 && db[cutA - 1] > FLOOR) cutA--;
  if (cutA > 0 && db[cutA - 1] > FLOOR) fail(`snímek ${c.slide}: před oznámením není ticho pro střih`);
  const cRef = nastup(seg[i].a, seg[i - 1].b + 1);
  const ponechano = predchozi >= 0 ? (cutA - predchozi - 1) / FPS : cutA / FPS;
  const doplnit = Math.max(OKRAJ, Math.ceil(((predchozi >= 0 ? MIN_PRECHOD : MIN_UVOD) - ponechano) * FPS));
  let cutB = Math.max(cRef - doplnit, seg[i - 1].b + OKRAJ);
  while (cutB < cRef - 1 && db[cutB] > FLOOR) cutB++;
  if (cutB >= cRef || db[cutB] > FLOOR) fail(`snímek ${c.slide}: mezi vystřiženým textem a výkladem chybí ticho pro střih`);
  strihy.push({ slide: c.slide, a: cutA * HOP, b: cutB * HOP });
  zaznamy.push({ slide: c.slide, casti, pauza, prechod: ponechano + (cRef - cutB) / FPS, od: casS(cutA), do: casS(cutB) });
}

// Kontrola délek: oznámení proti odhadu z tempa a mediánu, vynechané věty proti tempu snímku.
const podezrele = [];
for (const z of zaznamy) {
  for (const p of z.casti) if (p.pomer < 0.7 || p.pomer > 1.4) podezrele.push(`snímek ${z.slide} „${p.veta}“: ${p.delka.toFixed(2)} s, čekáno ${p.cekam.toFixed(2)} s`);
  if (z.pauza < 0.1) podezrele.push(`snímek ${z.slide}: pauza za vystřiženým textem jen ${z.pauza.toFixed(2)} s`);
}
const prechody = zaznamy.map(z => z.prechod).sort((a, b) => a - b);
const pomery = zaznamy.map(z => z.casti[0].pomer).sort((a, b) => a - b);
console.log(`Oznámení: délka ${median.toFixed(2)}× odhadu z tempa výkladu; po přepočtu poměr ${pomery[0].toFixed(2)}–${pomery[pomery.length - 1].toFixed(2)}.`);
console.log(`Pauza na přechodu snímků po střihu: ${prechody[0].toFixed(2)}–${prechody[prechody.length - 1].toFixed(2)} s (medián ${prechody[Math.floor(prechody.length / 2)].toFixed(2)} s).`);
if (process.env.LADENI) for (const z of zaznamy) console.log(z.slide, z.od, z.do, z.pauza.toFixed(2), z.prechod.toFixed(2), z.casti.map(p => `${p.delka.toFixed(2)}/${p.cekam.toFixed(2)}`).join(' '));
if (podezrele.length) fail(`délky vystřižených úseků neodpovídají textu:\n  ${podezrele.join('\n  ')}`);

// --- Sestavení výstupu ---------------------------------------------------------------------
const FADE = 220;   // 5 ms
const kusy = [];
let pos = 0;
const casy = [];
for (const st of strihy) {
  kusy.push([pos, st.a]);
  casy.push(kusy.reduce((a, [p, q]) => a + (q - p), 0));
  pos = st.b;
}
kusy.push([pos, x.length]);
const celkem = kusy.reduce((a, [p, q]) => a + (q - p), 0);
const y = new Int16Array(celkem);
let w = 0;
for (const [p, q] of kusy) {
  const n = q - p;
  y.set(x.subarray(p, q), w);
  for (let i = 0; i < Math.min(FADE, n); i++) {
    y[w + i] = Math.round(y[w + i] * (i / FADE));
    y[w + n - 1 - i] = Math.round(y[w + n - 1 - i] * (i / FADE));
  }
  w += n;
}
const outPcm = path.join(tmpDir, `kapitola_${nn}_web.pcm`);
fs.writeFileSync(outPcm, Buffer.from(y.buffer));
const delkaWeb = celkem / RATE;

// Značky kapitol: názvy z originálu, časy z přepočtu.
const probe = JSON.parse(run(ffprobe, ['-v', 'error', '-show_chapters', '-show_entries', 'format_tags', '-of', 'json', zdroj]));
const kap = probe.chapters.slice().sort((a, b) => Number(a.start_time) - Number(b.start_time));
if (kap.length !== starts.length) fail(`originál má ${kap.length} značek kapitol, manifest ${starts.length} snímků`);
kap.forEach((ch, k) => { if (Math.abs(Number(ch.start_time) - starts[k].start_seconds) > 0.1) fail(`značka ${k + 1} v originálu (${ch.start_time} s) neodpovídá manifestu`); });
const esc = v => String(v).replace(/([=;#\\\n])/g, '\\$1');
const meta = [';FFMETADATA1'];
for (const [k, v] of Object.entries((probe.format && probe.format.tags) || {})) if (k !== 'encoder') meta.push(`${k}=${esc(v)}`);
const ms = s => Math.round(s / RATE * 1000);
kap.forEach((ch, k) => {
  meta.push('', '[CHAPTER]', 'TIMEBASE=1/1000', `START=${ms(casy[k])}`, `END=${k + 1 < casy.length ? ms(casy[k + 1]) : ms(celkem)}`, `title=${esc((ch.tags && ch.tags.title) || `Snímek ${starts[k].slide}`)}`);
});
const metaPath = path.join(tmpDir, `kapitola_${nn}_web.ffmeta`);
fs.writeFileSync(metaPath, meta.join('\n') + '\n');
const cil = path.join(presDir, `${path.basename(zdroj, '.mp3')}_${tok}k.mp3`);
const tmpMp3 = path.join(tmpDir, path.basename(cil));
run(ffmpeg, ['-hide_banner', '-nostdin', '-y', '-f', 's16le', '-ar', String(RATE), '-ac', '1', '-i', outPcm, '-i', metaPath,
  '-map', '0:a', '-map_metadata', '1', '-map_chapters', '1', '-c:a', 'libmp3lame', '-b:a', `${tok}k`, '-id3v2_version', '3', tmpMp3]);

// Kontrola výsledku před nahrazením cílového souboru.
const p2 = JSON.parse(run(ffprobe, ['-v', 'error', '-show_entries', 'format=duration,bit_rate:stream=channels,sample_rate', '-show_chapters', '-of', 'json', tmpMp3]));
const dur = Number(p2.format.duration);
if (Math.abs(dur - delkaWeb) > 0.1) fail(`délka zakódované nahrávky ${dur} s se liší od sestavené (${delkaWeb} s)`);
if (p2.chapters.length !== starts.length) fail(`výsledek má ${p2.chapters.length} značek kapitol místo ${starts.length}`);
if (p2.streams[0].channels !== 1) fail('výsledek není mono');
fs.copyFileSync(tmpMp3, cil);

const odstraneno = strihy.reduce((a, s) => a + (s.b - s.a), 0) / RATE;
if (Math.abs(delkaOrig - odstraneno - delkaWeb) > 0.01) fail('součet vystřižených úseků nesedí s délkou výsledku');
manifest.web_audio = {
  url: RELEASE + path.basename(cil),
  path: rel(cil),
  source: audio.path,
  source_sha256: sha(zdroj),
  sha256: sha(cil),
  bytes: fs.statSync(cil).size,
  bitrate: Number(p2.format.bit_rate),
  channels: p2.streams[0].channels,
  sample_rate: Number(p2.streams[0].sample_rate),
  duration_seconds: dur,
  embedded_chapters: p2.chapters.length,
  edit: 'Vystřižena oznámení snímků' + (vynechat.length ? ' a na prvním snímku věty o číslech snímků' : '') + ' (scripts/prezentace-web-audio.cjs); časy snímků přepočteny.',
  removed_seconds: Math.round(odstraneno * 100) / 100,
  removed: zaznamy.map(z => ({ slide: z.slide, text: z.casti.map(p => p.veta).join(' '), from_seconds: z.od, to_seconds: z.do })),
  chapter_starts: starts.map((c, k) => ({ slide: c.slide, start_seconds: Math.round(casy[k] / RATE * 100) / 100 })),
  date: new Date().toISOString().slice(0, 10),
};
fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 2) + '\n');
console.log(`${rel(cil)}: ${tok} kb/s, ${(dur / 60).toFixed(1)} min (vystřiženo ${odstraneno.toFixed(1)} s v ${strihy.length} úsecích), ${p2.chapters.length} značek kapitol.`);
console.log(`${rel(manifestPath)}: web_audio aktualizováno; stránku obnovte: node scripts/prezentace-prehravac.cjs --kapitola ${kapitola}`);

// --- Ukázky míst střihu k poslechu -------------------------------------------------------------
if (args.includes('--ukazky')) {
  const pred = 2.0 * RATE, po = 2.5 * RATE, mezera = new Int16Array(Math.round(0.7 * RATE));
  const casti = [];
  for (const t of casy) {
    casti.push(y.subarray(Math.max(0, t - pred), Math.min(celkem, t + po)), mezera);
  }
  const n = casti.reduce((a, c) => a + c.length, 0);
  const z = new Int16Array(n);
  let o = 0;
  for (const c of casti) { z.set(c, o); o += c.length; }
  const ukPcm = path.join(tmpDir, `kapitola_${nn}_prechody.pcm`);
  fs.writeFileSync(ukPcm, Buffer.from(z.buffer));
  const ukMp3 = path.join(tmpDir, `kapitola_${nn}_prechody.mp3`);
  run(ffmpeg, ['-hide_banner', '-nostdin', '-y', '-f', 's16le', '-ar', String(RATE), '-ac', '1', '-i', ukPcm, '-c:a', 'libmp3lame', '-b:a', '128k', ukMp3]);
  console.log(`Ukázky střihů: ${rel(ukMp3)} (${casy.length} míst, ${(n / RATE / 60).toFixed(1)} min).`);
}
