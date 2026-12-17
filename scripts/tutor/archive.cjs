const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const {files, hash, posix, run} = require('./common.cjs');

const psQuote = s => `'${s.replace(/'/g, "''")}'`;
const inventoryOf = base => files(base).map(f => ({path: posix(path.relative(base, f)), bytes: fs.statSync(f).size, sha256: hash(f)}));
function zipDirectory(base, zipPath) {
  const inventory = inventoryOf(base);
  // Windows PowerShell's older .NET writes backslashes with CreateFromDirectory.
  // Explicit POSIX entry names make the same archive portable to cloud clients.
  const createZip = `$ErrorActionPreference='Stop'; Add-Type -AssemblyName System.IO.Compression; Add-Type -AssemblyName System.IO.Compression.FileSystem; $base=${psQuote(base)}; $zip=[IO.Compression.ZipFile]::Open(${psQuote(zipPath)}, [IO.Compression.ZipArchiveMode]::Create); try { foreach($file in Get-ChildItem -LiteralPath $base -File -Recurse -Force) { $relative=$file.FullName.Substring($base.Length+1).Replace([char]92,[char]47); [IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, $file.FullName, $relative, [IO.Compression.CompressionLevel]::Optimal) | Out-Null } } finally { $zip.Dispose() }`;
  run('powershell.exe', ['-NoProfile', '-Command', createZip]);
  // Read every archive member independently with .NET, including hidden compatibility files.
  const checkZip = `$ErrorActionPreference='Stop'; Add-Type -AssemblyName System.IO.Compression.FileSystem; $zip=[IO.Compression.ZipFile]::OpenRead(${psQuote(zipPath)}); try { $rows=@(foreach($entry in $zip.Entries) { $stream=$entry.Open(); try { $sha=[Security.Cryptography.SHA256]::Create(); $digest=([BitConverter]::ToString($sha.ComputeHash($stream))).Replace('-','').ToLowerInvariant(); [pscustomobject]@{path=$entry.FullName; bytes=$entry.Length; sha256=$digest} } finally { $stream.Dispose() } }); ConvertTo-Json -InputObject $rows -Compress } finally { $zip.Dispose() }`;
  const archiveMembers = JSON.parse(run('powershell.exe', ['-NoProfile', '-Command', checkZip]));
  archiveMembers.sort((a, b) => a.path.localeCompare(b.path));
  inventory.sort((a, b) => a.path.localeCompare(b.path));
  assert.equal(archiveMembers.length, inventory.length, `Archive member count: ${zipPath}`);
  for (let i = 0; i < inventory.length; i++) assert.deepEqual(archiveMembers[i], inventory[i], `Archive member ${inventory[i].path}`);
  return inventory;
}

module.exports = {zipDirectory};
