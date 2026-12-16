<#
.SYNOPSIS
Render the PDF of the whole book: introduction, all chapters listed in _quarto.yml,
literature and the reference overviews. Runs only on explicit request; the HTML
build never calls it. The result is published as a GitHub release (docs/PROVOZ.md).
#>
[CmdletBinding()]
param(
    [string]$QuartoPath,
    [string]$RscriptPath
)
$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
. (Join-Path $PSScriptRoot 'pdf/common.ps1')
$quarto = Find-Executable $QuartoPath 'quarto' 'C:/Program Files/RStudio/resources/app/bin/quarto/bin/quarto.exe'
$rscript = Find-Executable $RscriptPath 'Rscript' 'C:/Program Files/R/R-4.5.1/bin/Rscript.exe'
# Chapters in the book's order; new chapters in _quarto.yml enter the PDF automatically.
$chapters = @([regex]::Matches([IO.File]::ReadAllText((Join-Path $repo '_quarto.yml')), 'quarto/kapitola_(\d\d)\.qmd') |
    ForEach-Object { [int]$_.Groups[1].Value })
if ($chapters.Count -eq 0) { throw 'No chapters found in _quarto.yml.' }
$build = Join-Path $repo 'tmp/pdf-book'
$output = Join-Path $repo 'output/pdf'
$target = Join-Path $output 'zaklady-statistiky-pro-psychology.pdf'
$utf8 = New-Object System.Text.UTF8Encoding($false)
$previousLocale = $env:LC_ALL

# Figures and tables that move to the next page (pdf-float in book-page.typ). A layout
# follows the given choices and reports those it calls for; the next round takes them
# over until they no longer change (about seven rounds of 15 s). Each choice depends on
# the earlier ones. A block that Typst placed on its own page instead of the next
# returns to the flow, and one whose choice has switched three times stays there.
# The typst binary is called directly: quarto typst prints the result to stderr.
function Complete-PdfFloats($Quarto, $TypPath, $Root) {
    $typst = Join-Path (Split-Path -Parent $Quarto) 'tools/x86_64/typst.exe'
    if (-not (Test-Path -LiteralPath $typst)) { throw "Typst not found next to Quarto: $typst" }
    $quartoShare = (& $Quarto --paths)[-1]
    $common = @('--root', $Root, '--package-path', "$quartoShare/formats/typst/packages",
        '--font-path', "$quartoShare/formats/typst/fonts")
    $ids = @([regex]::Matches([IO.File]::ReadAllText($TypPath), '#pdf-float\(id: "([^"]+)"') |
        ForEach-Object { $_.Groups[1].Value })
    $floats = @{}; $pinned = @{}; $switches = @{}
    for ($round = 1; $round -le 20; $round++) {
        $seed = ($ids | Where-Object { $floats[$_] }) -join ','
        # Without string literals: Windows PowerShell 5.1 drops quotes inside arguments.
        $reported = & $typst eval '(floated: query(<pdf-floated>).map(m => m.value), back: query(<pdf-float-back>).map(m => m.value))' --in $TypPath --input "pdf-floats=$seed" @common
        if ($LASTEXITCODE -ne 0) { throw 'Typst failed while placing figures; previous output preserved.' }
        $report = ConvertFrom-Json ($reported -join "`n")
        # A block placed on its own page, above the preceding text, returns to the flow.
        $back = @{}
        foreach ($id in $report.back) { if ($id) { $back[$id] = $true } }
        $want = @{}
        foreach ($id in $report.floated) {
            if ($id -and -not $pinned[$id] -and -not $back[$id]) { $want[$id] = $true }
        }
        $next = @{}; $changed = 0
        foreach ($id in $ids) {
            if ([bool]$want[$id] -ne [bool]$floats[$id]) {
                $changed++
                $switches[$id] = 1 + [int]$switches[$id]
                if ($switches[$id] -gt 2) { $pinned[$id] = $true; continue }
            }
            if ($want[$id]) { $next[$id] = $true }
        }
        $floats = $next
        if ($changed -eq 0) {
            # Kept beside the Typst file for checks (pdf-floats=...).
            [IO.File]::WriteAllText([IO.Path]::ChangeExtension($TypPath, '.floats.txt'), $seed)
            $pdf = [IO.Path]::ChangeExtension($TypPath, '.pdf')
            & $typst compile $TypPath $pdf --input "pdf-floats=$seed" @common
            if ($LASTEXITCODE -ne 0) { throw 'Final PDF compilation failed; previous output preserved.' }
            Write-Output ("PDF: {0} figures and tables moved to the next page after {1} rounds; {2} left in place: {3}" -f
                $floats.Count, $round, $pinned.Count, (($pinned.Keys | Sort-Object) -join ', '))
            return
        }
    }
    throw 'Figure placement did not settle within 20 rounds; previous output preserved.'
}

# Start from an empty helper folder; it is regenerated on every run.
if (Test-Path -LiteralPath $build) { Get-ChildItem -LiteralPath $build -Force | Remove-Item -Recurse -Force }
New-Item -ItemType Directory -Force -Path $build, "$build/quarto", "$build/assets", $output | Out-Null
Push-Location $repo
try {
    $env:LC_ALL = 'Czech_Czechia.utf8'
    foreach ($chapter in $chapters) {
        $number = '{0:00}' -f $chapter
        # The existing generators are the single source for the chapters' diagrams;
        # a chapter without figures has no generator.
        if (-not (Test-Path -LiteralPath "scripts/kapitola_$number.R")) { continue }
        & $rscript --vanilla -e "Sys.setlocale('LC_CTYPE', '.UTF-8'); source('scripts/kapitola_$number.R', encoding='UTF-8')"
        if ($LASTEXITCODE -ne 0) { throw "Figure generation failed for chapter $number." }
        Copy-Item -LiteralPath "assets/chapter-$number" -Destination "$build/assets" -Recurse -Force
    }
    Copy-Item -LiteralPath 'references.bib' -Destination $build -Force
    Copy-Item -LiteralPath 'styles/apa.csl' -Destination "$build/apa.csl" -Force
    foreach ($filter in 'scripts/pdf/book.lua', 'scripts/pdf/typography.lua', 'filters/table-style.lua') {
        Copy-Item -LiteralPath $filter -Destination $build -Force
    }
    # The title page states the date of the build, so a printed copy shows its version.
    $config = [IO.File]::ReadAllText((Join-Path $repo 'scripts/pdf/book.yml'))
    $config = $config.Replace('@DATE@', (Get-Date).ToString('d. M. yyyy'))
    [IO.File]::WriteAllText("$build/_quarto.yml", $config, $utf8)
    $layout = [IO.File]::ReadAllText((Join-Path $repo 'scripts/pdf/layout.typ')) +
        [IO.File]::ReadAllText((Join-Path $repo 'scripts/pdf/book-page.typ'))
    [IO.File]::WriteAllText("$build/layout.typ", $layout, $utf8)

    # Sentences that describe the web's controls or the whole book get PDF wording.
    $replacements = @{
        'index.qmd' = @{
            'a teprve potom otevřete **Ukázat řešení**.' = 'a teprve potom si přečtěte řešení na konci kapitoly.'
            # The PDF does not offer itself for download.
            "`n`nCelou učebnici si můžete stáhnout také jako [PDF](https://github.com/reckak/statistics-for-psychology/releases/download/ucebnice-pdf/zaklady-statistiky-pro-psychology.pdf), například k tisku nebo ke čtení bez připojení. Řešení cvičení jsou v něm na konci každé kapitoly. Interaktivní vizualizace a sešity s daty jsou jen na webu a odkazy z PDF vedou tam. Web průběžně doplňujeme; datum na titulní straně PDF ukazuje, ze kdy je stažená verze." = ''
        }
        'quarto/kapitola_03.qmd' = @{
            'Řešení otevírejte až po vlastním pokusu.' = 'Řešení na konci kapitoly čtěte až po vlastním pokusu.'
        }
        'quarto/kapitola_12.qmd' = @{
            'Nejprve si odpověď zdůvodněte a teprve potom klikněte na možnost. Správná možnost zezelená a chybná zčervená; pod možnostmi se objeví vysvětlení. U chybné volby se dozvíte, v čem je úvaha chybná, ale ne která možnost je správná, takže můžete zkusit jinou. Vysvětlení všech možností najdete pod „Ukázat řešení“.' = 'Nejprve si odpověď zdůvodněte a teprve potom si na konci kapitoly přečtěte řešení s vysvětlením všech možností. Webová verze kapitoly vyhodnotí odpověď hned po kliknutí na možnost.'
            'Nevíte-li, jak začít, otevřete „Ukázat nápovědu“.' = 'Nevíte-li, jak začít, přečtěte si nápovědu na začátku řešení.'
        }
        'quarto/slovnicek.qmd' = @{ ' Vyhledávání zahrnuje i anglické názvy, alternativy a vysvětlení.' = '' }
        'quarto/znaceni.qmd' = @{ ' Vyhledávat lze i podle slovního významu.' = '' }
    }
    # Unnumbered pages get identifiers so that links to them stay inside the PDF.
    $pageIds = @{
        'index.qmd' = 'pdf-index'; 'quarto/literatura.qmd' = 'pdf-literatura'
        'quarto/slovnicek.qmd' = 'pdf-slovnicek'; 'quarto/znaceni.qmd' = 'pdf-znaceni'
        'quarto/excel.qmd' = 'pdf-excel'
    }
    $files = @('index.qmd') + ($chapters | ForEach-Object { 'quarto/kapitola_{0:00}.qmd' -f $_ }) +
        @('quarto/literatura.qmd', 'quarto/slovnicek.qmd', 'quarto/znaceni.qmd', 'quarto/excel.qmd')
    # Web pages are separate documents, so two chapters may share an identifier;
    # in the one PDF the later chapter's copy gets the suffix -kNN.
    $seen = @{}
    $renames = foreach ($file in $files) {
        $text = [IO.File]::ReadAllText((Join-Path $repo $file))
        foreach ($id in ([regex]::Matches($text, '\{#([A-Za-z][\w-]*)') | ForEach-Object { $_.Groups[1].Value } | Select-Object -Unique)) {
            if (-not $seen.ContainsKey($id)) { $seen[$id] = $file; continue }
            $chapter = [regex]::Match($file, 'kapitola_(\d\d)\.qmd$')
            if (-not $chapter.Success) { throw "Identifier $id in $file repeats one from $($seen[$id])." }
            [pscustomobject]@{ File = $file; Number = $chapter.Groups[1].Value; Id = $id }
        }
    }
    foreach ($r in $renames) { Write-Output "PDF: $($r.File): identifier $($r.Id) renamed to $($r.Id)-k$($r.Number)." }
    $parts = foreach ($file in $files) {
        $source = [IO.File]::ReadAllText((Join-Path $repo $file)).Replace("`r`n", "`n")
        $source = Set-PdfColumnWidths $source
        foreach ($r in $renames) {
            $id = [regex]::Escape($r.Id); $new = "$($r.Id)-k$($r.Number)"
            # Links from any page to that chapter's copy.
            $source = [regex]::Replace($source, "(kapitola_$($r.Number)\.(?:qmd|html)#)$id(?![\w-])", "`${1}$new")
            if ($file -eq $r.File) {
                # The definition, same-page links and cross-references in the chapter itself.
                $source = [regex]::Replace($source, "(?<=[{(]#)$id(?![\w-])", $new)
                $source = [regex]::Replace($source, "(?<![\w.@])@$id(?![\w-])", "@$new")
            }
        }
        if ($replacements.ContainsKey($file)) {
            foreach ($entry in $replacements[$file].GetEnumerator()) {
                if (-not $source.Contains($entry.Key)) { throw "Expected text not found in ${file}: $($entry.Key)" }
                $source = $source.Replace($entry.Key, $entry.Value)
            }
        }
        if ($pageIds.ContainsKey($file)) {
            $source = [regex]::Replace($source, '\A# (.+?) \{\.unnumbered\}', "# `$1 {#$($pageIds[$file]) .unnumbered}")
        }
        # Raw HTML reference tables reach the filter as one block.
        $source = $source.Replace("<!--| quarto-html-table-processing: none -->`n", '')
        $source = [regex]::Replace($source, '(?s)(<table .*?</table>)', "``````{=html}`n`$1`n``````")
        # Interactive visualizations and statistical apps exist only on the web, so the PDF links there.
        $source = [regex]::Replace($source, '\]\(((?:viz|app)_[a-z0-9_]+)\.qmd(#[^)\s]*)?\)', '](https://reckak.github.io/statistics-for-psychology/quarto/$1.html$2)')
        $source.TrimEnd() + "`n"
    }
    [IO.File]::WriteAllText("$build/quarto/kniha.qmd", ($parts -join "`n"), $utf8)
    # Remove the project render list entry's directory prefix: kniha.qmd lives in quarto/.
    $config = [IO.File]::ReadAllText("$build/_quarto.yml").Replace('    - kniha.qmd', '    - quarto/kniha.qmd')
    [IO.File]::WriteAllText("$build/_quarto.yml", $config, $utf8)

    Push-Location $build
    try {
        & $quarto render --to typst
        if ($LASTEXITCODE -ne 0) { throw 'PDF rendering failed; the previous output was preserved.' }
        Complete-PdfTypography $quarto "$build/quarto/kniha.typ" $build 'pdf-literatura'
        Complete-PdfFloats $quarto "$build/quarto/kniha.typ" $build
    } finally { Pop-Location }
    $pdf = "$build/quarto/kniha.pdf"
    if (-not (Test-Path -LiteralPath $pdf)) { throw "Missing rendered PDF: $pdf" }
    Copy-Item -LiteralPath $pdf -Destination $target -Force
    Write-Output "PDF: $target"
} finally {
    $env:LC_ALL = $previousLocale
    Pop-Location
}
