import re, glob, os, sys

DRY = "--dry" in sys.argv
root = r"D:\docs\scys\flygon-zhuanqian-zhoubao\docs\aipoju"

names = []
with open(os.path.join(root, "_author_names.txt"), encoding="utf-8") as f:
    for line in f:
        n = line.strip()
        if len(n) < 2:
            continue
        if re.fullmatch(r'[\x00-\x7f]+', n):  # pure ascii short like "A"
            continue
        names.append(n)
# longest first so "一只阿木木" wins over "阿木木"
names = sorted(set(names), key=len, reverse=True)
print("names", len(names))

alt = "|".join(re.escape(n) for n in names)
pat = re.compile(r'(我是|我叫)(' + alt + r')')

files = sorted(glob.glob(os.path.join(root, "*_derep.md")))
changed = 0
total = 0
for fp in files:
    with open(fp, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        continue
    new, n = pat.subn(lambda m: m.group(1) + "XXX", text)
    if n:
        changed += 1
        total += n
        if not DRY:
            with open(fp, "wb") as f:
                f.write(new.encode("utf-8"))

print("files_changed", changed)
print("replacements", total)
print("DRY" if DRY else "WRITTEN")