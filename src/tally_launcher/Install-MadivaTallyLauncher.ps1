# Installs the MADIVA TallyPrime Launcher for the CURRENT user only (no administrator rights needed).
$dir = Join-Path $env:LOCALAPPDATA 'MADIVA\TallyLauncher'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Copy-Item (Join-Path $PSScriptRoot 'MadivaTallyLauncher.ps1') $dir -Force
$k = 'HKCU:\Software\Classes\madiva-tally'
New-Item -Path $k -Force | Out-Null
Set-ItemProperty -Path $k -Name '(default)' -Value 'URL:MADIVA TallyPrime Launcher'
Set-ItemProperty -Path $k -Name 'URL Protocol' -Value ''
New-Item -Path "$k\shell\open\command" -Force | Out-Null
$cmd = 'powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "{0}" "%1"' -f (Join-Path $dir 'MadivaTallyLauncher.ps1')
Set-ItemProperty -Path "$k\shell\open\command" -Name '(default)' -Value $cmd
Write-Host 'MADIVA TallyPrime Launcher installed. Go to madiva.in and click OPEN TALLYPRIME.'
