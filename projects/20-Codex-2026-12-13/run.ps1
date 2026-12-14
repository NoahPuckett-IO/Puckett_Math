Add-Type -Path "$PSScriptRoot/Cyclic112.cs" -CompilerOptions '/optimize'
$c=[Cyclic112]::new()
foreach($k in 6..9){
    $prev=@{6=23;7=32;8=45;9=60}[$k]
    for($n=$prev+2*($k-1);$n -ge 3;$n--){
        if($c.Run($n,$k,$prev)){break}
    }
}
