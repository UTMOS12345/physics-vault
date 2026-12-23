---
tags: [g-2, research-paper]
---

## Polarised muons in, positrons out

The muons come from pion decays, $\pi^+\to\mu^+\nu_\mu$. Because the weak interaction violates parity (the neutrino is always left-handed), the muons come out **polarised**: their spins point in a known direction relative to their momentum. The paper simply says "Polarized muon beams are injected".

Each muon decays, $\mu^+\to e^+\nu_e\bar\nu_\mu$. Parity violation again: **the positron is emitted preferentially along the muon spin**, and the most energetic positrons follow the spin most strongly.

![[g2-fig2.png]]

**Why the positron energy tells you the spin direction.** In the lab a positron emitted forward gets a huge boost: $E_{\text{lab}}=\gamma(E^*+\beta p^*c\cos\theta^*)\le\gamma(1+\beta)E^*_{\max}\approx2\gamma\cdot\tfrac12m_\mu c^2=\gamma m_\mu c^2\approx3.1\,\mathrm{GeV}$. That is why Table IV counts positrons in the range 1–3.1 GeV. So:

-   spin pointing along the momentum $\Rightarrow$ many positrons fly forward $\Rightarrow$ many **high-energy** positrons;

-   spin pointing backwards $\Rightarrow$ few.

The spin rotates relative to the momentum at $\omega_a$, so the number of high-energy positrons oscillates at $\omega_a$. The paper says it in one sentence: "Parity violation in muon decay and the Lorentz boost of the beam couple to provide an oscillation in the rate of high-energy positrons at a frequency of $\omega_a$."

**Why the calorimeters sit on the inside of the ring.** A positron always has less momentum than its parent muon, so in the same field its circle is smaller ($r=p/eB$: a 2 GeV positron curls on a 4.6 m circle instead of 7.1 m). It spirals inward and hits one of the 24 PbF$_2$ calorimeters.

## The wiggle function, Eq. (3)

Without the small correction factors ($\Lambda$, $\eta_N$, $\eta_A$, $\eta_\phi$): 
$$
\boxed{N(t)=N_0\,e^{-t/\gamma\tau_\mu}\big[1+A\cos(\omega_a t-\varphi_0)\big]}
$$

|                         |                                                                                   |
|:------------------------|:----------------------------------------------------------------------------------|
| $N_0$                   | normalization (how many positrons at the start)                                   |
| $e^{-t/\gamma\tau_\mu}$ | muons decaying with the dilated lifetime $\approx64.4\,\mathrm{\mu s}$            |
| $A$                     | asymmetry: how strongly the count oscillates (bigger for higher-energy positrons) |
| $\omega_a$              | the only parameter that matters for $a_\mu$                                       |
| $\varphi_0$             | starting phase (spin direction at injection)                                      |
| $\Lambda(t)$, $\eta$'s  | beam loss, and rate changes caused by the beam oscillations of Fig. 1             |

![[g2-fig3.png]]

## How the fit is made trustworthy

-   **Fit start near 30 $\mu$s:** "to allow the ESQ fields, and thus the muon beam, to stabilize" (page 4). At 30 $\mu$s, $e^{-30/64.4}=63\%$ of the muons are still alive.

-   **Asymmetry weighting:** each positron is weighted by $A(E)$, so high-energy positrons (which carry more spin information) count more; seven weighted results for $E>1.0$ GeV are averaged.

-   **Many independent analyses:** five groups, three reconstruction methods, 13 crosschecks.

-   **Quality:** the best fit has $\chi^2=4007$ for 4097 degrees of freedom (probability 84%), and the Fourier transform of the residuals (Fig. 1) shows no leftover peaks.

-   **Blinding:** each group worked with an unknown offset added to the frequency, plus a hardware blind of the digitizer clock set by people outside the collaboration. The blind was removed only after everything was frozen, so nobody could steer the answer.

**How precise can the wiggle be? (standard estimate, not in the paper)** 
$$
\frac{\delta\omega_a}{\omega_a}\approx\frac{\sqrt2}{\omega_a\,\gamma\tau_\mu\,A\sqrt N}.
$$
 With $N=222.2\times10^9$ positrons (Table IV) and an assumed $A\approx0.3$: $\approx110\,\mathrm{ppb}$, close to the 114 ppb in Table I. Two lessons: precision grows only as $\sqrt N$, and time dilation (the factor $\gamma\tau_\mu$) helps directly.

---
[[04 The storage ring - magic momentum, focusing, time dilation|← previous]]  ·  [[Muon g-2 paper from zero|Index]]  ·  [[06 Measuring the field with protons|next →]]
