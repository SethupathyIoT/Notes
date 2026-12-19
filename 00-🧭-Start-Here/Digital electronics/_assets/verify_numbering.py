from pathlib import Path
import re
b=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
notes=[p for p in b.rglob("*.md") if not any(x.startswith(".audit-backup-") for x in p.parts) and "_assets" not in p.parts]
print("ACTIVE_NOTES",len(notes))
print("ROOT_GUIDES",*[p.name for p in sorted(b.glob("*.md"))],sep="\n")
print("NUMBERED_TOPIC_FILES",sum(bool(re.match(r"^\d{2} ",p.stem)) for p in notes))
print("STUDY_ORDER_LINKS")
p=b/"01 Digital Electronics Study Order.md"
for line in p.read_text(encoding="utf-8").splitlines():
    if re.match(r"^\d+\. \[\[",line): print(line)
