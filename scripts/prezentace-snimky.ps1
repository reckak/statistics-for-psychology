<#
.SYNOPSIS
Vyexportuje snímky prezentace kapitoly do obrázků pro stránku „Prezentace s výkladem“ (R96).

.DESCRIPTION
Otevře jedinou prezentaci PPTX ve složce presentations/kapitola_NN/ v PowerPointu jen pro čtení
a bez okna. Každý snímek uloží jako PNG (výchozí šířka 1600 px, výška podle poměru stran snímku)
a do snimky.json zapíše číslo, titulek a text snímku pro alternativní text stránky.
Výsledek nejdřív sestaví v tmp/prezentace-snimky/kapitola_NN a teprve po úspěchu nahradí
assets/prezentace/kapitola_NN/snimek-*.png a snimky.json. Při chybě zůstane předchozí export.
S -Pdf navíc obnoví PDF export prezentace vedle PPTX (stejný základ názvu).
PowerPoint ukončí, jen pokud ho skript sám spustil; prezentace otevřené uživatelem nezavírá.

.EXAMPLE
./scripts/prezentace-snimky.ps1 -Kapitola 10 -Pdf
#>
param(
  [Parameter(Mandatory = $true)][int]$Kapitola,
  [int]$Sirka = 1600,
  [switch]$Pdf
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$nn = '{0:D2}' -f $Kapitola
$slozka = Join-Path $root "presentations/kapitola_$nn"
$pptx = @(Get-ChildItem -LiteralPath $slozka -Filter '*.pptx' | Where-Object { $_.Name -notlike '~$*' })
if ($pptx.Count -ne 1) { throw "Ve složce $slozka čekám právě jednu prezentaci PPTX, nalezeno: $($pptx.Count)." }
$pptx = $pptx[0]
$tmp = Join-Path $root "tmp/prezentace-snimky/kapitola_$nn"
$cil = Join-Path $root "assets/prezentace/kapitola_$nn"
if (Test-Path -LiteralPath $tmp) { Remove-Item -LiteralPath $tmp -Recurse -Force }
New-Item -ItemType Directory -Force -Path $tmp | Out-Null

function Get-ShapeTexts($shape) {
  $out = @()
  if ($shape.Type -eq 6) {
    # msoGroup
    foreach ($item in $shape.GroupItems) { $out += Get-ShapeTexts $item }
  } elseif ($shape.HasTable) {
    $table = $shape.Table
    for ($r = 1; $r -le $table.Rows.Count; $r++) {
      $cells = @()
      for ($c = 1; $c -le $table.Columns.Count; $c++) {
        $cells += $table.Cell($r, $c).Shape.TextFrame.TextRange.Text.Trim()
      }
      $out += ($cells -join ' | ')
    }
  } elseif ($shape.HasTextFrame -and $shape.TextFrame.HasText) {
    $out += (($shape.TextFrame.TextRange.Text -replace "[\r\v\n]+", ' ') -replace ' {2,}', ' ').Trim()
  }
  return $out
}

$bezel = @(Get-Process -Name POWERPNT -ErrorAction SilentlyContinue).Count -eq 0
$app = New-Object -ComObject PowerPoint.Application
$pres = $null
try {
  # ReadOnly = msoTrue, Untitled = msoFalse, WithWindow = msoFalse
  $pres = $app.Presentations.Open($pptx.FullName, -1, 0, 0)
  $vyska = [int][math]::Round($Sirka * $pres.PageSetup.SlideHeight / $pres.PageSetup.SlideWidth)
  $snimky = @()
  foreach ($slide in $pres.Slides) {
    $i = $slide.SlideIndex
    $soubor = 'snimek-{0:D2}.png' -f $i
    $slide.Export((Join-Path $tmp $soubor), 'PNG', $Sirka, $vyska)
    $titulek = ''
    $texty = @()
    foreach ($shape in $slide.Shapes) {
      $t = @(Get-ShapeTexts $shape | Where-Object { $_ -and $_ -ne ('{0:D2}' -f $i) -and $_ -ne "$i" })
      if (-not $titulek -and $t.Count -and ($shape.Name -eq 'Nadpis' -or ($shape.Type -eq 14 -and $shape.PlaceholderFormat.Type -in 1, 3))) {
        $titulek = $t[0]
        continue
      }
      $texty += $t
    }
    $snimky += [ordered]@{ cislo = $i; soubor = $soubor; titulek = $titulek; text = $texty }
  }
  $data = [ordered]@{
    zdroj = "presentations/kapitola_$nn/$($pptx.Name)"
    sha256 = (Get-FileHash -LiteralPath $pptx.FullName -Algorithm SHA256).Hash.ToLower()
    sirka = $Sirka
    vyska = $vyska
    snimky = $snimky
  }
  $json = $data | ConvertTo-Json -Depth 5
  [IO.File]::WriteAllText((Join-Path $tmp 'snimky.json'), $json, (New-Object Text.UTF8Encoding $false))
  if ($Pdf) {
    $pdfCesta = [IO.Path]::ChangeExtension($pptx.FullName, '.pdf')
    $pdfTmp = Join-Path $tmp ([IO.Path]::GetFileName($pdfCesta))
    # ppSaveAsPDF = 32
    $pres.SaveCopyAs($pdfTmp, 32)
  }
} finally {
  if ($pres) { $pres.Close() }
  if ($bezel -and $app.Presentations.Count -eq 0) { $app.Quit() }
  [void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)
}

$pocet = @(Get-ChildItem -LiteralPath $tmp -Filter 'snimek-*.png').Count
if ($pocet -ne $snimky.Count) { throw "Export vytvořil $pocet obrázků místo $($snimky.Count)." }
New-Item -ItemType Directory -Force -Path $cil | Out-Null
Get-ChildItem -LiteralPath $cil -Filter 'snimek-*.png' | Remove-Item -Force
Copy-Item -Path (Join-Path $tmp 'snimek-*.png') -Destination $cil
Copy-Item -LiteralPath (Join-Path $tmp 'snimky.json') -Destination $cil -Force
if ($Pdf) { Copy-Item -LiteralPath $pdfTmp -Destination $pdfCesta -Force }
Write-Output "Kapitola ${nn}: $pocet snímků ($Sirka × $vyska px) -> assets/prezentace/kapitola_$nn$(if ($Pdf) { '; PDF obnoveno' })"
