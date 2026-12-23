---
tags: [g-2, research-paper]
---

## Why 3.094 GeV/$c$: the electric field must not turn the spin

A pure magnetic field cannot hold the beam vertically, so the ring adds **electrostatic quadrupoles (ESQ)**: charged plates whose electric field pushes muons back toward the middle. But an electric field also turns a moving spin. With both fields, 
$$
\omega_a=\frac em\Big[a_\mu B-\Big(a_\mu-\frac1{\gamma^2-1}\Big)\frac{\vec\beta\times\vec E}{c}\Big].
$$
 Choose $\gamma$ so that the bracket in front of $E$ is zero: 
$$
\begin{gathered}
a_\mu=\frac1{\gamma^2-1}\ \Rightarrow\ \gamma=\sqrt{1+\frac1{a_\mu}}=29.30\\ p=mc\sqrt{\gamma^2-1}=\frac{mc}{\sqrt{a_\mu}}=\frac{105.66\,\mathrm{MeV}}{\sqrt{1.16592\times10^{-3}}}\cdot\frac1c=3.094\,\mathrm{GeV}/c
\end{gathered}
$$
 This is the paper's "design storage momentum of 3.1 GeV/$c$" and "At the design momentum, the contributions ... from the electric fields in the ESQ cancel" (page 3).

**Ring size.** From $p=eBR$: $B=p/(eR)=3.094\times10^9\,\mathrm{eV}/(c\cdot7.112\,\mathrm{m})=1.4513\,\mathrm{T}$, the paper's "1.45 T". Note that the magic momentum is fixed by $a_\mu$ alone; a stronger magnet would only make the ring smaller ($R=3.44\,\mathrm{m}$ at $3\,\mathrm{T}$).

## Time dilation is what makes the experiment possible

At rest a muon lives $\tau_\mu=2.197\,\mathrm{\mu s}$. In the ring: 
$$
\gamma\tau_\mu=29.30\times2.197\,\mathrm{\mu s}=64.4\,\mathrm{\mu s}\quad(\text{Eq.~3: ``}\approx64.4\,\mathrm{\mu s}\text{''}).
$$
 In one dilated lifetime a muon makes 432 laps, travels 19.3 km and shows 14.7 wiggles. *Without* time dilation it would show only half a wiggle before decaying: the experiment would be impossible.

## Focusing, betatron oscillations and the CBO

Muons slightly off the ideal orbit oscillate around it ("betatron" motion). The strength of the focusing is described by the **field index** $n=0.108$ (Table IV). The oscillation frequencies, as fractions of the lap frequency, are 
$$
\nu_x=\sqrt{1-n}=0.944\ (\text{radial}),\qquad \nu_y=\sqrt n=0.329\ (\text{vertical}).
$$
 The calorimeters see the beam once per lap, so fast motions show up "aliased" (like a wagon wheel in a film): 
$$
f_{\text{CBO}}=f_c(1-\nu_x)=0.372\,\mathrm{MHz},\qquad f_y=f_c\nu_y=2.20\,\mathrm{MHz},\qquad f_{VW}=f_c(1-2\nu_y)=2.30\,\mathrm{MHz}.
$$
 These are the peaks in Fig. 1. **CBO** (coherent betatron oscillation) means the *whole* beam sloshes together, because the beam enters through a narrow aperture and does not match the ring's acceptance. A sloshing beam changes how efficiently the calorimeters catch positrons, which can fake or distort the wiggle.

**The rf system (new in Run-5/6).** About 1 kV of modulation on the ESQ voltage, tuned to the CBO frequency, for the first 6 $\mu$s, pushes out of phase and damps the CBO by more than a factor of 5. Leaving CBO terms out of the fit shifts $\omega_a$ by 0.8 ppm without rf but only 0.1 ppm with rf (End Matter, page 12). It also centers the beam, which lowers $C_e$ from 387 ppb to 318–382 ppb.

## Kicker

Muons enter off the ideal orbit; a fast **kicker** magnet (161 kV, Table IV) gives them a sideways push onto it during their first lap. Its fast pulse induces eddy currents in nearby metal (Faraday's law), which leave a small transient field: that is the $B_k$ correction.

---
[[03 The central trick - two clocks in one magnet|← previous]]  ·  [[Muon g-2 paper from zero|Index]]  ·  [[05 Seeing the spin - parity violation and the wiggle|next →]]
