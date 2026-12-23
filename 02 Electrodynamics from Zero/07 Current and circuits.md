---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Connect the two plates of a capacitor with a wire and charge flows: that is a current. In a circuit the field inside the wires keeps charges drifting, energy flows from the source into resistors, and two rules (junctions and loops) solve every network. Capacitors in circuits bring in time: charging takes about $RC$ seconds.
>

## Current, resistance, Ohm's law

$$
I=\frac{dq}{dt},\qquad I=nqvS,\qquad R=\rho\frac lS,\qquad U=IR,\qquad P=UI=I^2R=\frac{U^2}{R}.
$$
 Here $n$ is the number of free charges per m$^3$, $v$ their drift speed and $S$ the cross-section. Resistance grows with temperature in metals: $R=R_0(1+\alpha t)$. Stretching a wire $n$ times longer (same volume) makes it $n$ times thinner, so $R$ grows $n^2$ times.

> [!example] Worked problem 7.1: how fast do electrons move?
>
> *A copper wire of cross-section $1\,\mathrm{mm^2}$ carries $1\,\mathrm{A}$; copper has $n=8.5\cdot10^{28}$ free electrons per m$^3$. Find the drift speed.* 
> $$
> v=\frac{I}{neS}=\frac{1}{8.5\cdot10^{28}\cdot1.6\cdot10^{-19}\cdot10^{-6}}=\boxed{7\cdot 10^{-5}\,\mathrm{m/s}\approx 0.07\,\mathrm{mm/s}}.
> $$
>  **Meaning:** electrons crawl, yet a lamp lights instantly. The *field* travels along the wire at nearly the speed of light and pushes all the electrons at once, like water in a full pipe.
>

## Sources

A source has an EMF $\mathcal E$ (the work it does per coulomb) and an internal resistance $r$: 
$$
I=\frac{\mathcal E}{R+r},\qquad U_{\rm terminals}=\mathcal E-Ir,\qquad \eta=\frac{R}{R+r}.
$$

-   **Maximum power** into the load at $R=r$: $P_{\max}=\mathcal E^2/(4r)$, with efficiency only $50\%$. Proof by AM–GM: $P=\dfrac{\mathcal E^2R}{(R+r)^2}$ and $\dfrac{(R+r)^2}{R}=R+2r+\dfrac{r^2}{R}\ge4r$.

-   Two loads $R_1$, $R_2$ get equal power when $r^2=R_1R_2$.

-   Short circuit: $I=\mathcal E/r$.

## Kirchhoff's rules

> [!tip] What to draw
>
> 1.  A current arrow in every branch. Guess the directions; a negative answer just means the current flows the other way.
>
> 2.  **Junctions:** current in $=$ current out.
>
> 3.  **Loops:** going round any closed loop, the EMFs add up to the $IR$ drops (an $IR$ term counts as $+$ when you walk along your arrow).
>
> 4.  Faster with two nodes: call the node voltage $V$ and write every branch current as $(\mathcal E-V)/r$.
>

> [!example] Worked problem 7.2: two batteries in parallel
>
> *$\mathcal E_1=12\,\mathrm{V}$ ($r_1=1\,\mathrm{\Omega}$) and $\mathcal E_2=6\,\mathrm{V}$ ($r_2=1\,\mathrm{\Omega}$) are connected in parallel across $R=4\,\mathrm{\Omega}$. Find all currents.*
>
> **Picture.** Two nodes, top and bottom. Take the bottom as $0\,\mathrm{V}$ and call the top $V$. Branch currents flowing up into the top node: $(12-V)/1$ and $(6-V)/1$; current flowing down through $R$: $V/4$.
>
> **Junction.** $(12-V)+(6-V)=\dfrac V4$, so $18=2.25V$ and $V=8\,\mathrm{V}$.
>
> **Currents.** $I_R=\boxed{2\,\mathrm{A}}$, $I_1=12-8=\boxed{4\,\mathrm{A}}$, $I_2=6-8=\boxed{-2\,\mathrm{A}}$.
>
> **Meaning.** The minus sign means the $6\,\mathrm{V}$ battery is being **charged** by the $12\,\mathrm{V}$ one: current flows into its $+$ terminal. Examiners love this question.
>

## Symmetry tricks

-   **Points at equal potential** can be joined, or a resistor between them removed: no current flows between them. Balanced bridge: $R_1/R_2=R_3/R_4$.

-   **Infinite chains:** adding one more cell does not change the total, so write an equation for it. The ladder (series $r$, rung $r$) gives $R=r+\dfrac{rR}{r+R}$, so $R=\dfrac{1+\sqrt5}{2}\,r$.

-   **Cube** of 12 equal resistors across the body diagonal: the current $I$ splits into 3 equal parts, then 6, then joins as 3, so $U=\left(\frac I3+\frac I6+\frac I3\right)r$ and $R=\tfrac56r$.

-   **Diodes:** an ideal diode is a wire one way and a break the other. Redraw the circuit for each direction of the voltage.

## Charging a capacitor: RC

Through $R$ from $\mathcal E$, starting empty, the loop rule gives $\mathcal E=IR+q/C$ with $I=dq/dt$. The solution: 
$$
q=C\mathcal E\left(1-e^{-t/RC}\right),\qquad I=\frac{\mathcal E}{R}e^{-t/RC},\qquad \tau=RC.
$$
 It is the same equation as a boat with drag ($m\,dv/dt=F-kv$): fast at first, then slowly approaching the final value. Discharging: $q=q_0e^{-t/RC}$.

> [!example] Worked problem 7.3: RC charging and the missing half
>
> *$C=100\,\mathrm{\mu F}$ charges through $R=10\,\mathrm{k\Omega}$ from $\mathcal E=10\,\mathrm{V}$. Find the time constant, the voltage after $2\,\mathrm{s}$, and the energy balance at the end.*
>
> **Solve.** $\tau=RC=\boxed{1\,\mathrm{s}}$. $U_C=10(1-e^{-2})=\boxed{8.6\,\mathrm{V}}$.
>
> **Energy.** At the end the capacitor holds $\tfrac12C\mathcal E^2=5\,\mathrm{mJ}$. The battery moved $q=C\mathcal E$ through $\mathcal E$, supplying $C\mathcal E^2=10\,\mathrm{mJ}$. So $\boxed{5\,\mathrm{mJ}}$ was turned into heat in $R$, *whatever the value of $R$*. Half is always lost when charging from a fixed voltage.
>

> [!warning] Traps
>
> -   Ideal ammeter: zero resistance, in series. Ideal voltmeter: infinite resistance, in parallel.
>
> -   Maximum power is not maximum efficiency.
>
> -   A capacitor in a DC circuit at steady state passes no current: remove its branch, find the current, then its voltage.
>

> [!question] Practice (solutions at the end)
>
> 1.  A source of $9\,\mathrm{V}$ with $r=1.5\,\mathrm{\Omega}$ drives a variable resistor. Find $R$ for maximum power, that power and the efficiency. What $R$ gives $90\%$ efficiency, and what power then?
>
> 2.  In worked problem 7.2, what value of $R$ would make the $6\,\mathrm{V}$ battery carry no current?
>


---
[[06 Capacitors|← 06 Capacitors]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[08 Magnetic field of currents|08 Magnetic field of currents →]]
