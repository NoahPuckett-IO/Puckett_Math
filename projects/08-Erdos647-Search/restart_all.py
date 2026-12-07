"""Restart every Erdős 647 search run on PC and Mac from its exact contiguous resume point.

runs.txt holds one line per run segment: <name> <machine> <logdir> <n_start> <workers>.
For each run name, the last line is the live segment. This script computes where that segment's contiguous
coverage ends (resume.py logic), stops all workers on both machines, copies the current code to the Mac,
starts a new segment for each run from its resume point, and appends the new segments to runs.txt.
Usage (PC, Git Bash):  python ~/math/Erdos647/restart_all.py
"""
import glob, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
M, BLOCK = 720720, 50_000_000
MAC_PY = "~/math/venv/bin/python"


def ssh(cmd, timeout=120):
    return subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "mac", cmd],
                          capture_output=True, text=True, timeout=timeout).stdout


def resume_point(machine, logdir, n_start):
    if machine == "pc":
        lines = [l for f in glob.glob(os.path.join(HERE, logdir, "worker*.log")) for l in open(f, encoding="utf-8")]
    else:
        lines = ssh(f"cat ~/math/Erdos647/{logdir}/worker*.log 2>/dev/null").splitlines()
    done = {int(m.group(1)) for l in lines for m in [re.match(r"block (\d+) ", l)] if m}
    if any("CANDIDATE" in l for l in lines):
        sys.exit(f"STOP: CANDIDATE line in {machine}:{logdir}; verify it before restarting anything.")
    B = 0
    while B in done: B += 1
    return M * (-(-n_start // M) + B * BLOCK)


def main():
    ledger = os.path.join(HERE, "runs.txt")
    runs = {}
    for l in open(ledger, encoding="utf-8"):
        if l.strip() and not l.startswith("#"):
            name, machine, logdir, n0, w = l.split()
            runs[name] = (machine, logdir, int(n0), int(w))
    plan = []
    for name, (machine, logdir, n0, w) in runs.items():
        n_res = resume_point(machine, logdir, n0)
        k = len([1 for l in open(ledger, encoding="utf-8") if l.startswith(name + " ")])
        plan.append((name, machine, f"logs_{name}_{k + 1}", n_res, w))
        print(f"{name}: {machine}:{logdir} covered [{n0}, {n_res}) -> new segment starts {n_res}")
    # stop everything
    subprocess.run(["powershell", "-NoProfile", "-Command",
                    "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -match 'search647\\.py|search2?\\.py' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"])
    ssh("pkill -f search647.py; pkill -f search.py; true")
    time.sleep(2)
    subprocess.run(["scp", "-q", "-o", "BatchMode=yes", os.path.join(HERE, "search647.py"), os.path.join(HERE, "resume.py"),
                    os.path.join(HERE, "NOTES_FROM_PC.md"), "mac:~/math/Erdos647/"], check=True)
    for name, machine, logdir, n_res, w in plan:
        if machine == "pc":
            for i in range(w):
                subprocess.Popen([sys.executable, "-X", "utf8", os.path.join(HERE, "search647.py"), str(i), str(w),
                                  os.path.join(HERE, logdir), str(n_res)],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                 creationflags=getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0))
        else:
            ssh("cd ~/math/Erdos647 && for i in $(seq 0 %d); do OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 "
                "nohup nice -n 20 %s search647.py $i %d %s %d >/dev/null 2>&1 & done; "
                "pgrep -x caffeinate >/dev/null || (nohup caffeinate -is >/dev/null 2>&1 &)" % (w - 1, MAC_PY, w, logdir, n_res))
        with open(ledger, "a", encoding="utf-8") as f:
            f.write(f"{name} {machine} {logdir} {n_res} {w}\n")
    time.sleep(5)
    pcw = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "(Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -match 'search647' }).Count"],
                         capture_output=True, text=True).stdout.strip()
    macw = ssh("pgrep -f search647 | wc -l").strip()
    print(f"running now: PC {pcw} workers, Mac {macw} workers")


if __name__ == "__main__":
    main()
