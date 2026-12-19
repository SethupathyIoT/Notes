from pathlib import Path
import re
root=Path(r'/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics')
assets=root/'_assets'
for p in sorted(root.rglob('*.md')):
    if any(x.startswith('.') for x in p.parts): continue
    s=p.read_text(encoding='utf-8')
    refs=re.findall(r'!\[[^]]*\]\(([^)]+)\)|!\[\[([^]|]+)',s)
    if refs:
        for a,b in refs:
            ref=a or b
            if '://' in ref: continue
            target=(p.parent/ref.split('|')[0]).resolve()
            print(('OK ' if target.exists() else 'MISSING ')+str(p.relative_to(root))+' -> '+ref+' => '+str(target))
print('ASSETS',*[x.name for x in sorted(assets.glob('*.svg'))],sep='\n')