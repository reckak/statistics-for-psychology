/* Statistical symbols in the charts of interactive visualizations and applications (R89).
   Symbols in SVG labels are set in the browser's math font, i.e. the font of the book's
   MathML equations on the same device; the rest of a label keeps the chart font.
   - Latin symbols are marked in OJS code with window.vizSym("n") (math italic); a subscript
     of letters or digits with window.vizSub("s"), e.g. `${sym("r")}${sub(sym("s"))}`.
   - Greek letters, √ and sub/superscript digits (₀, ², …) right after a symbol are set
     upright in the math font automatically, without any marking.
   The marks are private-use characters a reader cannot type, so labels taken from inputs
   are never marked. In the HTML texts of a .viz block (legends, notes, tables, controls)
   symbols become inline MathML, which looks like the book's equations and reads well in
   screen readers: a short symbol in <i> (<i>n</i>, <i>s<sub>D</sub></i>, also with a
   following <sub>/<sup> or ₀) becomes <mi> (math italic), a Greek letter an upright <mi>,
   a marked symbol likewise. Words in <i>, select options, code and form fields stay as
   they are. A MutationObserver processes every .viz block, also after each redraw; marks
   are removed from <title> and aria attributes, which stay plain text. */
(() => {
  'use strict';
  const OPEN = '\uE000', CLOSE = '\uE001', SUB_OPEN = '\uE002', SUB_CLOSE = '\uE003';
  window.vizSym = s => OPEN + s + CLOSE;
  window.vizSub = s => SUB_OPEN + s + SUB_CLOSE;
  const MARKS = /[\uE000-\uE003]/g, HAS_MARK = /[\uE000-\uE003]/;
  const SVG_NS = 'http://www.w3.org/2000/svg';
  const FONT = 'math, "Cambria Math", "STIX Two Math", "Latin Modern Math", serif';
  const GREEK = 'Α-Ωα-ω√';
  const SCRIPT = '₀-₉²³';
  // Marked symbol | subscript | Greek letter or √ with directly following sub/superscript digits.
  const TOKEN = new RegExp(`\uE000([^\uE001]*)\uE001|\uE002([^\uE003]*)\uE003|[${GREEK}][${SCRIPT}]*`, 'g');
  const TRAILING = new RegExp(`^[${SCRIPT}]+`);

  const italic = s => Array.from(s, ch => {
    const c = ch.codePointAt(0);
    if (c === 0x68) return '\u210E';
    if (c >= 0x61 && c <= 0x7A) return String.fromCodePoint(0x1D44E + c - 0x61);
    if (c >= 0x41 && c <= 0x5A) return String.fromCodePoint(0x1D434 + c - 0x41);
    return ch;
  }).join('');
  // Content of a subscript: marked letters italic, the rest (digits, upright letters) as is.
  const inner = s => s.replace(new RegExp(`\uE000([^\uE001]*)\uE001`, 'g'), (m, x) => italic(x));

  // Splits a string into runs {text, math, sub}; inSvg also recognises Greek letters.
  function runs(text, inSvg) {
    const out = []; let last = 0;
    const push = (t, math = false, sub = false) => { if (t) out.push({t, math, sub}); };
    for (const m of text.matchAll(TOKEN)) {
      if (m[1] === undefined && m[2] === undefined && !inSvg) continue;
      push(text.slice(last, m.index));
      last = m.index + m[0].length;
      if (m[1] !== undefined) {
        push(italic(m[1]), true);
        const tail = text.slice(last).match(TRAILING);   // e.g. a marked symbol followed by ₀ or ²
        if (tail) { push(tail[0], true); last += tail[0].length; }
      } else if (m[2] !== undefined) push(inner(m[2]), true, true);
      else push(m[0], true);
    }
    push(text.slice(last));
    return out;
  }

  // --- HTML: inline MathML ---------------------------------------------------------------
  const MATH_NS = 'http://www.w3.org/1998/Math/MathML';
  const SKIP_HTML = 'svg, math, option, select, textarea, input, script, style, title, pre, code, .cell-code';
  const SYMBOL_I = /^[A-Za-zŷ]{1,2}$/;   // <i> holding a symbol, not a word
  const SCRIPT_START = new RegExp(`^[${SCRIPT}]+`);
  const mEl = (tag, text, attrs) => {
    const e = document.createElementNS(MATH_NS, tag);
    if (text != null) e.textContent = text;
    for (const [k, v] of Object.entries(attrs || {})) e.setAttribute(k, v);
    return e;
  };
  const mrow = (...kids) => { const r = mEl('mrow'); kids.forEach(k => r.appendChild(k)); return r; };
  const wrap = (tag, base, script) => { const e = mEl(tag); e.appendChild(base); e.appendChild(script); return e; };
  // Latin letters as <mi> (italic); several letters as several <mi>, like $SD$ in an equation.
  const letters = s => s.length === 1 ? mEl('mi', s) : mrow(...Array.from(s, ch => mEl('mi', ch)));
  // Content of an HTML <sub>/<sup> typeset as in the equations: numbers <mn>, one- or
  // two-letter Latin indices italic <mi> (s_D, y_i, t_p), Greek letters upright <mi>,
  // longer words upright <mtext> (rozdíl, ref), other characters operators <mo>.
  const SCRIPT_TOKEN = /\d+(?:,\d+)?|[Α-Ωα-ω]|[A-Za-zÀ-ž]+|\S/g;
  const SPACED_OP = /^[=<>≤≥+−×±]$/;   // operators that bring their own spacing
  function scriptTokens(text, kids) {
    let prev = null;
    for (const m of text.matchAll(SCRIPT_TOKEN)) {
      const t = m[0];
      // A space in the HTML text between tokens (e.g. "0,9995 (v = 4)") stays visible.
      if (kids.length && m.index > 0 && /\s/.test(text[m.index - 1]) && !SPACED_OP.test(t) && !(prev && SPACED_OP.test(prev)))
        kids.push(mEl('mspace', null, {width: '0.3em'}));
      prev = t;
      if (/^\d/.test(t)) kids.push(mEl('mn', t));
      else if (/^[Α-Ωα-ω]$/.test(t)) kids.push(mEl('mi', t, {mathvariant: 'normal'}));
      else if (/^[A-Za-z]{1,2}$/.test(t)) kids.push(letters(t));
      else if (/^[A-Za-zÀ-ž]+$/.test(t)) kids.push(mEl('mtext', t));
      else kids.push(mEl('mo', t));
    }
  }
  function scriptContent(el) {
    const kids = [];
    el.childNodes.forEach(c => {
      if (c.nodeType === Node.TEXT_NODE) scriptTokens(c.data, kids);
      else if (c.nodeType === Node.ELEMENT_NODE && c.tagName === 'I' && SYMBOL_I.test(c.textContent)) kids.push(letters(c.textContent));
      else scriptTokens(c.textContent || '', kids);
    });
    if (!kids.length) kids.push(mEl('mtext', ''));
    return kids.length === 1 ? kids[0] : mrow(...kids);
  }
  // A <sub>/<sup> element or sub/superscript digits right after a symbol belong to it.
  function withScripts(node, next) {
    if (next && next.nodeType === Node.ELEMENT_NODE && (next.tagName === 'SUB' || next.tagName === 'SUP')) {
      node = wrap(next.tagName === 'SUB' ? 'msub' : 'msup', node, scriptContent(next));
      next.remove();
    } else if (next && next.nodeType === Node.TEXT_NODE) {
      const m = next.data.match(SCRIPT_START);
      if (m) { node = mrow(node, mEl('mn', m[0])); next.data = next.data.slice(m[0].length); }
    }
    return node;
  }
  const mathOf = node => { const m = mEl('math', null, {class: 'viz-math'}); m.appendChild(node); return m; };

  function convertItalic(i) {
    if (i.closest(SKIP_HTML)) return;
    const own = [...i.childNodes].filter(n => n.nodeType === Node.TEXT_NODE).map(n => n.data).join('');
    const subs = [...i.children];
    if (!SYMBOL_I.test(own) || subs.some(c => c.tagName !== 'SUB' && c.tagName !== 'SUP') || subs.length > 1) return;
    let node = letters(own);
    if (subs.length) node = wrap(subs[0].tagName === 'SUB' ? 'msub' : 'msup', node, scriptContent(subs[0]));
    node = withScripts(node, i.nextSibling);
    i.replaceWith(mathOf(node));
  }

  // Greek letters (upright <mi>) and marked symbols in an HTML text node.
  function convertHtmlText(t) {
    const parent = t.parentElement;
    if (!parent || parent.closest(SKIP_HTML) || parent.closest('.viz-math')) return;
    if (!HAS_MARK.test(t.data) && !new RegExp(`[${GREEK}]`).test(t.data)) return;
    const frag = document.createDocumentFragment(), text = t.data;
    let last = 0, lastNode = null;
    for (const m of text.matchAll(TOKEN)) {
      if (m.index > last) frag.appendChild(document.createTextNode(text.slice(last, m.index)));
      let node;
      if (m[1] !== undefined) node = letters(m[1]);
      else if (m[2] !== undefined) node = mEl('mtext', m[2].replace(MARKS, ''));
      else {
        const head = m[0][0] === '√' ? mEl('mo', '√') : mEl('mi', m[0][0], {mathvariant: 'normal'});
        node = m[0].length > 1 ? mrow(head, mEl('mn', m[0].slice(1))) : head;
      }
      last = m.index + m[0].length;
      lastNode = mathOf(node);
      frag.appendChild(lastNode);
    }
    if (!lastNode) { t.data = text.replace(MARKS, ''); return; }
    if (last < text.length) frag.appendChild(document.createTextNode(text.slice(last)));
    else if (t.nextSibling && t.nextSibling.nodeType === Node.ELEMENT_NODE && /^SU[BP]$/.test(t.nextSibling.tagName)) {
      // μ<sub>1</sub>: the subscript belongs to the last symbol of the text node.
      const inner = lastNode.firstChild; lastNode.replaceChild(withScripts(inner.cloneNode(true), t.nextSibling), inner);
    }
    t.replaceWith(frag);
  }

  // --- SVG: math font tspans -------------------------------------------------------------
  function processText(node) {
    const parent = node.parentElement;
    if (!parent || parent.closest('.viz-math') || parent.closest('title, style, script')) return;
    if (!parent.closest('svg')) { convertHtmlText(node); return; }
    const text = node.data;
    if (!HAS_MARK.test(text) && !new RegExp(`[${GREEK}]`).test(text)) return;
    if (!parent.closest('text')) { node.data = text.replace(MARKS, ''); return; }
    const parts = runs(text, true);
    if (!parts.some(p => p.math)) { node.data = text.replace(MARKS, ''); return; }
    const frag = document.createDocumentFragment();
    for (const p of parts) {
      if (!p.math) { frag.appendChild(document.createTextNode(p.t)); continue; }
      const el = document.createElementNS(SVG_NS, 'tspan');
      el.setAttribute('class', 'viz-math');
      el.style.fontFamily = FONT;
      el.style.fontStyle = 'normal';   // the letters are already math italic; no synthetic slant on top
      if (p.sub) { el.setAttribute('baseline-shift', 'sub'); el.style.fontSize = '75%'; }
      el.textContent = p.t;
      frag.appendChild(el);
    }
    node.replaceWith(frag);
  }

  function clean(el) {
    for (const name of ['aria-label', 'aria-description']) {
      const v = el.getAttribute && el.getAttribute(name);
      if (v && HAS_MARK.test(v)) el.setAttribute(name, v.replace(MARKS, ''));
    }
  }

  function process(root) {
    if (root.nodeType === Node.TEXT_NODE) {
      if (root.parentElement && root.parentElement.closest('title')) root.data = root.data.replace(MARKS, '');
      else processText(root);
      return;
    }
    if (root.nodeType !== Node.ELEMENT_NODE) return;
    if (root.tagName === 'I') convertItalic(root);
    if (!root.isConnected) return;   // replaced by MathML
    root.querySelectorAll('i').forEach(convertItalic);
    clean(root);
    root.querySelectorAll('[aria-label], [aria-description]').forEach(clean);
    root.querySelectorAll('title').forEach(t => { if (HAS_MARK.test(t.textContent)) t.textContent = t.textContent.replace(MARKS, ''); });
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(processText);
  }

  const inViz = node => { const el = node.nodeType === Node.ELEMENT_NODE ? node : node.parentElement; return el && el.closest('.viz'); };
  const observer = new MutationObserver(records => {
    for (const r of records) {
      if (r.type === 'childList') r.addedNodes.forEach(n => { if (inViz(n)) process(n); });
      else if (r.type === 'characterData' && inViz(r.target)) process(r.target);
      else if (r.type === 'attributes' && inViz(r.target)) clean(r.target);
    }
  });
  const start = () => {
    document.querySelectorAll('.viz').forEach(process);
    observer.observe(document.body, {childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['aria-label', 'aria-description']});
  };
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
