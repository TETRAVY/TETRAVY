# Clean Windows x64 build for the independently written defensive application.
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if ($env:OS -ne 'Windows_NT') { throw 'A Windows environment is required.' }
$arch = & py -3.12 -c 'import struct,platform; print(str(struct.calcsize("P")*8)+" "+platform.machine())'
if ($LASTEXITCODE -ne 0 -or $arch -notmatch '^64 (AMD64|x86_64)$') { throw 'Install 64-bit Python 3.12 on Windows first.' }
if (!(Test-Path '.venv\Scripts\python.exe')) {
    & py -3.12 -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'Virtual environment creation failed.' }
}
$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
& $python -m pip install -r requirements-build.txt
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed.' }
& $python -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) { throw 'Unit tests failed.' }
& $python -m PyInstaller --noconfirm --clean --onedir --windowed --name TETRAVY-Defensive --collect-all tzdata --collect-all pyttsx3 --hidden-import pyttsx3.drivers.sapi5 --hidden-import comtypes.stream main.py
if ($LASTEXITCODE -ne 0) { throw 'Application build failed.' }
$exe = Join-Path $PSScriptRoot 'dist\TETRAVY-Defensive\TETRAVY-Defensive.exe'
if (!(Test-Path $exe)) { throw 'Expected executable missing.' }
Get-FileHash -LiteralPath $exe -Algorithm SHA256
Write-Host 'Application built; launch-test the full dist folder before compiling the installer.'
Write-Host 'The Inno Setup project reads the full dist folder and does not download software.'
