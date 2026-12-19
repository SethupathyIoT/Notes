from pathlib import Path
import re
p=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics/01 Electrical Foundations/03 Ohms Law.md")
s=p.read_text(encoding="utf-8")
print("FILE_EXISTS",p.exists())
print("IMAGE_REFERENCE", re.findall(r"!\[[^]]*\]\(([^)]+)\)",s))
for x in re.findall(r"!\[[^]]*\]\(([^)]+)\)",s):
    print("IMAGE_EXISTS", (p.parent/x).resolve().exists(), (p.parent/x).resolve())
print("EMOJI_MARKERS", [c for c in ["🖼️","📘","📐","🔌","💡","⚡"] if c in s])
print("H2_HEADINGS")
for h in re.findall(r"^## (.+)$",s,re.M): print(h)
print("CONTENTS",next((x for x in s.splitlines() if x.startswith("**Contents:**")),"MISSING"))
print("TEXTBOOK_2_5_AND_2_12", "§2.5" in s and "§2.12" in s)
print("FOLDED_QUESTIONS",len(re.findall(r"^> \[!question\]-",s,re.M)))
print("RELATED",re.findall(r'^  - "([^"]+)"',s,re.M))
