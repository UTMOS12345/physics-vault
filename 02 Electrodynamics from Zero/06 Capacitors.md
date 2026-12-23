---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> A capacitor is two conductors holding $+q$ and $-q$: the cleanest place to use Gauss's law (Chapter 3) and energy (Chapter 4) together. One question decides almost every capacitor problem: **is it connected to the battery (U fixed) or disconnected (q fixed)?**
>

## Capacitance

$$
C=\frac qU\ [\mathrm F],\qquad C_{\rm plates}=\frac{\varepsilon\varepsilon_0S}{d},\qquad C_{\rm sphere}=4\pi\varepsilon_0R.
$$
 **Where the plate formula comes from.** Gauss: between the plates $E=\sigma/\varepsilon_0=q/(\varepsilon_0S)$. The voltage is field times gap, $U=Ed=qd/(\varepsilon_0S)$, so $C=q/U=\varepsilon_0S/d$. A dielectric weakens the field by $\varepsilon$ (its molecules line up and partly cancel it), so $C$ grows by $\varepsilon$.

## Combining

| Connection | Same on each | Adds up  | Formula           |
|:-----------|:-------------|:---------|:------------------|
| parallel   | voltage $U$  | charges  | $C=C_1+C_2$       |
| series     | charge $q$   | voltages | $1/C=1/C_1+1/C_2$ |

In series the smallest capacitor takes the largest voltage, so it breaks down first.

## Energy

$$
W=\frac{qU}{2}=\frac{CU^2}{2}=\frac{q^2}{2C},\qquad w=\frac{\varepsilon\varepsilon_0E^2}{2}\ [\mathrm{J/m^3}].
$$
 **Why $\tfrac12$?** Charging moves charge across a voltage that grows from $0$ to $U$; on average it crosses $U/2$. The energy lives in the field between the plates (density $w$).

## The key question: connected or disconnected?

| Change                             | Disconnected ($q$ fixed)                     | Connected ($U$ fixed)                                                      |
|:-----------------------------------|:---------------------------------------------|:---------------------------------------------------------------------------|
| gap $d$ doubled                    | $C\div2$, $U\times2$, $E$ same, $W\times2$   | $C\div2$, $q\div2$, $E\div2$, $W\div2$                                     |
| dielectric $\varepsilon$ filled in | $C\times\varepsilon$, $U,E,W\div\varepsilon$ | $C\times\varepsilon$, $q\times\varepsilon$, $E$ same, $W\times\varepsilon$ |

**Forces from energy (virtual work).** With $q$ fixed the capacitor's own energy pays for the work: $F=-dW/dx$. With $U$ fixed the battery supplies $U^2dC$, half is stored, half does work: $F=+\dfrac{U^2}{2}\dfrac{dC}{dx}$. Both always pull toward *larger capacitance*: plates attract, and a dielectric is sucked in. The attraction between plates is $F=\dfrac{q^2}{2\varepsilon_0S}$: each plate feels only the *other* plate's field, $\sigma/(2\varepsilon_0)$.

> [!example] Worked problem 6.1: the basics
>
> *Plates of $0.01\,\mathrm{m^2}$, $1\,\mathrm{mm}$ apart, at $100\,\mathrm{V}$. Find $C$, $q$, $E$ and $W$.* 
> $$
> C=\frac{\varepsilon_0S}{d}=\boxed{88.5\,\mathrm{pF}},\quad q=CU=\boxed{8.85\,\mathrm{nC}},\quad E=\frac Ud=\boxed{10^5\,\mathrm{V/m}},\quad W=\frac{CU^2}{2}=\boxed{0.44\,\mathrm{\mu J}}.
> $$
>
>

> [!example] Worked problem 6.2: sharing charge loses energy
>
> *A $2\,\mathrm{\mu F}$ capacitor charged to $100\,\mathrm{V}$ is connected to an identical uncharged one. Find the final voltage and the energy lost.*
>
> **Physics.** Charge flows until both are at the same voltage. **Charge is conserved**; energy is not (it becomes heat in the wires and radio waves).
>
> **Solve.** $q=200\,\mathrm{\mu C}$ on $4\,\mathrm{\mu F}$ in total: $U=\boxed{50\,\mathrm{V}}$. Energy before $\tfrac12\cdot2\cdot10^{-6}\cdot100^2=10\,\mathrm{mJ}$; after $2\cdot\tfrac12\cdot2\cdot10^{-6}\cdot50^2=5\,\mathrm{mJ}$: $\boxed{5\,\mathrm{mJ}\text{ lost, half}}$.
>
> **General.** Loss $=\dfrac{C_1C_2U^2}{2(C_1+C_2)}$, whatever the wire's resistance.
>

> [!example] Worked problem 6.3: a slab inside the gap
>
> *A dielectric slab of permittivity $\varepsilon$ and thickness $t<d$ lies flat inside a plate capacitor (plate area $S$, gap $d$). Find $C$.*
>
> **Picture.** Layers stacked from one plate to the other: an air layer of thickness $d-t$ and the slab $t$. Stacked layers carry the same charge, so they are capacitors in **series**.
>
> **Solve.** 
> $$
> \frac1C=\frac{d-t}{\varepsilon_0S}+\frac{t}{\varepsilon\varepsilon_0S}\quad\Rightarrow\quad C=\boxed{\frac{\varepsilon_0S}{(d-t)+t/\varepsilon}}.
> $$
>
>
> **Check.** $t=0$ gives $\varepsilon_0S/d$; $t=d$ gives $\varepsilon\varepsilon_0S/d$. A metal slab ($\varepsilon\to\infty$) simply shortens the gap to $d-t$. Pieces side by side (each covering part of the area) are in **parallel** instead.
>

> [!example] Worked problem 6.4: the falling plate (Uzbek regional test)
>
> *A plate capacitor ($S=0.01\,\mathrm{m^2}$, gap $h=1\,\mathrm{mm}$) is charged to $U=1000\,\mathrm{V}$ and disconnected. Its upper plate (mass $4.4\,\mathrm{g}$) is released. Find its speed when it hits the lower plate ($g=10$).*
>
> **Physics.** Disconnected, so $q$ stays fixed, and the attraction $q^2/(2\varepsilon_0S)$ is *constant* while the plate falls. Gravity and attraction both pull down.
>
> **Solve.** $q=\dfrac{\varepsilon_0SU}{h}=8.85\cdot10^{-8}\,\mathrm{C}$, $F=\dfrac{q^2}{2\varepsilon_0S}=0.044\,\mathrm{N}$. Energy: $\tfrac12mv^2=(mg+F)h$: 
> $$
> v=\sqrt{\frac{2(0.044+0.044)\cdot10^{-3}}{0.0044}}=\boxed{0.2\,\mathrm{m/s}}.
> $$
>
>

> [!example] Worked problem 6.5: a dielectric bar pulled in (Uzbek regional 2022, problem 4)
>
> *A dielectric bar ($b\times b\times d$, permittivity $\varepsilon$, density $\rho$) sits half inside a capacitor with $b\times b$ plates a distance $d$ apart, held at voltage $U$. Released without friction, how does it move?*
>
> **Chain.** With the bar a length $x$ inside, the capacitor is two capacitors in parallel: $C(x)=\dfrac{\varepsilon_0b}{d}\big[(b-x)+\varepsilon x\big]$, so $\dfrac{dC}{dx}=\dfrac{\varepsilon_0b(\varepsilon-1)}{d}$.
>
> **Force.** $U$ fixed: $F=\dfrac{U^2}{2}\dfrac{dC}{dx}=\dfrac{\varepsilon_0b(\varepsilon-1)U^2}{2d}$, **constant**. Mass $m=\rho b^2d$, so 
> $$
> a=\boxed{\frac{\varepsilon_0(\varepsilon-1)U^2}{2\rho\,b\,d^2}}.
> $$
>
>
> **Motion.** Uniform acceleration over the remaining $b/2$ to $v_{\max}=\sqrt{ab}$; then, as the bar starts leaving on the far side, the force reverses and brakes it uniformly. It oscillates, but not harmonically: $v(t)$ is a triangle wave with period $4\sqrt{b/a}$.
>

> [!warning] Traps
>
> -   Decide "connected or disconnected" before anything else.
>
> -   Field between plates $\sigma/\varepsilon_0$; force on one plate uses $\sigma/(2\varepsilon_0)$.
>
> -   In charge sharing, conserve charge, not energy.
>

> [!question] Practice (solutions at the end)
>
> 1.  Capacitors of $2$, $3$ and $6\,\mathrm{\mu F}$: find the total in series and in parallel, and the charge on each in series across $12\,\mathrm{V}$.
>
> 2.  A plate capacitor is half filled with dielectric $\varepsilon=3$, (a) as a layer covering the whole plate area to half the gap, (b) filling the whole gap over half the area. Compare each with the empty capacitance $C_0$.
>


---
[[05 Conductors and image charges|← 05 Conductors and image charges]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[07 Current and circuits|07 Current and circuits →]]
