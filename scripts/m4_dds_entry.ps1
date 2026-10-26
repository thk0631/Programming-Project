# Pure plan/validation functions. Dot-sourcing never runs WSL or starts a process.
Set-StrictMode -Version Latest
function ConvertTo-DdsWslPath([string]$Path){
 if([string]::IsNullOrWhiteSpace($Path) -or $Path -match '[\r\n]'){throw 'ENTRY_PATH_MISSING_OR_INVALID'}
 $full=[IO.Path]::GetFullPath($Path)
 if($full -notmatch '^([A-Za-z]):\\(.*)$'){throw 'ENTRY_LOCAL_DRIVE_PATH_REQUIRED'}
 return '/mnt/'+$Matches[1].ToLowerInvariant()+'/'+$Matches[2].Replace('\','/')
}
function Assert-DdsFile([string]$Path){
 if([string]::IsNullOrWhiteSpace($Path) -or -not (Test-Path -LiteralPath $Path -PathType Leaf)){throw 'ENTRY_REGULAR_FILE_REQUIRED'}
 $item=Get-Item -LiteralPath $Path
 if($item.Attributes -band [IO.FileAttributes]::ReparsePoint){throw 'ENTRY_REPARSE_POINT_NOT_ALLOWED'}
 return $item.FullName
}
function New-DdsEntryPlan([string]$ProjectRoot,[string]$ApprovalPath,[string]$OutputDirectory,[string]$EntrySession,
                          [string]$WslExecutable,[string]$ScriptPath){
 $root=(Resolve-Path -LiteralPath $ProjectRoot -ErrorAction Stop).Path.TrimEnd('\')
 if(-not (Test-Path -LiteralPath $root -PathType Container)){throw 'ENTRY_ROOT_DIRECTORY_REQUIRED'}
 if($EntrySession -notmatch '^m4dds-entry-[a-zA-Z0-9-]+$'){throw 'ENTRY_SESSION_INVALID'}
 $expected=[IO.Path]::GetFullPath((Join-Path $root 'scripts/run_m4_scenario_dds_environment.py'))
 $script=Assert-DdsFile $ScriptPath
 if($script -cne $expected -or $script -ceq $root){throw 'ENTRY_SCRIPT_NOT_EXPECTED_FILE'}
 $bootstrap=Assert-DdsFile (Join-Path $root 'scripts/m4_scenario_dds_bootstrap.bash')
 $wsl=Assert-DdsFile $WslExecutable
 $approvalFile=Assert-DdsFile $ApprovalPath
 $output=[IO.Path]::GetFullPath($OutputDirectory)
 if(-not $output.StartsWith($root+'\results\',[StringComparison]::OrdinalIgnoreCase)){throw 'ENTRY_OUTPUT_OUTSIDE_RESULTS'}
 if($approvalFile -cne (Join-Path $output 'approval.json')){throw 'ENTRY_APPROVAL_OUTPUT_MISMATCH'}
 if((Test-Path -LiteralPath ($approvalFile+'.used.json')) -or (Test-Path -LiteralPath (Join-Path $output 'phase2-windows-entered.json'))){throw 'ENTRY_APPROVAL_USED_NO_RETRY'}
 $approval=Get-Content -LiteralPath $approvalFile -Raw -Encoding utf8|ConvertFrom-Json
 if($approval.approved -ne $true -or $approval.phase1_status -cne 'PASS' -or
    $approval.entry_session_id -cne $EntrySession -or [string]::IsNullOrWhiteSpace($approval.approval_id) -or
    [string]::IsNullOrWhiteSpace($approval.user_confirmation)){throw 'ENTRY_FRESH_APPROVAL_REQUIRED'}
 $limits=@{wsl_new_start_max=1;ros_children=2;sessions=1;samples_max=10;case_seconds=40;retries=0;carla=0;uac=0;install=0;system_changes=0}
 $profile=if($approval.PSObject.Properties.Name -contains 'test_profile'){$approval.test_profile}else{'smoke10'}
 if($profile -cnotin @('smoke10','a163','b163_original')){throw 'ENTRY_TEST_PROFILE'}
 if($profile -cin @('a163','b163_original')){$limits.samples_max=163}
 if($profile -ceq 'b163_original'){
  $limits.intervals_max=162
  $b=@{version='resume39-b-v1';timing_sha256='1f0ae6967f0043915bedd9a7866cea9ea9fb5f1f39abe3aa5754c51dd49b76b4';intervals_max=162;fidelity_tolerance_s=0.010;core_active_seconds=25;schedule='first_publish_plus_original_offsets';no_catchup='previous_publish_plus_original_gap'}
  if($approval.PSObject.Properties.Name -cnotcontains 'b_contract' -or @($approval.b_contract.PSObject.Properties).Count -ne $b.Count){throw 'ENTRY_B_CONTRACT'}
  foreach($k in $b.Keys){if($approval.b_contract.$k -cne $b[$k]){throw 'ENTRY_B_CONTRACT'}}
  $timing=Join-Path $root 'results/analysis/2026-10-12-m4-system-integration/resume-37/original-timing-schedule.json'
  if(-not (Test-Path -LiteralPath $timing -PathType Leaf) -or (Get-FileHash -LiteralPath $timing -Algorithm SHA256).Hash.ToLowerInvariant() -cne $b.timing_sha256){throw 'ENTRY_B_TIMING_HASH'}
 }
 if(@($approval.scope.PSObject.Properties).Count -ne $limits.Count){throw 'ENTRY_SCOPE'}
 foreach($k in $limits.Keys){if($approval.scope.$k -ne $limits[$k]){throw 'ENTRY_SCOPE'}}
 foreach($n in @('scripts/m4_dds_entry.ps1','scripts/m4_scenario_dds_bootstrap.bash','scripts/run_m4_scenario_dds_environment.py','scripts/invoke_m4_scenario_dds.ps1')){
  $actual=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $root $n)).Hash.ToLowerInvariant()
  if($approval.entry_sha256.$n -cne $actual){throw 'ENTRY_SOURCE_CHANGED'}
 }
 # Full Scenario manifest equality is also checked by the unchanged Python supervisor.
 if(@($approval.source_manifest.PSObject.Properties).Count -lt 1){throw 'ENTRY_CORE_MANIFEST_MISSING'}
 foreach($prop in $approval.source_manifest.PSObject.Properties){
  $actual=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $root $prop.Name)).Hash.ToLowerInvariant()
  if($prop.Value -cne $actual){throw 'ENTRY_CORE_SOURCE_CHANGED'}
 }
 $wroot=ConvertTo-DdsWslPath $root;$wscript=ConvertTo-DdsWslPath $script
 $arguments=@('-d','Ubuntu-22.04','--exec','/bin/bash','--noprofile','--norc',
  (ConvertTo-DdsWslPath $bootstrap),'--python','/usr/bin/python3','--script',$wscript,
  '--project-root',$wroot,'--output',(ConvertTo-DdsWslPath $output),
  '--approval',(ConvertTo-DdsWslPath $approvalFile),'--entry-session',$EntrySession,
  '--setup','/opt/ros/humble/setup.bash','--mode','approved-smoke')
 return [pscustomobject]@{Executable=$wsl;Arguments=$arguments;WorkingDirectory=$root;
  Script=$script;WslScript=$wscript;Output=$output;Approval=$approvalFile;EntrySession=$EntrySession;ApprovalId=$approval.approval_id}
}
function Assert-DdsEntryArguments($Plan){
 $a=@($Plan.Arguments)
 if($a.Count -ne 23 -or $a[0] -cne '-d' -or $a[1] -cne 'Ubuntu-22.04' -or $a[2] -cne '--exec' -or
    $a[3] -cne '/bin/bash' -or $a[4] -cne '--noprofile' -or $a[5] -cne '--norc' -or
    $a[7] -cne '--python' -or $a[8] -cne '/usr/bin/python3' -or $a[9] -cne '--script' -or
    $a[10] -cne $Plan.WslScript -or $a[11] -cne '--project-root' -or
    $a[12] -cne (ConvertTo-DdsWslPath $Plan.WorkingDirectory) -or $a[13] -cne '--output' -or
    $a[14] -cne (ConvertTo-DdsWslPath $Plan.Output) -or $a[15] -cne '--approval' -or
    $a[16] -cne (ConvertTo-DdsWslPath $Plan.Approval) -or $a[17] -cne '--entry-session' -or
    $a[18] -cne $Plan.EntrySession -or $a[19] -cne '--setup' -or
    $a[20] -cne '/opt/ros/humble/setup.bash' -or $a[21] -cne '--mode' -or $a[22] -cne 'approved-smoke'){
  throw 'ENTRY_ARGUMENT_ORDER_OR_VALUE'
 }
 if($a[6] -cne (ConvertTo-DdsWslPath (Join-Path $Plan.WorkingDirectory 'scripts/m4_scenario_dds_bootstrap.bash'))){throw 'ENTRY_BOOTSTRAP_CHANGED'}
 $null=Assert-DdsFile $Plan.Executable;$null=Assert-DdsFile $Plan.Script
 if($Plan.WslScript -cne (ConvertTo-DdsWslPath $Plan.Script)){throw 'ENTRY_PATH_MAPPING_CHANGED'}
}
function New-DdsEntryProcess($Plan){
 Assert-DdsEntryArguments $Plan
 $info=[Diagnostics.ProcessStartInfo]::new();$info.FileName=$Plan.Executable;$info.UseShellExecute=$false;$info.CreateNoWindow=$true
 $info.WorkingDirectory=$Plan.WorkingDirectory
 $info.RedirectStandardInput=$true;$info.RedirectStandardOutput=$true;$info.RedirectStandardError=$true
 foreach($arg in $Plan.Arguments){$info.ArgumentList.Add($arg)}
 $p=[Diagnostics.Process]::new();$p.StartInfo=$info
 return $p # Caller owns Start and bounded cleanup; this function never starts.
}
