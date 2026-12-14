<#
Ovládání okna JASP na pozadí zprávami okna, bez skutečné myši a klávesnice: uživatel může počítač
dál používat. Okno JASP zůstává pod ostatními okny; jeho stav ukazuje scripts/jasp-snimek.ps1
(zachycení funguje i u zakrytého okna). Souřadnice jsou v pixelech surového snímku okna z tohoto
skriptu (rámeček okna podle DWM), takže je lze odečíst přímo ze snímku.

  -Spustit <soubor>       spustí JASP se souborem, okno dá na 40,40, 1600x1000 a pod ostatní okna
  -Umistit                jen nastaví polohu a velikost okna a dá je pod ostatní okna (bez aktivace)
  -Klik x,y               klik levým tlačítkem
  -Dvojklik x,y           dvojklik
  -Pohyb x,y              jen pohyb myši (např. zobrazení šipky ▼ u výstupu)
  -Kolecko x,y -Delta n   kolečko o n kroků (kladné nahoru)
  -Text "..."             napíše text do prvku s fokusem (WM_CHAR, i s diakritikou)
  -Klavesa <název>        Enter, Tab, Esc, Backspace, Delete, Down, Up, Left, Right, Home, End, A, S;
                          s -Ctrl jako Ctrl+klávesa, s -Opakovat n vícekrát
  -Okna                   vypíše okna procesu JASPDesktop (hwnd, třída, titulek, rozměr, viditelnost)
  -Hwnd h                 cíl je jiné okno procesu (např. dialog); souřadnice pak k jeho snímku
  -DialogSoubor <cesta>   v systémovém okně pro uložení (-Hwnd) vyplní název souboru a potvrdí jej

Příklad:
  ./scripts/jasp-pozadi.ps1 -Spustit data/kapitola_11/jasp/reseni/08_uzkost_a_vykon_reseni.jasp
  ./scripts/jasp-snimek.ps1 -Nazev pracovni -Prekreslit
  ./scripts/jasp-pozadi.ps1 -Klik 205,65

Nová okna JASP (nabídky, Edit Image, dotazy) se otevírají bez aktivace a ovládají se stejně; dialogy
systému Windows (export, uložení) mohou krátce převzít fokus. Tažení myší skript neumí: proměnné se
přesouvají výběrem a tlačítkem se šipkou. Okno umístěné tímto skriptem mělo v JASP 0.99.0 jiný rozměr rámečku a nižší titulek než okno
po jasp-snimek.ps1 -Nastav; ořezy a značky se proto deklarují podle snímku pořízeného stejným způsobem.
#>
param(
  [string]$Spustit,
  [switch]$Umistit,
  [string]$Klik,
  [string]$Dvojklik,
  [string]$Pohyb,
  [string]$Kolecko,
  [int]$Delta = -1,
  [string]$Text,
  [string]$Klavesa,
  [switch]$Ctrl,
  [int]$Opakovat = 1,
  [switch]$Okna,
  [long]$Hwnd = 0,
  [string]$DialogSoubor,
  [int]$Cekat = 400,
  [string]$Jasp = 'C:\Program Files\JASP\JASPDesktop.exe'
)
$ErrorActionPreference = 'Stop'
# Souřadnice jako text "x,y": číslo s čárkou by PowerShell v české lokalizaci přečetl jako jedno číslo.
function Split-Xy([string]$v) { if (-not $v) { return $null }; $c = $v -split '[,; ]+'; return @([int]$c[0], [int]$c[1]) }
$kXY = Split-Xy $Klik; $dXY = Split-Xy $Dvojklik; $pXY = Split-Xy $Pohyb; $wXY = Split-Xy $Kolecko
Add-Type @'
using System;
using System.Text;
using System.Runtime.InteropServices;
public static class JaspPozadi {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern bool PostMessageW(IntPtr h, uint m, IntPtr w, IntPtr l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr SendMessageW(IntPtr h, uint m, IntPtr w, string l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr SendMessageW(IntPtr h, uint m, IntPtr w, StringBuilder l);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h, ref POINT p);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumChildWindows(IntPtr p, EnumProc f, IntPtr l);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern int GetDlgCtrlID(IntPtr h);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetClassNameW(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowTextW(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern uint MapVirtualKeyW(uint code, uint type);
  [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int attr, out RECT r, int size);
}
'@
[void][JaspPozadi]::SetProcessDPIAware()

function Get-JaspOkna {
  $ids = @(Get-Process -Name JASPDesktop -ErrorAction SilentlyContinue | ForEach-Object { $_.Id })
  $vysledek = New-Object System.Collections.ArrayList
  $cb = [JaspPozadi+EnumProc]{ param($h, $l)
    $procId = 0; [void][JaspPozadi]::GetWindowThreadProcessId($h, [ref]$procId)
    if ($ids -contains [int]$procId) { [void]$vysledek.Add($h) }
    return $true }
  [void][JaspPozadi]::EnumWindows($cb, [IntPtr]::Zero)
  return $vysledek
}

function Get-Hlavni {
  $p = Get-Process -Name JASPDesktop -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
  if (-not $p) { throw 'JASP neběží nebo nemá hlavní okno.' }
  return $p.MainWindowHandle
}

function Set-Poloha($h) {
  if ([JaspPozadi]::IsIconic($h)) { [void][JaspPozadi]::ShowWindow($h, 4) }   # SW_SHOWNOACTIVATE
  [void][JaspPozadi]::SetWindowPos($h, [IntPtr]1, 40, 40, 1600, 1000, 0x0010)  # HWND_BOTTOM, SWP_NOACTIVATE
}

if ($Spustit) {
  if (-not (Test-Path $Jasp)) { throw "JASP nenalezen: $Jasp" }
  $si = New-Object System.Diagnostics.ProcessStartInfo $Jasp
  $si.Arguments = '"' + (Resolve-Path $Spustit).Path + '"'
  $si.UseShellExecute = $true
  $si.WindowStyle = [System.Diagnostics.ProcessWindowStyle]::Minimized
  [void][System.Diagnostics.Process]::Start($si)
  $h = [IntPtr]::Zero
  for ($i = 0; $i -lt 120 -and $h -eq [IntPtr]::Zero; $i++) {
    Start-Sleep -Milliseconds 500
    $p = Get-Process -Name JASPDesktop -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
    if ($p) { $h = $p.MainWindowHandle }
  }
  if ($h -eq [IntPtr]::Zero) { throw 'Okno JASP se neobjevilo.' }
  Start-Sleep -Seconds 3
  Set-Poloha $h
  "JASP spuštěn, hwnd $h"
  return
}

if ($Okna) {
  foreach ($h in Get-JaspOkna) {
    $c = New-Object System.Text.StringBuilder 256; [void][JaspPozadi]::GetClassNameW($h, $c, 256)
    $t = New-Object System.Text.StringBuilder 256; [void][JaspPozadi]::GetWindowTextW($h, $t, 256)
    $r = New-Object JaspPozadi+RECT; [void][JaspPozadi]::GetWindowRect($h, [ref]$r)
    "{0}`t{1}`t{2}`t{3},{4} {5}x{6}`tviditelne={7}" -f $h, $c, $t, $r.Left, $r.Top, ($r.Right - $r.Left), ($r.Bottom - $r.Top), [JaspPozadi]::IsWindowVisible($h)
  }
  return
}

$cil = if ($Hwnd -ne 0) { [IntPtr]$Hwnd } else { Get-Hlavni }
if ($Umistit) { Set-Poloha $cil; 'Umístěno.'; return }

if ($DialogSoubor) {
  # Systémové okno Uložit jako: pole názvu je Edit s ID 1001, potvrzení WM_COMMAND IDOK.
  if ($Hwnd -eq 0) { throw 'Zadejte -Hwnd okna dialogu (viz -Okna).' }
  $deti = New-Object System.Collections.ArrayList
  $cb = [JaspPozadi+EnumProc]{ param($h, $l) [void]$deti.Add($h); return $true }
  [void][JaspPozadi]::EnumChildWindows($cil, $cb, [IntPtr]::Zero)
  $edit = $deti | Where-Object {
    $c = New-Object System.Text.StringBuilder 64; [void][JaspPozadi]::GetClassNameW($_, $c, 64)
    $c.ToString() -eq 'Edit' -and [JaspPozadi]::GetDlgCtrlID($_) -eq 1001 } | Select-Object -First 1
  if (-not $edit) { throw 'Pole názvu souboru (Edit 1001) nenalezeno.' }
  [void][JaspPozadi]::SendMessageW($edit, 0x000C, [IntPtr]::Zero, $DialogSoubor)   # WM_SETTEXT
  $t = New-Object System.Text.StringBuilder 1024; [void][JaspPozadi]::SendMessageW($edit, 0x000D, [IntPtr]1024, $t)
  [void][JaspPozadi]::PostMessageW($cil, 0x0111, [IntPtr]1, [IntPtr]::Zero)          # WM_COMMAND IDOK
  "Uloženo jako $t"
  return
}

# Souřadnice snímku (levý horní roh rámečku okna podle DWM) převedené na souřadnice klientské oblasti.
function Get-Lparam([int]$x, [int]$y) {
  $r = New-Object JaspPozadi+RECT
  [void][JaspPozadi]::DwmGetWindowAttribute($cil, 9, [ref]$r, [Runtime.InteropServices.Marshal]::SizeOf($r))
  $o = New-Object JaspPozadi+POINT
  [void][JaspPozadi]::ClientToScreen($cil, [ref]$o)
  $cx = $r.Left + $x - $o.X; $cy = $r.Top + $y - $o.Y
  return [IntPtr]([long]($cy -band 0xFFFF) * 65536L + [long]($cx -band 0xFFFF))
}
# Kolečko myši očekává souřadnice obrazovky.
function Get-ScreenLparam([int]$x, [int]$y) {
  $r = New-Object JaspPozadi+RECT
  [void][JaspPozadi]::DwmGetWindowAttribute($cil, 9, [ref]$r, [Runtime.InteropServices.Marshal]::SizeOf($r))
  return [IntPtr]([long](($r.Top + $y) -band 0xFFFF) * 65536L + [long](($r.Left + $x) -band 0xFFFF))
}
function Send-Msg([uint32]$m, [long]$w, [IntPtr]$l) { [void][JaspPozadi]::PostMessageW($cil, $m, [IntPtr]$w, $l) }

if ($pXY) { Send-Msg 0x200 0 (Get-Lparam $pXY[0] $pXY[1]); Start-Sleep -Milliseconds $Cekat; 'pohyb'; return }
if ($kXY) {
  $l = Get-Lparam $kXY[0] $kXY[1]
  Send-Msg 0x200 0 $l; Start-Sleep -Milliseconds 80     # WM_MOUSEMOVE
  Send-Msg 0x201 1 $l; Start-Sleep -Milliseconds 80     # WM_LBUTTONDOWN
  Send-Msg 0x202 0 $l; Start-Sleep -Milliseconds $Cekat # WM_LBUTTONUP
  'klik'; return
}
if ($dXY) {
  $l = Get-Lparam $dXY[0] $dXY[1]
  Send-Msg 0x200 0 $l; Start-Sleep -Milliseconds 80
  Send-Msg 0x201 1 $l; Start-Sleep -Milliseconds 40
  Send-Msg 0x202 0 $l; Start-Sleep -Milliseconds 40
  Send-Msg 0x203 1 $l; Start-Sleep -Milliseconds 40     # WM_LBUTTONDBLCLK
  Send-Msg 0x202 0 $l; Start-Sleep -Milliseconds $Cekat
  'dvojklik'; return
}
if ($wXY) {
  Send-Msg 0x200 0 (Get-Lparam $wXY[0] $wXY[1]); Start-Sleep -Milliseconds 60
  $s = Get-ScreenLparam $wXY[0] $wXY[1]
  $kroky = [Math]::Abs($Delta); $znam = [Math]::Sign($Delta)
  for ($i = 0; $i -lt $kroky; $i++) {
    $w = [long]((([int](120 * $znam)) -band 0xFFFF)) * 65536L
    Send-Msg 0x20A $w $s; Start-Sleep -Milliseconds 60  # WM_MOUSEWHEEL
  }
  Start-Sleep -Milliseconds $Cekat; 'kolečko'; return
}
if ($Text) {
  foreach ($ch in $Text.ToCharArray()) { Send-Msg 0x102 ([int]$ch) ([IntPtr]1); Start-Sleep -Milliseconds 25 }  # WM_CHAR
  Start-Sleep -Milliseconds $Cekat; 'text'; return
}
if ($Klavesa) {
  $vk = @{ Enter = 0x0D; Tab = 0x09; Esc = 0x1B; Backspace = 0x08; Delete = 0x2E; Down = 0x28; Up = 0x26;
           Left = 0x25; Right = 0x27; Home = 0x24; End = 0x23; A = 0x41; S = 0x53 }[$Klavesa]
  if (-not $vk) { throw "Neznámá klávesa $Klavesa" }
  $sc = [JaspPozadi]::MapVirtualKeyW($vk, 0)
  $ext = if (@(0x2E, 0x28, 0x26, 0x25, 0x27, 0x24, 0x23) -contains $vk) { 0x01000000 } else { 0 }
  $ld = [IntPtr](1 + $sc * 65536 + $ext)
  $lu = [IntPtr]([long](1 + $sc * 65536 + $ext) + 0xC0000000L)
  if ($Ctrl) { $csc = [JaspPozadi]::MapVirtualKeyW(0x11, 0); Send-Msg 0x100 0x11 ([IntPtr](1 + $csc * 65536)) }
  for ($i = 0; $i -lt $Opakovat; $i++) {
    Send-Msg 0x100 $vk $ld; Start-Sleep -Milliseconds 30                                    # WM_KEYDOWN
    if (@(0x0D, 0x09, 0x1B, 0x08) -contains $vk) { Send-Msg 0x102 $vk ([IntPtr](1 + $sc * 65536)) }
    Send-Msg 0x101 $vk $lu; Start-Sleep -Milliseconds 20                                    # WM_KEYUP
  }
  if ($Ctrl) { Send-Msg 0x101 0x11 ([IntPtr]([long](1 + $csc * 65536) + 0xC0000000L)) }
  Start-Sleep -Milliseconds $Cekat; "klávesa $Klavesa"; return
}
throw 'Zadejte akci (viz komentář na začátku skriptu).'
