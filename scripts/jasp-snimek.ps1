<#
.SYNOPSIS
Uloží snímek okna JASP do PNG pro kapitolu 11 (surový snímek; značky doplní scripts/kapitola_11-snimky.py).

.DESCRIPTION
Snímek má fyzické pixely okna bez neviditelného okraje a stínu.
Bez -Okno zachytí hlavní okno JASP přes PrintWindow, takže je smí zakrývat jiné okno; nesmí být
minimalizované. PrintWindow ale občas vrátí starší vykreslení okna (rozhraní se překreslí se
zpožděním). Snímek proto vždy zkontrolujte; s -Obrazovka se hlavní okno zachytí přímo z obrazovky
a musí být viditelné a nezakryté.
S -Okno Popredi se z obrazovky zachytí okno v popředí (např. dialog Open nebo dotaz na uložení).
-Nastav nejdřív nastaví hlavní okno JASP na stálou polohu a velikost, aby snímky měly stejný rozměr.
-Prekreslit před snímkem změní šířku okna o 1 px a vrátí ji zpět. Tím vynutí překreslení rozhraní,
které se jinak při ovládání z jiného programu někdy zastaví na starším stavu.

.EXAMPLE
./scripts/jasp-snimek.ps1 -Nastav
./scripts/jasp-snimek.ps1 -Nazev okno-hlavni
#>
param(
  [string]$Nazev,
  [string]$Slozka = 'tmp/jasp-snimky',
  [ValidateSet('Jasp', 'Popredi')][string]$Okno = 'Jasp',
  [switch]$Nastav,
  [switch]$Obrazovka,
  [switch]$Prekreslit,
  [int]$Sirka = 1600,
  [int]$Vyska = 1000
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class Okna {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
  [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int attr, out RECT r, int size);
}
'@
[void][Okna]::SetProcessDPIAware()

$proces = Get-Process -Name JASPDesktop -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $proces) { throw 'JASP neběží nebo nemá hlavní okno.' }
$hlavni = $proces.MainWindowHandle

if ($Nastav) {
  [void][Okna]::ShowWindow($hlavni, 9)  # obnovit z maximalizace
  [void][Okna]::SetWindowPos($hlavni, [IntPtr]::Zero, 40, 40, $Sirka, $Vyska, 0x0040)
  [void][Okna]::SetForegroundWindow($hlavni)
  Start-Sleep -Milliseconds 500
}
if ($Prekreslit) {
  $o = New-Object Okna+RECT
  [void][Okna]::GetWindowRect($hlavni, [ref]$o)
  $sirka = $o.Right - $o.Left; $vyska = $o.Bottom - $o.Top
  # SWP_NOMOVE | SWP_NOZORDER | SWP_NOACTIVATE
  [void][Okna]::SetWindowPos($hlavni, [IntPtr]::Zero, 0, 0, $sirka + 1, $vyska, 0x0016)
  Start-Sleep -Milliseconds 700
  [void][Okna]::SetWindowPos($hlavni, [IntPtr]::Zero, 0, 0, $sirka, $vyska, 0x0016)
  Start-Sleep -Milliseconds 1500
}
if (-not $Nazev) { if ($Nastav -or $Prekreslit) { return } else { throw 'Zadejte -Nazev.' } }

$cil = if ($Okno -eq 'Popredi') { [Okna]::GetForegroundWindow() } else { $hlavni }
$r = New-Object Okna+RECT
# Rozměr bez neviditelného okraje a stínu okna (DWMWA_EXTENDED_FRAME_BOUNDS).
[void][Okna]::DwmGetWindowAttribute($cil, 9, [ref]$r, [Runtime.InteropServices.Marshal]::SizeOf($r))
$w = $r.Right - $r.Left; $h = $r.Bottom - $r.Top
if ($w -le 0 -or $h -le 0) { throw 'Okno nemá platný rozměr.' }

New-Item -ItemType Directory -Force $Slozka | Out-Null
$bmp = New-Object System.Drawing.Bitmap $w, $h
$g = [System.Drawing.Graphics]::FromImage($bmp)
if ($Okno -eq 'Jasp' -and -not $Obrazovka) {
  # Hlavní okno se vykreslí přes PrintWindow (PW_RENDERFULLCONTENT), takže snímek nezkazí jiné okno,
  # které JASP právě překrývá (např. okno, ze kterého skript běží). Okno nesmí být minimalizované.
  $o = New-Object Okna+RECT
  [void][Okna]::GetWindowRect($cil, [ref]$o)
  $cele = New-Object System.Drawing.Bitmap ($o.Right - $o.Left), ($o.Bottom - $o.Top)
  $gc = [System.Drawing.Graphics]::FromImage($cele)
  $hdc = $gc.GetHdc()
  $ok = [Okna]::PrintWindow($cil, $hdc, 2)
  $gc.ReleaseHdc($hdc); $gc.Dispose()
  if (-not $ok) { $cele.Dispose(); throw 'PrintWindow selhalo.' }
  $g.DrawImage($cele, (New-Object System.Drawing.Rectangle 0, 0, $w, $h),
    (New-Object System.Drawing.Rectangle ($r.Left - $o.Left), ($r.Top - $o.Top), $w, $h),
    [System.Drawing.GraphicsUnit]::Pixel)
  $cele.Dispose()
} else {
  $g.CopyFromScreen($r.Left, $r.Top, 0, 0, $bmp.Size)
}
$cesta = Join-Path $Slozka "$Nazev.png"
$bmp.Save($cesta, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
"{0} ({1} x {2} px, levý horní roh na obrazovce {3},{4})" -f $cesta, $w, $h, $r.Left, $r.Top
