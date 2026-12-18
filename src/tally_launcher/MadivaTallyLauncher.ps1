# MADIVA TallyPrime Launcher v1.0  - launches the already-installed, already-licensed TallyPrime.
# Does NOT read licence keys, accounting data, or install/download anything.
param([string]$Uri = 'madiva-tally://status')
$ErrorActionPreference = 'Stop'
$Port = 47831
$AllowedOrigins = @('https://madiva.in','https://www.madiva.in')
$Log = Join-Path $env:LOCALAPPDATA 'MADIVA\TallyLauncher\launcher.log'
function Log($m){ try{ Add-Content -Path $Log -Value ("{0} {1}" -f (Get-Date -Format s),$m) }catch{} }

# Only two fixed commands are accepted from the browser link
if($Uri -notmatch '^madiva-tally://(open|status)/?(\?.*)?$'){ Log "Rejected uri"; exit 2 }
$cmd = $Matches[1]

function Find-Tally {
  $c = New-Object System.Collections.Generic.List[string]
  foreach($root in 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall','HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall','HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall'){
    if(Test-Path $root){ Get-ChildItem $root -ErrorAction SilentlyContinue | ForEach-Object {
      $p = Get-ItemProperty $_.PSPath -ErrorAction SilentlyContinue
      if($p.DisplayName -like 'Tally*' -and $p.InstallLocation){ $c.Add((Join-Path $p.InstallLocation 'tally.exe')) } } } }
  foreach($d in "$env:ProgramFiles\TallyPrime","${env:ProgramFiles(x86)}\TallyPrime","$env:ProgramFiles\Tally.ERP9","${env:ProgramFiles(x86)}\Tally.ERP9","C:\TallyPrime"){ $c.Add((Join-Path $d 'tally.exe')) }
  foreach($x in $c){ if($x -and (Test-Path $x)){ return $x } }
  return $null
}
function Get-State {
  $exe = Find-Tally
  $run = $false
  if($exe){ $run = [bool](Get-Process -Name 'tally' -ErrorAction SilentlyContinue | Where-Object { $_.Path -and ($_.Path -ieq $exe) }) }
  $defco = 'unknown'
  if($exe){ $ini = Join-Path (Split-Path $exe) 'tally.ini'
    if(Test-Path $ini){ $defco = if(Select-String -Path $ini -Pattern '^\s*(Default Companies|Load)\s*=' -Quiet){'configured'}else{'not configured'} } }
  [pscustomobject]@{ connector='1.0'; installed=[bool]$exe; running=$run; licence='not verifiable by website'; defaultCompany=$defco }
}
if($cmd -eq 'open'){
  $exe = Find-Tally
  if(-not $exe){ Log 'TallyPrime not found'; Add-Type -AssemblyName System.Windows.Forms; [void][System.Windows.Forms.MessageBox]::Show('TallyPrime was not found on this computer. Please install your licensed TallyPrime first.','MADIVA TallyPrime Launcher'); }
  elseif(-not (Get-State).running){ Log 'Launching'; Start-Process -FilePath $exe -WorkingDirectory (Split-Path $exe) }
  else { Log 'Already running' }
}
# Local status listener: 127.0.0.1 only, approved website origins only, auto-exits after 10 minutes
try{ $l = New-Object System.Net.HttpListener; $l.Prefixes.Add("http://127.0.0.1:$Port/"); $l.Start() }catch{ Log "Listener busy/exit"; exit 0 }
$end = (Get-Date).AddMinutes(10)
while((Get-Date) -lt $end){
  $t = $l.GetContextAsync(); while(-not $t.AsyncWaitHandle.WaitOne(1000)){ if((Get-Date) -ge $end){ break } }
  if(-not $t.IsCompleted){ break }
  $ctx = $t.Result; $rq=$ctx.Request; $rs=$ctx.Response
  $o = $rq.Headers['Origin']
  if($o -and ($AllowedOrigins -contains $o)){ $rs.Headers.Add('Access-Control-Allow-Origin',$o); $rs.Headers.Add('Vary','Origin') }
  if($rq.HttpMethod -eq 'GET' -and $rq.Url.AbsolutePath -eq '/status' -and $o -and ($AllowedOrigins -contains $o)){
    $b=[Text.Encoding]::UTF8.GetBytes(((Get-State)|ConvertTo-Json -Compress)); $rs.ContentType='application/json'; $rs.OutputStream.Write($b,0,$b.Length)
  } else { $rs.StatusCode = 403 }
  $rs.Close()
}
$l.Stop()
