$ErrorActionPreference='Stop'
Add-Type -Path "$PSScriptRoot/Abelian112.cs" -CompilerOptions '/optimize'
$a=[Abelian112]::new()
$a.Output={param($line) Write-Host $line; Add-Content -LiteralPath "$PSScriptRoot/results.txt" -Value $line}
Set-Content -LiteralPath "$PSScriptRoot/results.txt" -Value 'k N factors tested hits representatives sets'
$a.Run(6,28,33,23,$true)
$a.Run(7,36,45,33,$true)
$a.Run(8,45,59,45,$true)
$a.Run(9,60,75,59,$true)
