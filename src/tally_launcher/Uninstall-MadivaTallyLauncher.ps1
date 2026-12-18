Remove-Item 'HKCU:\Software\Classes\madiva-tally' -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item (Join-Path $env:LOCALAPPDATA 'MADIVA\TallyLauncher') -Recurse -Force -ErrorAction SilentlyContinue
Write-Host 'MADIVA TallyPrime Launcher removed. TallyPrime itself is untouched.'
