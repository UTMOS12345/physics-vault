---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Chapter 11 ended with fields that keep each other going. That travelling pair is an electromagnetic wave: radio, light and X-rays are all the same wave with different wavelengths. Waves carry energy and momentum, so light heats things and pushes on them.
>

## The wave

$$
c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}=3\cdot10^8\,\mathrm{m/s},\qquad v=\frac cn,\qquad c=\lambda f,\qquad E=cB.
$$

![[ed12-fig1.png]]

-   **Transverse:** $\vec E$, $\vec B$ and the direction of travel are mutually perpendicular; the wave moves along $\vec E\times\vec B$.

-   $E$ and $B$ oscillate **in step** (in phase), not a quarter period apart.

-   Entering a medium, the frequency stays the same and the wavelength shrinks: $\lambda=\lambda_0/n$.

-   **What makes waves:** any *accelerating* charge. A charge at rest gives only $E$, a steady current only $B$; oscillating electrons in an antenna radiate.

## Energy, intensity and pressure

$$
u=\varepsilon_0E^2\ \text{(half in $E$, half in $B$)},\qquad I=\tfrac12c\varepsilon_0E_0^2,\qquad I_{\rm point\ source}=\frac{P}{4\pi r^2}.
$$
 A wave carrying energy $U$ also carries momentum $U/c$, so light exerts pressure: 
$$
p_{\rm rad}=\frac Ic\ \text{(absorbed)},\qquad p_{\rm rad}=\frac{2I}{c}\ \text{(reflected)}.
$$

> [!example] Worked problem 12.1: sunlight
>
> *At Earth, sunlight has $I=1360\,\mathrm{W/m^2}$. Find the field amplitudes and the pressure on a black surface. What force acts on a reflecting solar sail of $1000\,\mathrm{m^2}$?* 
> $$
> E_0=\sqrt{\frac{2I}{c\varepsilon_0}}=\boxed{1.0\,\mathrm{kV/m}},\qquad B_0=\frac{E_0}{c}=\boxed{3.4\,\mathrm{\mu T}},\qquad p=\frac Ic=\boxed{4.5\,\mathrm{\mu Pa}},\qquad F=\frac{2IS}{c}=\boxed{9\,\mathrm{mN}}.
> $$
>  Tiny, but it never stops: in a year it changes a light sail's speed considerably.
>

> [!example] Worked problem 12.2: a light bulb
>
> *A $100\,\mathrm{W}$ lamp radiates evenly in all directions. Find the intensity and the field amplitude $2\,\mathrm{m}$ away.* 
> $$
> I=\frac{P}{4\pi r^2}=\frac{100}{4\pi\cdot4}=2.0\,\mathrm{W/m^2},\qquad E_0=\sqrt{\frac{2I}{c\varepsilon_0}}=\boxed{39\,\mathrm{V/m}}.
> $$
>  Double the distance and $I$ falls four times, $E_0$ two times.
>

## Polarisation

-   **Malus's law:** light polarised at angle $\theta$ to a polariser's axis passes with $I=I_0\cos^2\theta$. Unpolarised light loses half at the first polariser.

-   **Brewster's angle:** at this angle of incidence the reflected light is completely polarised. Then the reflected and refracted rays are at $90^\circ$, so $\sin\theta_{\rm refr}=\cos\theta_B$, and Snell's law $n_1\sin\theta_B=n_2\sin\theta_{\rm refr}$ becomes 
$$
\tan\theta_B=\frac{n_2}{n_1}\qquad(\text{air to glass } 1.5:\ 56.3^\circ;\ \text{water to glass}:\ 48.4^\circ).
$$
 Polarising sunglasses block this glare.

> [!example] Worked problem 12.3: three polarisers
>
> *Unpolarised light of intensity $I_0$ passes polarisers at $0^\circ$, $45^\circ$ and $90^\circ$. What comes out? What if the middle one is removed?*
>
> **Solve.** After the first: $I_0/2$. After the second: $\tfrac{I_0}{2}\cos^245^\circ=I_0/4$. After the third: $\tfrac{I_0}{4}\cos^245^\circ=\boxed{I_0/8}$.
>
> **Without the middle one.** $0^\circ$ then $90^\circ$: $\cos^290^\circ=0$, **nothing** gets through. Adding a filter lets more light through: a favourite trick question.
>

## The spectrum

| Band        | Wavelength                             |
|:------------|:---------------------------------------|
| radio       | above $1\,\mathrm{m}$                  |
| microwave   | $1\,\mathrm{mm}$ to $1\,\mathrm{m}$    |
| infrared    | $700\,\mathrm{nm}$ to $1\,\mathrm{mm}$ |
| visible     | $400$ to $700\,\mathrm{nm}$            |
| ultraviolet | $10$ to $400\,\mathrm{nm}$             |
| X-rays      | $0.01$ to $10\,\mathrm{nm}$            |
| gamma rays  | below $0.01\,\mathrm{nm}$              |

Each photon carries energy $hf=hc/\lambda$: that is where quantum physics begins.

> [!warning] Traps
>
> -   $E$ and $B$ are in phase.
>
> -   Frequency does not change at a boundary; wavelength does.
>
> -   A mirror feels $2I/c$, a black surface $I/c$.
>

> [!question] Practice (solutions at the end)
>
> 1.  A $100\,\mathrm{MHz}$ radio wave: its wavelength in air, and its speed and wavelength in glass with $n=1.5$.
>
> 2.  A $5\,\mathrm{mW}$ laser is focused on a black spot of $1\,\mathrm{mm^2}$. Find the intensity, $E_0$ and the force on the spot.
>


---
[[11 Maxwell's equations|← 11 Maxwell's equations]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[13 Fast charges|13 Fast charges →]]
