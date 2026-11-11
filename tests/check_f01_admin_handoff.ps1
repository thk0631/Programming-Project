param([Parameter(Mandatory)][string]$Folder,[Parameter(Mandatory)][string]$Evidence)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest
$root=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'));$folderPath=Join-Path $root $Folder
$checks=[Collections.Generic.List[string]]::new()
foreach($path in @((Join-Path $folderPath 'observe-once.ps1'),(Join-Path $folderPath 'capture-current.ps1'))){
 $t=$null;$e=$null;$ast=[Management.Automation.Language.Parser]::ParseFile($path,[ref]$t,[ref]$e)
 if($e.Count){throw ($e|Out-String)}
 if($path.EndsWith('capture-current.ps1')){
  $fn=@($ast.FindAll({param($n)$n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -ceq 'Test-CurrentPreparationSnapshot'},$false))
  . ([scriptblock]::Create($fn[0].Extent.Text))
 }
}
$text=Get-Content (Join-Path $folderPath 'observe-once.ps1') -Raw -Encoding utf8
if($text.IndexOf('& $shell -NoProfile -File $capture') -gt $text.IndexOf('Read-Host') -or
 $text -notmatch 'READ_ONLY_CURRENT_STATE_BLOCKED_NO_LAUNCH' -or $text -notmatch 'environment_capture_sha256'){throw 'CURRENT_STATE_GATE_ORDER'}
$checks.Add('syntax and read-only gate before OBSERVE')
$baseline=Get-Content (Join-Path $root 'results/analysis/2026-10-12-m4-system-integration/f01-resume20-live-02/prepare-attempt-01/firewall-before.json') -Raw|ConvertFrom-Json
$s=@{Errors=@();Wer=@{Present=$false};Firewall=($baseline|ConvertTo-Json -Depth 8|ConvertFrom-Json)}
if(-not(Test-CurrentPreparationSnapshot $s $baseline)){throw 'UNCHANGED_BASELINE_REJECTED'}
$checks.Add('same firewall and absent WER passes')
$s.Errors=@(@{Query='Boot';Error='INJECTED_CIM_DENIAL'})
if(Test-CurrentPreparationSnapshot $s $baseline){throw 'QUERY_ERROR_ALLOWED'}
$checks.Add('query failure stops before publication');$s.Errors=@()
$s.Wer.Present=$true;if(Test-CurrentPreparationSnapshot $s $baseline){throw 'WER_CHANGE_ALLOWED'}
$checks.Add('WER presence blocks');$s.Wer.Present=$false
$s.Firewall[0].LocalPort=@('2000-2002');if(Test-CurrentPreparationSnapshot $s $baseline){throw 'FIREWALL_CHANGE_ALLOWED'}
$checks.Add('firewall mismatch blocks')
@{Status='PASS';Cases=$checks.Count;Checks=@($checks);Actual='NOT_RUN';WindowsQueries=0}|ConvertTo-Json -Depth 5|Set-Content -LiteralPath (Join-Path $root $Evidence) -Encoding utf8
