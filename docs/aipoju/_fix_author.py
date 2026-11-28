import re, glob, os, sys, io

DRY = "--dry" in sys.argv
root = r"D:\docs\scys\flygon-zhuanqian-zhoubao\docs\aipoju"
files = sorted(glob.glob(os.path.join(root, "*_derep.md")))

# header author line: optional "> " prefix, 作者：name, optional trailing spaces
pat = re.compile(r'^(?P<pre>[ \t]*>[ \t]?|[ \t]*)(?P<key>作者[：:])(?P<name>[^\r\n]*?)(?P<trail>[ \t]*)(?P<cr>\r?)$')

changed = 0
skipped_noheader = 0
multi = 0
for fp in files:
    with open(fp, 'rb') as f:
        raw = f.read()
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError:
        print("DECODE_FAIL", fp); continue
    lines = text.split('\n')
    hits = [i for i, l in enumerate(lines[:40]) if pat.match(l)]
    if not hits:
        skipped_noheader += 1
        continue
    if len(hits) > 1:
        multi += 1
    i = hits[0]
    m = pat.match(lines[i])
    name = m.group('name').strip()
    if name == 'XXX':
        continue
    lines[i] = m.group('pre') + m.group('key') + 'XXX' + m.group('trail') + m.group('cr')
    new = '\n'.join(lines)
    changed += 1
    if not DRY:
        with open(fp, 'wb') as f:
            f.write(new.encode('utf-8'))

print("total_files", len(files))
print("changed", changed)
print("no_header_author", skipped_noheader)
print("multi_author_lines", multi)
print("DRY" if DRY else "WRITTEN")