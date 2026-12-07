# Launcher for the one-sided Shakan exhaustive search (deficit_enum.py). Safe to run repeatedly:
# it does nothing if the search is already running. Started at logon by the scheduled task "ShakanSearch".
# Stop for good:  Unregister-ScheduledTask -TaskName ShakanSearch -Confirm:$false ; then end the python processes.
# (No WMI here: Get-CimInstance hangs when run from Task Scheduler on this PC. A PID file is used instead.)
$dir = "$HOME\math\Dilates"
$pidFile = "$dir\run_shakan.pid"
if (Test-Path $pidFile) {
    $old = (Get-Content $pidFile -ErrorAction SilentlyContinue | Select-Object -First 1)
    if ($old -match '^\d+$') {
        $proc = Get-Process -Id ([int]$old) -ErrorAction SilentlyContinue
        if ($proc -and $proc.ProcessName -eq 'python') { exit 0 }
    }
}
$env:DEADLINE = "0"; $env:PYTHONIOENCODING = "utf8"
$stamp = Get-Date -Format "yyyyMMdd_HHmm"
$p = Start-Process -FilePath python -ArgumentList "-u","deficit_enum.py","5","60","15" -WorkingDirectory $dir `
     -RedirectStandardOutput "$dir\runs_enum_$stamp.log" -RedirectStandardError "$dir\runs_enum_$stamp.err" -WindowStyle Hidden -PassThru
$p.PriorityClass = 'Normal'      # never High (froze the PC once); 15 workers on 16 threads
Set-Content -Path $pidFile -Value $p.Id -Encoding ascii
Add-Content "$dir\run_shakan_history.log" "$(Get-Date -Format s) started pid $($p.Id)"
# keep the PC awake only while the search runs (per-process request; changes no settings)
Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
while (Get-Process -Id $p.Id -ErrorAction SilentlyContinue) {
    [W.P]::SetThreadExecutionState(0x80000001) | Out-Null
    Start-Sleep -Seconds 60
}
[W.P]::SetThreadExecutionState(0x80000000) | Out-Null
