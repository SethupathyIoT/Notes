from pathlib import Path
import re
b=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
notes=[p for p in b.rglob("*.md") if ".audit-backup-" not in p.parts and "_assets" not in p.parts]
byname={p.stem for p in notes}
missing=[]
for p in notes:
    t=p.read_text(encoding="utf-8")
    for target in re.findall(r'\[\[([^\]|#]+)',t):
        target=target.strip()
        q=b/(target+".md") if "/" in target else None
        if q and q.exists(): continue
        leaf=target.rsplit("/",1)[-1]
        if leaf not in byname and leaf != "Digital Electronics Learning Path.canvas":
            missing.append((str(p.relative_to(b)),target))
print("ACTIVE_MARKDOWN_NOTES",len(notes))
print("UNRESOLVED_LOCAL_WIKILINKS",len(missing))
for x in missing[:100]: print(" :: ".join(x))
