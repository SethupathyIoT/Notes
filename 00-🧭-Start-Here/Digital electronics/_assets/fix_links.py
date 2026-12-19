from pathlib import Path
p=Path("/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics/05 Components/02.Capacitor.md")
s=p.read_text()
s=s.replace("- [[Inductor]]\n- [[Ohms Law]]\n- [[Ohms Law]]","- [[Inductor]]\n- [[Ohms Law]]")
p.write_text(s)
print("Cleaned duplicate Related Notes link.")
