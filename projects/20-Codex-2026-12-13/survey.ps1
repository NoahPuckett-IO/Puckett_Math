$ErrorActionPreference='Stop'
Add-Type -Path "$PSScriptRoot/Survey.cs" -CompilerOptions '/optimize'
$s=[Survey]::new()
foreach($a in 1,2,3,6){
    $s.Run($a,36/$a)
}
foreach($a in 1,3){
    $s.Run($a,45/$a)
}
