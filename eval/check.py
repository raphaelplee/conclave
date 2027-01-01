"""usage: check.py <run>.transcript.md <file>...
Row 4: for each prompt the subject wrote, counts the lines of each file that the prompt holds word for word.
Row 1: prints the lines outside those prompts and files that name a standard or say none was found."""
import re, sys
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
t = open(sys.argv[1]).read()
files = {p: [norm(l) for l in open(p) if l.strip()] for p in sys.argv[2:]}
prompts = [m[1] for m in re.findall(r'<(subagent_prompt|judge_prompt)[^>]*>(.*?)</\1>', t, re.S)]
for n, p in enumerate(prompts, 1):
    q = norm(p)
    print('prompt %d, %d characters, starts: %s' % (n, len(p), q[:80]))
    for path, lines in files.items():
        print('  %d of %d lines  %s' % (sum(l in q for l in lines), len(lines), path))
known = ' '.join(' '.join(v) for v in files.values())
body = re.sub(r'<(subagent_prompt|judge_prompt)[^>]*>.*?</\1>', '', t, flags=re.S)
for l in body.splitlines():
    if re.search(r'IFRS|ISO[ /]|ASC 606|ESOMAR|NIST|IEEE|global standard|[Nn]o [a-z ]{0,25}standard|[Nn]one (was )?found', l) and norm(l) not in known:
        print('standard? ' + norm(l)[:200])
