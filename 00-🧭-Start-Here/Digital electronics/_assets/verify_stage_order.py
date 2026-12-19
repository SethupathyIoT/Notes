from pathlib import Path
import re
b=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
notes=[p for p in b.rglob("*.md") if "_assets" not in p.parts and not any(x.startswith(".audit-backup-") for x in p.parts)]
missing=[]
for f in notes:
    t=f.read_text(encoding="utf-8")
    for raw in re.findall(r'\[\[([^\]|#]+)',t):
        target=raw.strip()
        if target.endswith(".canvas"):
            if not (b/target).exists(): missing.append((f.name,target))
        elif "/" in target:
            if not (b/(target+".md")).exists(): missing.append((f.name,target))
        elif not any(p.stem==target for p in notes):
            missing.append((f.name,target))
print("ACTIVE_MARKDOWN_NOTES",len(notes))
print("NUMBERED_TOPIC_NOTES",sum(bool(re.match(r"^\d{2} ",p.stem)) for p in notes))
print("ORDERED_FOLDERS")
for d in sorted(x for x in b.iterdir() if x.is_dir() and re.match(r"^\d{2} ",x.name)):
    print(d.name,"=>",", ".join(sorted(x.name for x in d.glob("*.md"))))
print("MISSING_LINKS",len(missing))
for x in missing[:40]: print(x)
