# Boundary examples for the free-row proof. Run with PowerShell.
$seed = 0,2,3,4,7,11,12,14
foreach ($m in 4,5,6) {
    foreach ($s in 0..7) {
        $points = @(foreach ($j in 0..$m) {
            $count = if ($j -eq 2) { $s } else { 8 }
            for ($i = 0; $i -lt $count; $i++) { $seed[$i] + 29*$j }
        })
        $sums = [Collections.Generic.HashSet[int]]::new()
        $differences = [Collections.Generic.HashSet[int]]::new()
        foreach ($a in $points) {
            foreach ($b in $points) {
                [void]$sums.Add($a+$b)
                [void]$differences.Add($a-$b)
            }
        }
        if ($points.Count -ne 8*$m+$s -or $sums.Count -ne 26*(2*$m+1) -or $differences.Count -ne 25*(2*$m+1)) {
            throw "Unexpected counts at m=$m, s=$s"
        }
    }
}
Write-Output '24 boundary checks passed'
