$ErrorActionPreference='Stop'
Add-Type -Path "$PSScriptRoot/Triangle.cs" -CompilerOptions '/optimize'
$a=[Triangle]::new()
$a.Output={param($line) Write-Host $line; Add-Content -LiteralPath "$PSScriptRoot/triangle.txt" -Value $line}
Set-Content "$PSScriptRoot/triangle.txt" 't N group tested found'
$a.Run(10,38,44,36,$true)
$a.Run(11,45,49,41,$true)
$a.Run(12,48,58,50,$true)
$a.Run(13,57,70,59,$true)
