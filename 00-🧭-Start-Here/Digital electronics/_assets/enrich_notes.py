from pathlib import Path
base=Path("/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
items=[
(base/'01 Fundamentals/Law/Ohms Law.md','_assets/ohms-law-measurement.svg',r"""
## 🖼️ Circuit Diagram: Measuring Ohm's Law

![Ohm's Law measurement circuit: ammeter in series and voltmeter in parallel](../../_assets/ohms-law-measurement.svg)

> [!important] Reading the circuit
> - The **ammeter (A)** is in series, so branch current passes through it.
> - The **voltmeter (V)** is in parallel across the resistor.
> - Calculate resistance using $R=V/I$.
> - Use a low-voltage, current-limited supply for experiments.

## 📘 Textbook connection: resistor networks

The textbook develops Ohm's law into practical circuit analysis: resistor power ratings, parallel networks, series networks, circuit reduction, and multiple voltage dividers.

### Voltage-divider circuit

For two series resistors connected across an input supply, the output is measured across the lower resistor:

$$
V_{out}=V_{in}\frac{R_2}{R_1+R_2}
$$

> [!example] Divider calculation
> Let $V_{in}=12\,V$, $R_1=2\,k\Omega$, and $R_2=1\,k\Omega$.
>
> $V_{out}=12\times\frac{1}{2+1}=4\,V$.
>
> This is the unloaded ideal result. A load changes the effective lower resistance and therefore changes $V_{out}$.

### Resistor network rules

- **Series:** same current through each resistor; $R_T=R_1+R_2+\cdots$.
- **Parallel:** same voltage across each branch; reciprocal resistances add.
- **Power rating:** check derating, maximum working voltage, pulse rating, and ambient temperature.
- **Circuit reduction:** simplify series and parallel groups before calculating total current and branch values.

> [!warning] Practical design
> A divider is suitable for signal scaling or biasing only when output loading and source impedance are acceptable. Do not use a simple divider as a power supply for a significant or varying load.

> [!info] Book reference
> *Practical Electronics for Inventors*, 4th ed., Chapter 2, §2.12, “Ohm's Law and Resistors,” pp. 50–61. The diagram above is an original study illustration.
"""),
(base/'05 Components/01.Resistor.md','_assets/resistor-circuit-guide.svg',r"""
## 🖼️ Practical resistor circuit diagrams

![Resistor applications: LED current limiting and voltage divider](../../_assets/resistor-circuit-guide.svg)

> [!tip] Read the circuits
> - **LED current limiting:** resistor in series with the LED; calculate $R=(V_S-V_F)/I_{LED}$.
> - **Voltage divider:** two series resistors create an output at their junction. Measure output across $R_2$.

## 🔧 More practical applications

### Pull-up resistor

A pull-up resistor connects a digital input to its logic supply. With the switch open, the input is held HIGH. When the switch closes to ground, the input becomes LOW.

~~~mermaid
flowchart TD
    VCC["3.3 V"] --> R["Pull-up resistor"]
    R --> NODE["GPIO input"]
    NODE --> SW["Push button"]
    SW --> GND["GND"]
~~~

Select the resistance using the microcontroller input specifications and connected device requirements. Internal pull-up values are device-dependent.

### Potentiometer as a voltage divider

A potentiometer has two end terminals and a movable wiper. Connect the ends across a supply and use the wiper as an adjustable output. The textbook distinguishes this three-terminal voltage-divider use from a two-terminal variable-resistance use.

~~~mermaid
flowchart LR
    VCC["VCC"] --> A["Potentiometer end A"]
    A --> TRACK["Resistive track"]
    TRACK --> B["Potentiometer end B"]
    W["Wiper"] --> OUT["Adjustable Vout"]
    GND["GND"] --> B
~~~

> [!warning] Potentiometer ratings
> Do not exceed voltage, power, or wiper-current ratings. Its power rating assumes heat is distributed over the resistive element; using only a small portion can cause local overheating.

### Component-selection checklist

- Resistance value and tolerance
- Rated power and derating at operating temperature
- Maximum working voltage
- Pulse/surge capability where relevant
- Temperature coefficient (TCR)
- Package size, mounting, and environmental conditions

> [!info] Book reference
> *Practical Electronics for Inventors*, 4th ed., Chapter 2, §2.12, pp. 50–61; Chapter 3, §3.5, pp. 299–323. Circuit illustrations in this note are original redraws for study.
"""),
(base/'05 Components/02.Capacitor.md','_assets/capacitor-circuit-guide.svg',r"""
## 🖼️ Capacitor circuit diagrams

![Capacitor applications: AC coupling, supply decoupling and RC timing](../../_assets/capacitor-circuit-guide.svg)

> [!important] Two placements, two jobs
> - **Coupling:** capacitor in series with a signal path. It blocks steady DC while allowing changing signal components to pass.
> - **Decoupling/bypass:** capacitor in parallel between supply and ground. It provides a local path for supply noise and transient current.
> - **RC timing:** a resistor controls how quickly capacitor voltage changes.

## 🔌 Practical capacitor circuits

### 1. AC coupling

A series capacitor connects signal stages while preventing the DC bias of one stage from directly shifting the next stage. Choose its value for the signal frequency range and the input resistance of the following stage.

For a simple first-order high-pass network with a resistive load:

$$
f_c=\frac{1}{2\pi RC}
$$

Below cutoff frequency, attenuation increases. The actual response depends on both stage impedances.

### 2. Supply decoupling

Connect a suitable capacitor from the IC supply rail to ground, physically close to the IC supply and ground pins. Keep the connection short. A common starting point for a digital IC is a 100 nF ceramic capacitor, but the exact value, dielectric, voltage rating, and placement must follow the IC datasheet and PCB design.

~~~mermaid
flowchart LR
    VCC["Supply rail"] --> IC["IC VDD"]
    VCC --> C["Decoupling capacitor"]
    C --> GND["Ground"]
    IC --> GND
~~~

The textbook discusses combining different capacitor values for different transient-frequency ranges. Treat those as design examples, not universal mandatory values.

### 3. RC timing example

Let $R=10\,k\Omega$ and $C=100\,\mu F$:

$$
\tau=RC=10{,}000\times100\times10^{-6}=1\,s
$$

After one time constant, the charging capacitor reaches about 63.2% of its final voltage. After about five time constants, it is near its final value for many practical purposes.

### 4. Power-supply smoothing

A capacitor after a rectifier stores charge near waveform peaks and supplies the load as the input falls between peaks. The remaining variation is ripple. Selection must consider capacitance, ripple-current rating, ESR, voltage rating, load current, and rectifier frequency.

> [!warning] Real capacitors are not ideal
> Check tolerance, voltage rating, polarity, leakage, ESR, ripple-current rating, temperature range, and frequency behavior. A polarized electrolytic capacitor must be connected with correct polarity. Never use an ordinary capacitor directly across mains.

> [!info] Book reference
> *Practical Electronics for Inventors*, 4th ed., Chapter 3, §3.6, pp. 324–349: capacitance, coupling, bypassing/decoupling, capacitor selection and placement, RC timing, ripple filtering, and arc suppression. Diagrams in this note are original study illustrations.
""")
]
for path,asset,section in items:
    text=path.read_text()
    if asset not in text:
        pos=text.find('**Contents:**')
        if pos!=-1: text=text[:pos]+section.strip()+'\n\n'+text[pos:]
        else: text+='\n\n'+section.strip()+'\n'
        path.write_text(text)
cap=base/'05 Components/02.Capacitor.md'
s=cap.read_text().replace('- [[02.Capacitor]]','- [[Ohms Law]]')
cap.write_text(s)
print('Updated three notes and removed capacitor self-link.')
