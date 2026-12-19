from pathlib import Path
import re
p = Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics/01 Electrical Foundations/03 Ohms Law.md")
s = p.read_text(encoding="utf-8")

# Remove decorative emoji from headings and use descriptive labels.
s = s.replace("## 🖼️ Circuit Diagram: Measuring Ohm's Law", "## Circuit Diagram: Measuring Ohm's Law")
s = s.replace("## 📘 Textbook connection: resistor networks", "## Textbook Reference: Resistor Networks")
s = s.replace("> [!important] Reading the circuit", "> [!note] Reading the circuit")
s = s.replace("> [!info] Book reference", "> [!note] Book reference")

# Match the note skill's required tag.
s = s.replace("  - electronics\n", "  - electronics\n  - digital-electronics\n", 1)

# Clarify the textbook references: both sections are present in the supplied edition.
s = s.replace("*Practical Electronics for Inventors*, 4th ed., Chapter 2, §2.12, “Ohm's Law and Resistors,” pp. 50–61. The diagram above is an original study illustration.",
"*Practical Electronics for Inventors*, 4th ed., Chapter 2, §2.5, “Resistance, Resistivity, Conductivity,” pp. 23–24, and §2.12, “Ohm's Law and Resistors,” pp. 50–61. The diagram above is an original study illustration.")
s = s.replace("1. Scherz, Paul, and Simon Monk. *Practical Electronics for Inventors*, 4th ed. McGraw-Hill, 2016. Section 2.5, “Resistance, Resistivity, Conductivity,” printed pages 23–24. User-provided textbook PDF.",
"1. Scherz, Paul, and Simon Monk. *Practical Electronics for Inventors*, 4th ed. McGraw-Hill, 2016. Chapter 2, §2.5, “Resistance, Resistivity, Conductivity,” printed pages 23–24; §2.12, “Ohm's Law and Resistors,” printed pages 50–61. User-provided textbook PDF.")

# Add the required common-mistakes section if it is not already present.
if "## Common Mistakes" not in s:
    block = """## Common Mistakes

1. **Using the supply voltage instead of the component voltage:** use the actual voltage drop across the resistor.
2. **Mixing amperes and milliamperes:** convert units before substituting into equations.
3. **Treating every component as ohmic:** LEDs and diodes have nonlinear current-voltage characteristics.
4. **Forgetting resistor power:** calculate dissipation and check derating, working voltage, and temperature.
5. **Connecting an ammeter in parallel:** an ammeter belongs in series with the branch.
6. **Measuring resistance on a powered circuit:** remove power and safely discharge capacitors first.
7. **Assuming a voltage divider can power any load:** load current changes the output voltage; calculate the loaded divider when necessary.

"""
    s = s.replace("## Key Points\n", block + "## Key Points\n")

# Rebuild Contents from the actual level-two headings, excluding the Contents section itself.
headings = re.findall(r"^## (.+)$", s, flags=re.M)
headings = [h for h in headings if h != "Contents"]
contents = "**Contents:** " + " · ".join(f"[[#{h}]]" for h in headings)
s = re.sub(r"^\*\*Contents:\*\*.*$", contents, s, count=1, flags=re.M)

p.write_text(s, encoding="utf-8")
print("Updated:", p)
print("Decorative emoji headings remaining:", sum(x in s for x in ["🖼️", "📘"]))
print("Common Mistakes section:", "## Common Mistakes" in s)
print("digital-electronics tag:", "  - digital-electronics" in s)
print("Contents entries:", len(headings))
print("Level-2 headings:", len(re.findall(r"^## ", s, flags=re.M)))
