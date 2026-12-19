/* Přehrávač stránek „Prezentace s výkladem“ (R96, docs/PREZENTACE_S_VYKLADEM.md).
   Stránku generuje scripts/prezentace-prehravac.cjs: kořen .prehravac (data-audio, data-delka,
   data-klic) obsahuje bloky .prez-snimek se snímkem a poznámkami; snímky se zvukem mají data-start
   (začátek výkladu v sekundách), snímky procvičování třídu .prez-bez-zvuku.
   Bez JavaScriptu zůstane čitelný sled snímků s poznámkami. Skript ukazuje jeden snímek, podle
   nahrávky přepíná snímek i poznámky a při přechodu na snímek posune nahrávku na jeho výklad.
   Pozice a rychlost se ukládají v localStorage. Událost „prez-zobraz“ vyslaná z bloku snímku
   (nebo odkaz #snimek-NN) zobrazí daný snímek beze změny nahrávky.
   Nahrávka je ve vydání na GitHubu; přesměrovaná podepsaná adresa po čase vyprší, proto se po chybě
   načtení zdroj nastaví znovu a přehrávání pokračuje na stejném místě. Některé prohlížeče (WebKit)
   při odmítnutém požadavku chybu nehlásí a nahrávka se jen zasekne; stejně se proto obnoví i
   přehrávání, jehož čas se 8 s nepohne. */
(() => {
  'use strict';
  // Rychlost přehrávání: číselné pole s krokem 0,01 (Page Up a Page Down po 0,1).
  const RYCHLOST = { min: 0.75, max: 2, krok: 0.01, velkyKrok: 0.1 };
  const naKrok = r => Math.round(r / RYCHLOST.krok) / Math.round(1 / RYCHLOST.krok);
  const fmtRychlost = r => naKrok(r).toFixed(2).replace('.', ',');
  const fmt = s => {
    s = Math.max(0, Math.floor(s || 0));
    const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sec = String(s % 60).padStart(2, '0');
    return h ? `${h}:${String(m).padStart(2, '0')}:${sec}` : `${m}:${sec}`;
  };
  const casSlovy = s => {
    s = Math.max(0, Math.floor(s || 0));
    const m = Math.floor(s / 60), sec = s % 60;
    return `${m} min ${sec} s`;
  };
  const el = (tag, attrs = {}, text) => {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
    if (text !== undefined) e.textContent = text;
    return e;
  };
  const ikona = d => `<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="${d}" fill="currentColor"/></svg>`;
  const IKONY = {
    play: ikona('M4 2.5v11l9-5.5z'),
    pause: ikona('M3.5 2.5h3v11h-3zM9.5 2.5h3v11h-3z'),
    prev: ikona('M3 2.5h2v11H3zM14 2.5v11L6 8z'),
    next: ikona('M11 2.5h2v11h-2zM2 2.5v11L10 8z'),
    back: ikona('M8 3V1L4 4l4 3V5a4 4 0 1 1-4 4H2a6 6 0 1 0 6-6z'),
    fwd: ikona('M8 3V1l4 3-4 3V5a4 4 0 1 0 4 4h2a6 6 0 1 1-6-6z'),
    vlevo: ikona('M10.5 1.5 12 3 7 8l5 5-1.5 1.5L4 8z'),
    vpravo: ikona('M5.5 1.5 4 3l5 5-5 5 1.5 1.5L12 8z'),
    nahoru: ikona('M8 4.5 14 11.5H2z'),
    dolu: ikona('M8 11.5 2 4.5h12z'),
  };

  function init(root) {
    const url = root.dataset.audio;
    const delka = Number(root.dataset.delka) || 0;
    const klic = `prehravac:${root.dataset.klic || root.id}`;
    const snimky = [...root.querySelectorAll(':scope > .prez-snimek')];
    if (!url || !snimky.length) return;
    const info = snimky.map((s, i) => ({
      el: s, i, cislo: Number(s.dataset.snimek), titulek: s.dataset.titulek || '',
      start: s.dataset.start !== undefined ? Number(s.dataset.start) : null,
    }));
    const seZvukem = info.filter(s => s.start !== null);
    const prvniProcvicovani = info.find(s => s.start === null && s.i > seZvukem[seZvukem.length - 1].i);

    // --- Ovládání ------------------------------------------------------------------
    const audio = el('audio', { preload: 'none' });
    audio.src = url;
    const panel = el('div', { class: 'prez-ovladani', role: 'group', 'aria-label': 'Ovládání prezentace' });
    const tlacitko = (ikonaHtml, popis, cls) => {
      const b = el('button', { type: 'button', class: cls || '', title: popis, 'aria-label': popis });
      b.innerHTML = ikonaHtml;
      return b;
    };
    const bPrev = tlacitko(IKONY.prev, 'Předchozí snímek');
    const bBack = tlacitko(IKONY.back, 'O 10 sekund zpět');
    const bPlay = tlacitko(IKONY.play, 'Přehrát výklad', 'prez-play');
    const bFwd = tlacitko(IKONY.fwd, 'O 10 sekund vpřed');
    const bNext = tlacitko(IKONY.next, 'Další snímek');
    const cas = el('span', { class: 'prez-cas', 'aria-hidden': 'true' }, `0:00 / ${fmt(delka)}`);
    const osa = el('div', { class: 'prez-osa' });
    const posuvnik = el('input', { type: 'range', min: '0', max: String(Math.floor(delka)), step: '1', value: '0', 'aria-label': 'Pozice v nahrávce' });
    const znacky = el('div', { class: 'prez-znacky', 'aria-hidden': 'true' });
    for (const s of seZvukem.slice(1)) {
      const z = el('span');
      z.style.left = `${(100 * s.start / delka).toFixed(3)}%`;
      znacky.append(z);
    }
    osa.append(znacky, posuvnik);
    // Textové pole místo type="number": WebKit s anglickým rozhraním v něm desetinnou čárku zahodí
    // (z „1,25“ je 125) a mobilní prohlížeče u něj neukazují šipky. Krokují proto vlastní tlačítka.
    const rychlost = el('input', { type: 'text', inputmode: 'decimal', autocomplete: 'off', spellcheck: 'false', role: 'spinbutton', 'aria-label': 'Rychlost přehrávání', 'aria-valuemin': String(RYCHLOST.min), 'aria-valuemax': String(RYCHLOST.max), title: `Rychlost od ${fmtRychlost(RYCHLOST.min)} do ${fmtRychlost(RYCHLOST.max)}` });
    const krokovac = (d, ikonaHtml, popis) => {
      const b = tlacitko(ikonaHtml, popis);
      b.tabIndex = -1; // na klávesnici krokují šipky v poli
      let odklad = null, opakovani = null, opakovalo = false;
      const konec = () => {
        clearTimeout(odklad);
        clearInterval(opakovani);
        if (opakovalo) ulozit();
      };
      b.addEventListener('pointerdown', e => {
        if (e.button !== 0) return;
        e.preventDefault(); // fokus zůstane, kde byl
        konec();
        opakovalo = false;
        odklad = setTimeout(() => {
          opakovalo = true;
          opakovani = setInterval(() => {
            zmenRychlost(d * RYCHLOST.krok);
            // Na mezi se tlačítko vypne a „pointerup“ ani „click“ už nemusí přijít.
            if (b.disabled) { konec(); opakovalo = false; }
          }, 60);
        }, 400);
      });
      for (const u of ['pointerup', 'pointerleave', 'pointercancel']) b.addEventListener(u, konec);
      b.addEventListener('click', () => {
        // Po podržení tlačítka už se krokovalo opakovaně.
        if (!opakovalo) zmenRychlost(d * RYCHLOST.krok);
        opakovalo = false;
        ulozit();
      });
      return b;
    };
    const bRychleji = krokovac(1, IKONY.nahoru, 'Zrychlit o 0,01');
    const bPomaleji = krokovac(-1, IKONY.dolu, 'Zpomalit o 0,01');
    const rychlostPole = el('span', { class: 'prez-cislo' });
    rychlostPole.append(rychlost, bRychleji, bPomaleji);
    const rychlostSkupina = el('div', { class: 'prez-pole prez-rychlost' });
    rychlostSkupina.append(el('span', { 'aria-hidden': 'true' }, 'Rychlost'), rychlostPole, el('span', { 'aria-hidden': 'true' }, '×'));
    const pouzijRychlost = r => {
      rychlost.setAttribute('aria-valuenow', String(r));
      rychlost.setAttribute('aria-valuetext', `${fmtRychlost(r)}×`);
      bRychleji.disabled = r >= RYCHLOST.max;
      bPomaleji.disabled = r <= RYCHLOST.min;
      // load() při obnově zdroje vrací rychlost na výchozí, proto se nastavuje i ta.
      audio.defaultPlaybackRate = audio.playbackRate = r;
    };
    const nastavRychlost = r => {
      r = Math.min(RYCHLOST.max, Math.max(RYCHLOST.min, naKrok(r)));
      rychlost.value = fmtRychlost(r);
      pouzijRychlost(r);
    };
    const zmenRychlost = d => nastavRychlost(audio.playbackRate + d);
    // Zapsaná rychlost (s čárkou i tečkou), nebo NaN.
    const zapsanaRychlost = () => {
      const t = rychlost.value.trim().replace(/\s*[×x]$/, '').replace(',', '.');
      return /^(\d+\.?\d*|\.\d+)$/.test(t) ? Number(t) : NaN;
    };
    nastavRychlost(1);
    const osnova = el('select', { 'aria-label': 'Přejít na snímek' });
    const skupiny = [
      [el('optgroup', { label: 'Výklad se zvukem' }), info.filter(s => s.start !== null)],
      [el('optgroup', { label: 'Procvičování (bez zvuku)' }), info.filter(s => s.start === null)],
    ];
    for (const [g, list] of skupiny) {
      if (!list.length) continue;
      for (const s of list) g.append(el('option', { value: String(s.i) }, `${s.cislo}. ${s.titulek}`));
      osnova.append(g);
    }
    const osnovaLabel = el('label', { class: 'prez-pole prez-osnova' });
    osnovaLabel.append(el('span', {}, 'Snímek'), osnova);
    const stav = el('p', { class: 'prez-stav', 'aria-live': 'polite' });
    const varovani = el('p', { class: 'prez-varovani', role: 'alert' });
    varovani.hidden = true;
    const radek1 = el('div', { class: 'prez-radek' });
    radek1.append(bPrev, bBack, bPlay, bFwd, bNext, cas, osa);
    const radek2 = el('div', { class: 'prez-radek' });
    radek2.append(osnovaLabel, rychlostSkupina);
    panel.append(radek1, radek2, varovani, stav, audio);
    root.prepend(panel);
    root.classList.add('prez-aktivni');
    root.tabIndex = -1;

    // --- Stav ------------------------------------------------------------------------
    let aktualni = null;
    let cekajiciCas = null;   // pozice, na kterou se má nahrávka posunout po načtení
    let cilPosunu = null;     // cíl posledního posunu, dokud se nedokončí (seeked)
    let nasPosun = false;     // právě začíná posun spuštěný přehrávačem (ne ovládáním systému)
    let posledniCas = 0;
    let maHrat = false;       // posledním pokynem bylo přehrávání; na rozdíl od události „pause“ platí hned
    let obnoveni = 0;
    let posledniObnoveni = 0;
    let tazeni = false;

    const ulozit = () => {
      try { localStorage.setItem(klic, JSON.stringify({ t: posledniCas, s: aktualni ? aktualni.cislo : 1, r: audio.playbackRate })); } catch (e) { /* soukromý režim */ }
    };
    const nacist = () => { try { return JSON.parse(localStorage.getItem(klic) || 'null'); } catch (e) { return null; } };

    function zobraz(s, { oznamit = false } = {}) {
      if (!s) return;
      if (aktualni !== s) {
        for (const x of info) {
          const on = x === s;
          x.el.hidden = !on;
          x.el.classList.toggle('prez-aktualni', on);
        }
        aktualni = s;
        osnova.value = String(s.i);
        bPrev.disabled = s.i === 0;
        bNext.disabled = s.i === info.length - 1;
        const poz = s.el.querySelector('.prez-poznamky');
        if (poz) poz.scrollTop = 0;
        // Obrázek dalšího snímku načteme dopředu, aby přechod nečekal na síť.
        const dalsi = info[s.i + 1] && info[s.i + 1].el.querySelector('img');
        if (dalsi) dalsi.loading = 'eager';
      }
      if (oznamit) stav.textContent = `Snímek ${s.cislo} z ${info[info.length - 1].cislo}: ${s.titulek}${s.start === null ? ' (bez zvukového výkladu)' : ''}`;
    }
    const snimekProCas = t => {
      let k = seZvukem[0];
      for (const s of seZvukem) if (s.start <= t + 0.05) k = s;
      return k;
    };
    function nastavCas(t) {
      t = Math.min(Math.max(0, t), Math.max(0, delka - 0.5));
      posledniCas = t;
      cilPosunu = t;
      if (audio.readyState >= 1) { nasPosun = true; audio.currentTime = t; }
      else cekajiciCas = t;
      aktualizujCas(t);
    }
    function aktualizujCas(t) {
      if (!tazeni) posuvnik.value = String(Math.floor(t));
      cas.textContent = `${fmt(t)} / ${fmt(delka)}`;
      const s = snimekProCas(t);
      posuvnik.setAttribute('aria-valuetext', `${casSlovy(t)} z ${casSlovy(delka)}, snímek ${s.cislo}`);
    }
    function prehraj() {
      if (cekajiciCas === null && audio.readyState < 1 && posledniCas > 0) cekajiciCas = posledniCas;
      // Na snímku procvičování pokračuje výklad tam, kde skončil.
      if (aktualni && aktualni.start === null) zobraz(snimekProCas(posledniCas), { oznamit: true });
      maHrat = true;
      const p = audio.play();
      if (p && p.catch) p.catch(() => { /* chybu řeší posluchač „error“ */ });
    }
    function pozastav() {
      maHrat = false;
      audio.pause();
    }
    function jdiNa(s) {
      if (!s) return;
      zobraz(s, { oznamit: true });
      if (s.start !== null) nastavCas(s.start);
      else if (!audio.paused) pozastav();
      ulozit();
    }
    const krok = d => jdiNa(info[aktualni.i + d]);
    const posun = d => {
      const t = (audio.readyState >= 1 ? audio.currentTime : posledniCas) + d;
      nastavCas(t);
      zobraz(snimekProCas(posledniCas));
    };

    // --- Události nahrávky ---------------------------------------------------------------
    audio.addEventListener('loadedmetadata', () => {
      if (cekajiciCas !== null) {
        // I tento posun se hlídá (overPosun): prohlížeč ho může po obnově zdroje tiše vynechat
        // a nahrávka by hrála od začátku.
        cilPosunu = Number.isFinite(audio.duration) ? Math.min(cekajiciCas, audio.duration) : cekajiciCas;
        cekajiciCas = null;
        nasPosun = true;
        audio.currentTime = cilPosunu;
      }
      // Časy snímků platí jen pro nahrávku, pro kterou byla stránka vytvořena. Jiná verze téhož souboru
      // ve vydání (např. nahraná před obnovou stránky nebo po ní) by snímky přepínala jinde než výklad.
      const d = audio.duration;
      const jina = Number.isFinite(d) && delka > 0 && Math.abs(d - delka) > 2;
      varovani.hidden = !jina;
      varovani.textContent = jina ? `Nahrávka má jinou délku (${fmt(d)}), než pro jakou je stránka připravena (${fmt(delka)}). Snímky se proto nemusí přepínat současně s výkladem; zkuste stránku později znovu načíst.` : '';
    });
    // WebKit při odmítnutém požadavku (vypršená adresa) posun někdy tiše zruší a hraje dál ze staré
    // pozice. Skončí-li posun jinde než v cíli, obnovíme zdroj a posuneme se znovu (obnov() použije cíl).
    const overPosun = () => {
      if (cilPosunu === null || audio.seeking) return false;
      if (Math.abs(audio.currentTime - cilPosunu) > 1.5) { obnov(); return true; }
      cilPosunu = null;
      return false;
    };
    audio.addEventListener('seeked', overPosun);
    // Posun zvenčí (ovládání systému, klávesy médií) se nehlídá: jeho cíl je platný sám o sobě.
    audio.addEventListener('seeking', () => {
      if (!nasPosun && cilPosunu !== null && Math.abs(audio.currentTime - cilPosunu) > 1.5) cilPosunu = null;
      nasPosun = false;
    });
    audio.addEventListener('timeupdate', () => {
      // Během posunu (i zaseknutého) platí jeho cíl; hlášený čas může být ještě starý.
      if (audio.seeking || cekajiciCas !== null || overPosun()) return;
      posledniCas = audio.currentTime;
      if (hlidac && Math.abs(posledniCas - hlidacCas) > 0.5) zrusHlidace();
      aktualizujCas(posledniCas);
      // Během poslechu (nebo po posunu nahrávky) se snímek řídí časem; ručně zvolený snímek
      // procvičování při pozastavené nahrávce zůstává.
      if (!audio.paused || audio.seeking || (aktualni && aktualni.start !== null)) zobraz(snimekProCas(posledniCas));
    });
    audio.addEventListener('play', () => {
      if (!audio.paused) maHrat = true;
      bPlay.innerHTML = IKONY.pause; bPlay.setAttribute('aria-label', 'Pozastavit výklad'); bPlay.title = 'Pozastavit výklad';
      root.classList.add('prez-hraje');
      stav.textContent = '';
    });
    const ukazPozastaveni = () => {
      maHrat = false;
      bPlay.innerHTML = IKONY.play; bPlay.setAttribute('aria-label', 'Přehrát výklad'); bPlay.title = 'Přehrát výklad';
      root.classList.remove('prez-hraje');
      ulozit();
    };
    audio.addEventListener('pause', ukazPozastaveni);
    audio.addEventListener('ended', () => {
      zobraz(seZvukem[seZvukem.length - 1]);
      stav.textContent = 'Zvukový výklad skončil.';
      if (prvniProcvicovani) {
        const b = el('button', { type: 'button', class: 'prez-pokracovat' }, 'Pokračovat procvičováním');
        b.addEventListener('click', () => jdiNa(prvniProcvicovani));
        stav.append(' ', b);
      }
    });
    // Vypršená podepsaná adresa nebo výpadek sítě: zdroj nastavíme znovu (GitHub vydá novou adresu)
    // a vrátíme se na poslední pozici. Opakujeme nejvýš třikrát během minuty.
    function obnov() {
      zrusHlidace();
      const ted = Date.now();
      if (ted - posledniObnoveni > 60000) obnoveni = 0;
      if (obnoveni >= 3) {
        cilPosunu = null;
        stav.textContent = 'Nahrávku se nepodařilo načíst. Zkontrolujte připojení a zkuste to znovu, případně si ji stáhněte odkazem nad přehrávačem.';
        return;
      }
      // Pozastavená nahrávka se po obnově nesmí sama rozběhnout, ani když událost „pause“ ještě nenastala.
      // Při chybě (audio.error) ale nahrávku pozastavuje sám Chromium; tehdy rozhoduje jen poslední pokyn.
      const hralo = maHrat && (!audio.paused || !!audio.error);
      obnoveni += 1;
      posledniObnoveni = ted;
      cekajiciCas = cilPosunu !== null ? cilPosunu : posledniCas;
      cilPosunu = null;
      audio.src = url;
      audio.load();
      if (hralo) prehraj();
      else ukazPozastaveni(); // load() zruší událost „pause“, která ještě nenastala
    }
    let hlidac = null;
    let hlidacCas = 0;
    function zrusHlidace() { clearTimeout(hlidac); hlidac = null; }
    function hlidej() {
      if (hlidac || audio.paused) return;
      hlidacCas = audio.currentTime;
      hlidac = setTimeout(() => {
        hlidac = null;
        if (!audio.paused && Math.abs(audio.currentTime - hlidacCas) < 0.25) obnov();
      }, 8000);
    }
    audio.addEventListener('error', obnov);
    audio.addEventListener('waiting', hlidej);
    audio.addEventListener('stalled', hlidej);
    audio.addEventListener('playing', zrusHlidace);
    audio.addEventListener('pause', zrusHlidace);

    // --- Ovládací prvky ------------------------------------------------------------------
    bPlay.addEventListener('click', () => (audio.paused ? prehraj() : pozastav()));
    bPrev.addEventListener('click', () => krok(-1));
    bNext.addEventListener('click', () => krok(1));
    // Pruh se šipkami pod snímkem (hlavně pro procvičování a prohlížení bez zvuku); snímek
    // nezakrývá. Stejně jako tlačítka nahoře posune nahrávku na výklad cílového snímku a nemění,
    // zda hraje; snímek procvičování nahrávku pozastaví, protože k němu výklad není.
    const posledni = info[info.length - 1].cislo;
    for (const s of info) {
      const obraz = s.el.querySelector('.prez-obraz');
      if (!obraz) continue;
      const pruh = el('div', { class: 'prez-navigace' });
      const sipka = (d, ikonaHtml, popis) => {
        const b = tlacitko(ikonaHtml, popis, `prez-sipka prez-sipka-${d < 0 ? 'vlevo' : 'vpravo'}`);
        if (info[s.i + d]) b.addEventListener('click', () => krok(d));
        else b.disabled = true;
        return b;
      };
      // Číslo snímku a pod ním ukazatel postupu prezentací (podíl snímků od začátku).
      const stred = el('div', { class: 'prez-navigace-stred' });
      const postup = el('div', { class: 'prez-postup', role: 'progressbar', 'aria-label': 'Postup prezentací', 'aria-valuemin': '1', 'aria-valuemax': String(posledni), 'aria-valuenow': String(s.cislo), 'aria-valuetext': `snímek ${s.cislo} z ${posledni}` });
      const vypln = el('span');
      vypln.style.width = `${(100 * s.cislo / posledni).toFixed(2)}%`;
      postup.append(vypln);
      stred.append(el('span', { class: 'prez-navigace-cislo' }, `Snímek ${s.cislo} z ${posledni}`), postup);
      pruh.append(sipka(-1, IKONY.vlevo, 'Předchozí snímek'), stred, sipka(1, IKONY.vpravo, 'Další snímek'));
      obraz.append(pruh);
    }
    bBack.addEventListener('click', () => posun(-10));
    bFwd.addEventListener('click', () => posun(10));
    osnova.addEventListener('change', () => jdiNa(info[Number(osnova.value)]));
    // Platná hodnota se použije už při psaní; po potvrzení (Enter, opuštění pole) se zápis upraví na
    // dvě desetinná místa a povolené rozmezí, nečitelný zápis se vrátí na platnou rychlost.
    rychlost.addEventListener('input', () => {
      const r = zapsanaRychlost();
      if (r >= RYCHLOST.min && r <= RYCHLOST.max) pouzijRychlost(naKrok(r));
    });
    rychlost.addEventListener('change', () => {
      const r = zapsanaRychlost();
      nastavRychlost(Number.isNaN(r) ? audio.playbackRate : r);
      ulozit();
    });
    rychlost.addEventListener('keydown', e => {
      const d = { ArrowUp: RYCHLOST.krok, ArrowDown: -RYCHLOST.krok, PageUp: RYCHLOST.velkyKrok, PageDown: -RYCHLOST.velkyKrok }[e.key];
      if (!d || e.altKey || e.ctrlKey || e.metaKey) return;
      e.preventDefault();
      zmenRychlost(d);
      ulozit();
    });
    posuvnik.addEventListener('input', () => {
      tazeni = true;
      const t = Number(posuvnik.value);
      cas.textContent = `${fmt(t)} / ${fmt(delka)}`;
      zobraz(snimekProCas(t));
    });
    posuvnik.addEventListener('change', () => {
      tazeni = false;
      nastavCas(Number(posuvnik.value));
      zobraz(snimekProCas(posledniCas), { oznamit: true });
      ulozit();
    });
    // Klávesy platí v přehrávači a také tehdy, když není zaměřen žádný prvek stránky.
    document.addEventListener('keydown', e => {
      if (e.altKey || e.ctrlKey || e.metaKey || e.defaultPrevented) return;
      const t = e.target;
      if (!(t === document.body || t === document.documentElement || root.contains(t))) return;
      const pole = t.closest('select, input, textarea');
      if (e.key === ' ' && !pole && !t.closest('button, a, summary, [data-bs-toggle]')) {
        e.preventDefault();
        if (audio.paused) prehraj(); else pozastav();
      } else if ((e.key === 'ArrowLeft' || e.key === 'ArrowRight') && !pole) {
        e.preventDefault();
        krok(e.key === 'ArrowLeft' ? -1 : 1);
      }
    });
    root.addEventListener('prez-zobraz', e => {
      const s = info.find(x => x.el === e.target || x.el.contains(e.target));
      if (s) zobraz(s, { oznamit: true });
    });
    const zHashe = () => {
      const m = location.hash.match(/^#(?:nadpis-)?snimek-(\d+)$/);
      if (!m) return false;
      const s = info.find(x => x.cislo === Number(m[1]));
      if (!s) return false;
      jdiNa(s);
      return true;
    };
    window.addEventListener('hashchange', zHashe);
    window.addEventListener('pagehide', ulozit);
    setInterval(() => { if (!audio.paused) ulozit(); }, 5000);

    // --- Výchozí stav --------------------------------------------------------------------
    const ulozeno = nacist();
    if (ulozeno && Number.isFinite(ulozeno.r) && ulozeno.r >= RYCHLOST.min && ulozeno.r <= RYCHLOST.max) nastavRychlost(ulozeno.r);
    if (!zHashe()) {
      const s = ulozeno && info.find(x => x.cislo === ulozeno.s);
      if (s && ulozeno.t > 0) {
        posledniCas = Math.min(ulozeno.t, delka);
        cekajiciCas = posledniCas;
        aktualizujCas(posledniCas);
        zobraz(s);
        stav.textContent = `Pokračujete tam, kde jste skončili: snímek ${s.cislo}, ${fmt(posledniCas)}.`;
      } else zobraz(s || info[0]);
    }
    root.prehravac = { audio, zobraz: n => zobraz(info.find(x => x.cislo === n)), jdiNa: n => jdiNa(info.find(x => x.cislo === n)) };
  }

  document.querySelectorAll('.prehravac').forEach(init);
})();
