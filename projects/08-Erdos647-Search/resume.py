"""Print the first n not yet contiguously covered by a run: python resume.py <logdir> <n_start>"""
import glob, re, sys
logdir, n_start = sys.argv[1], int(sys.argv[2])
done = set()
for f in glob.glob(logdir + "/worker*.log"):
    for l in open(f, encoding="utf-8"):
        m = re.match(r"block (\d+) ", l)
        if m: done.add(int(m.group(1)))
B = 0
while B in done: B += 1
M = 720720
print(M * (-(-n_start // M) + B * 50_000_000))
