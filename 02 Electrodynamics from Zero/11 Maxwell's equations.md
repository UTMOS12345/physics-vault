---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Everything so far fits into four laws. One of them, Ampère's law, has a hole that shows up when a capacitor charges. Maxwell's fix, the displacement current, makes the laws symmetric: a changing $B$ makes $E$, and a changing $E$ makes $B$. That symmetry is what makes light possible.
>

## Everything in four laws

| Law             | In words                                             | Formula                                                          | Ch.   |
|:----------------|:-----------------------------------------------------|:-----------------------------------------------------------------|:------|
| Gauss ($E$)     | charges are where $E$ lines start and end            | $\oint\vec E\cdot d\vec S=Q/\varepsilon_0$                       | 3     |
| Gauss ($B$)     | no magnetic charges: $B$ lines always close          | $\oint\vec B\cdot d\vec S=0$                                     | 8     |
| Faraday         | a changing $B$ makes a circulating $E$               | $\oint\vec E\cdot d\vec l=-d\Phi_B/dt$                           | 10    |
| Ampère–Maxwell | currents *and* a changing $E$ make a circulating $B$ | $\oint\vec B\cdot d\vec l=\mu_0I+\mu_0\varepsilon_0\,d\Phi_E/dt$ | 8, 11 |

Add the Lorentz force $\vec F=q(\vec E+\vec v\times\vec B)$ (Chapter 9) for how fields push charges. Coulomb's law is Gauss's law for one point charge; Biot–Savart is Ampère's law worked out piece by piece.

## The hole in Ampère's law

Charge a capacitor through a wire and draw a loop round the wire. Stretch a surface across the loop. If the surface cuts the wire, current $I$ passes through it. If it bulges out to pass *between the plates*, no charge crosses it. Same loop, two different answers: the old law cannot be right.

## Maxwell's fix: the displacement current

Between the plates no charge moves, but the electric field grows. Maxwell counted a changing electric flux as a kind of current: 
$$
I_d=\varepsilon_0\frac{d\Phi_E}{dt}.
$$
 **Check that it works.** Between the plates $E=q/(\varepsilon_0S)$, so $\Phi_E=ES=q/\varepsilon_0$ and $I_d=dq/dt=I$. The displacement current continues the real current across the gap exactly, so both surfaces now give the same answer.

> [!example] Worked problem 11.1: the magnetic field inside a charging capacitor
>
> *Circular plates of radius $R=5\,\mathrm{cm}$ are charged by a current $I=2\,\mathrm{A}$. Find $B$ between the plates at $r=2.5\,\mathrm{cm}$ from the axis.*
>
> **Picture.** The plates seen face on, a circle of radius $r$, $B$ running round it (right-hand grip, thumb along the current).
>
> **Physics.** The field between the plates is uniform, so a circle of radius $r$ encloses the fraction $r^2/R^2$ of the electric flux, and so of the displacement current.
>
> **Solve.** 
> $$
> B\cdot2\pi r=\mu_0I\frac{r^2}{R^2}\ \Rightarrow\ B=\frac{\mu_0Ir}{2\pi R^2}=\frac{4\pi\cdot10^{-7}\cdot2\cdot0.025}{2\pi\cdot0.05^2}=\boxed{4\cdot 10^{-6}\,\mathrm{T}}.
> $$
>
>
> **Check.** Outside the plates ($r>R$) the circle encloses all of $I_d=I$, so $B=\mu_0I/(2\pi r)$: exactly the field of the wire, as if the current never stopped. Inside, the formula matches a thick wire (Chapter 8).
>

> [!example] Worked problem 11.2: displacement current from a growing field
>
> *Between capacitor plates of area $0.02\,\mathrm{m^2}$ the field grows at $10^{12}\,\mathrm{V/(m\,s)}$. Find the displacement current.* 
> $$
> I_d=\varepsilon_0S\frac{dE}{dt}=8.85\cdot10^{-12}\cdot0.02\cdot10^{12}=\boxed{0.18\,\mathrm{A}}.
> $$
>  Because $\varepsilon_0$ is so small, only very fast changes matter. That is why the effect shows up mainly in radio waves and light.
>

## The payoff

Faraday: a changing $B$ makes $E$. Ampère–Maxwell: a changing $E$ makes $B$. Each keeps the other going, with no charges or currents at all. Maxwell calculated the speed of this self-sustaining disturbance: $1/\sqrt{\mu_0\varepsilon_0}=3\cdot10^8\,\mathrm{m/s}$, the measured speed of light. Light is an electromagnetic wave (Chapter 12).

> [!question] Practice (solutions at the end)
>
> 1.  A $1\,\mathrm{nF}$ capacitor is charged at a constant rate so that its voltage rises by $10^6\,\mathrm{V}$ every second. Find the displacement current between its plates.
>


---
[[10 Induction|← 10 Induction]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[12 Electromagnetic waves|12 Electromagnetic waves →]]
