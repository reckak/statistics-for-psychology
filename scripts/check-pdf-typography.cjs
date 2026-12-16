// Independent conversion cases: decimal commas, separators and inline boundaries.
const assert = require('node:assert/strict');
const {spawnSync} = require('node:child_process');
const quarto = process.argv[2] || 'C:/Program Files/RStudio/resources/app/bin/quarto/bin/quarto.exe';
const source = String.raw`::: {.table-note}
*Poznámka.* Text pod tabulkou.
:::

$p=0{,}025; N(50,10); z_{0{,}975}; \frac{-1{,}25}{2{,}5}$

$z=-1{,}5; t\approx -2{,}064; 46-3{,}92$

$$x=49{,}92.$$

A **v** textu a *i jinak*; k [odkazu](https://example.org). $a$ je proměnná. Pro „řešení problému“ a ‚jiné‘. ` + '`a v kodu`' + `

Podíl 95 % v tabulce 2 × 2 a 1,5 × rozpětí.

### 1. Jaký střed hledáme

| Ročník | Meze |
|---|---|
| 1\. ročník | 1\. kvartil − 1,5 × rozpětí |
`;
const result = spawnSync(quarto, ['pandoc','--from=markdown','--to=typst','--lua-filter=scripts/pdf/typography.lua'], {input:source,encoding:'utf8'});
assert.equal(result.status,0,result.stderr);
assert(result.stdout.includes('#set text(size: 9pt)'), 'table notes match figure captions (9 pt)');
for (const value of ['0,025','0,975','−1,25','2,5','−1,5','−2,064','49,92.']) assert(result.stdout.includes(`upright("${value}")`),value);
assert(result.stdout.includes('46 - upright("3,92")'),'binary minus stays an operator');
// Pandoc in Quarto 1.9 spaces the tokens, in Quarto 1.10 not; both keep the separator.
assert(/N ?\\\( ?50 ?\\, ?10 ?\\\)/.test(result.stdout),'distribution separator');
assert(result.stdout.includes('A~#strong[v]~textu a~#emph[i~jinak]'),'inline boundaries');
assert(result.stdout.includes('k~#link'),'link boundary');
assert(result.stdout.includes('$a$ je'),'math variable is not a conjunction');
assert(result.stdout.includes('a v kodu'),'code unchanged');
// Czech quotes as escapes: Typst smart quotes would turn the closing “ into „.
assert(/Pro\s+\\u\{201E\}řešení\s+problému\\u\{201C\}\s+a~\\u\{201A\}jiné\\u\{2018\}/.test(result.stdout),'Czech quotes');
// A number keeps its percent sign and both sides of × between numbers; × before a word may break after.
assert(result.stdout.includes('95~%'),'number and percent sign');
assert(result.stdout.includes('2~×~2'),'product of two numbers');
assert(/1,5~× rozpětí/.test(result.stdout),'× before a word');
// A leading "1. " in a heading or table cell would become a Typst numbered list.
assert(/=== 1\\\. Jaký|\[1\\\. Jaký/.test(result.stdout),'heading number escaped');
assert(result.stdout.includes('[1\\. ročník]'),'table cell number escaped');
assert(result.stdout.includes('[1\\. kvartil'),'table cell number escaped');
console.log('PDF typography conversion: decimal literals, separator commas, emphasis, links, math, code, Czech quotes, bound numbers and escaped leading numbers passed.');
