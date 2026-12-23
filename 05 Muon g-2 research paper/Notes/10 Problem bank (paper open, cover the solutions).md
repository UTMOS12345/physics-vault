---
tags: [g-2, research-paper]
---

Constants: $m_\mu c^2=105.66\,\mathrm{MeV}$, $\tau_\mu=2.197\,\mathrm{\mu s}$, $m_ec^2=0.511\,\mathrm{MeV}$, $\alpha=1/137.036$, $\gamma'_p/2\pi=42.576\,\mathrm{MHz/T}$. Take $a_\mu=1.16592\times10^{-3}$.

## A. Calculations

> [!example] P1. How much of $a_\mu$ is Schwinger's term?
>
> $\alpha/2\pi=1/(2\pi\cdot137.036)=0.001\,161\,4$. Ratio to $a_\mu$: $0.001\,161\,4/0.001\,165\,9=99.6\%$. The remaining 0.4% holds all the higher QED, weak and hadronic effects, and is where new physics could hide.
>

> [!example] P2. Magic momentum, field and a stronger magnet
>
> $\gamma=\sqrt{1+1/a_\mu}=29.30$, $p=m_\mu c/\sqrt{a_\mu}=3.094\,\mathrm{GeV}/c$, $\beta=0.99942$. $B=p/(eR)=1.4513\,\mathrm{T}$ for $R=7.112\,\mathrm{m}$. At $5.0\,\mathrm{T}$: same $p$ (fixed by $a_\mu$), $R=2.06\,\mathrm{m}$, and $f_a\propto B$: $229.08\times5.0/1.4513=789\,\mathrm{kHz}$.
>

> [!example] P3. Clocks
>
> $f_c=eB/(2\pi\gamma m_\mu)=6.705\,\mathrm{MHz}$ (149.1 ns per lap); $f_a=a_\mu eB/(2\pi m_\mu)=229.08\,\mathrm{kHz}$ (4.365 $\mu$s); laps per wiggle $=1/(a_\mu\gamma)=29.3$; spin gain per lap $=360^\circ a_\mu\gamma=12.3^\circ$.
>

> [!example] P4. Lifetime numbers
>
> $\gamma\tau_\mu=64.4\,\mathrm{\mu s}$. In that time: $64.4/0.1491=432$ laps; $\beta c\gamma\tau_\mu=19.3\,\mathrm{km}$; $64.4/4.365=14.7$ wiggles. Without time dilation: $2.197/4.365=0.50$ wiggle, so no measurement would be possible. Alive at the fit start (30 $\mu$s): $e^{-30/64.4}=63\%$.
>

> [!example] P5. Maximum positron energy and the 3.1 GeV in Table IV
>
> Muon rest frame: $E^*_{\max}=m_\mu c^2/2=52.8\,\mathrm{MeV}$ (the positron is ultra-relativistic, $E^*\approx p^*c$). Boost forward: $E_{\text{lab}}=\gamma(E^*+\beta p^*c)\approx2\gamma E^*=\gamma m_\mu c^2=3.1\,\mathrm{GeV}$, the upper end of the 1–3.1 GeV window. A 2 GeV positron in 1.4513 T curls on $r=p/eB=4.6\,\mathrm{m}<7.112\,\mathrm{m}$, so it moves inward to the calorimeters.
>

> [!example] P6. Field from NMR, and Eq. (2) for one dataset
>
> noRF: $f_p=61\,790\,920\,\mathrm{Hz}\Rightarrow B=1.4513\,\mathrm{T}$. $\mathcal R'_\mu=(370\,730\,000+43)\times10^{-11}=0.003\,707\,300\,43$; $a_\mu=0.003\,707\,300\,43\times1.5209931551\times10^{-3}\times206.7682827=1.165\,920\,56\times10^{-3}$. Table III noRF: 20 563, i.e. $1\,165\,920\,563\times10^{-12}$. $✓$
>

> [!example] P7. The correction budget
>
> Net: $C$'s $=347+175-33+26+0=515$ ppb; $B$'s $=-37-21=-58$ ppb in the denominator, so they add $+58$. Total $\approx573\approx572$ ppb (Table I). Systematic total: $\sqrt{30^2+27^2+9^2+15^2+27^2+2^2+34^2+34^2+22^2+20^2}=77\approx76$ ppb.
>

> [!example] P8. Statistics
>
> Run-1 from Run-2/3: $201\sqrt{70.9/15.4}=431$ (paper 434). Run-4/5/6: $201\sqrt{70.9/222.2}=114$ (paper 114). xyRF6 from noRF: $212\sqrt{86.0/39.1}=314\times10^{-12}$ (paper 324). For 50 ppb: $N=222.2\times10^9\,(114/50)^2=1.16\times10^{12}$ positrons. Statistics "over 2.5 times": $222.2/(15.4+70.9)=2.57$.
>

> [!example] P9. Weighted mean and $\chi^2$ of the four datasets
>
> Values $20\,563,20\,825,20\,712,20\,894$ with $\sigma=212,282,287,324$: $\bar a=20\,709$, $\sigma_{\bar a}=133$; $\chi^2=0.97$ for 3 d.o.f. Paper: $20\,710(133)$, $\chi^2=0.96$.
>

> [!example] P10. Why the magic momentum matters (off-magic estimate)
>
> At $\gamma=20$: $a_\mu-1/(\gamma^2-1)=-1.34\times10^{-3}$, larger than $a_\mu$ itself. A muon 1 cm off the center feels $\beta E/c=n\beta^2Bx/R_0$, i.e. $1.5\times10^{-4}$ of $B$, so its $\omega_a$ would shift by about $1.15\times1.5\times10^{-4}\approx170$ ppm. At $\gamma=29.3$ the coefficient is $\sim10^{-7}$ instead: the shift is 1000 times smaller and becomes the small $C_e$.
>

> [!example] P11. Beam frequencies in Fig. 1
>
> $n=0.108$: $\nu_x=\sqrt{1-n}=0.944$, $\nu_y=\sqrt n=0.329$. $f_{\text{CBO}}=f_c(1-\nu_x)=0.372\,\mathrm{MHz}$, $f_y=f_c\nu_y=2.20\,\mathrm{MHz}$, $f_{VW}=f_c(1-2\nu_y)=2.30\,\mathrm{MHz}$. The detectors sample once per lap, so the fast radial frequency $f_c\nu_x$ shows up at $f_c-f_c\nu_x$ (aliasing).
>

> [!example] P12. $C_e$ and $C_p$ backwards
>
> $C_e=347$ ppb $\Rightarrow\langle x^2\rangle=C_eR_0^2/(2n(1-n))$, $x_{\text{rms}}=9.5\,\mathrm{mm}$, $\sigma_p/p=(1-n)x_{\text{rms}}/R_0=0.12\%$.
> $C_p=175$ ppb $\Rightarrow\langle A^2\rangle=4R_0^2C_p/n$, $A_{\text{rms}}=18\,\mathrm{mm}$ (the storage region has a 45 mm radius).
>

> [!example] P13. World average
>
> See Section : BNL $1\,165\,920\,912(629)$, weight 5.2%, average $715.9(144)$; paper 5.1% and $715(145)$. Improvement over BNL: $539/127=4.2$.
>

## B. Short explanations (1–2 sentences each)

> [!example] Q1–Q8
>
> **Q1. Why a ratio of frequencies?** Both $\omega_a$ and $\omega_p$ are proportional to the same $B$, so it cancels in Eq. (2); frequencies can be measured to ppb, tesla cannot.
>
> **Q2. Why does the count wiggle?** Parity violation sends positrons along the spin, and the Lorentz boost makes forward positrons the most energetic; as the spin turns relative to the momentum at $\omega_a$, the rate of high-energy positrons oscillates.
>
> **Q3. Why 3.1 GeV/$c$?** At $\gamma=29.3$ the ESQ electric field does not turn the spin, so $\omega_a$ depends only on $B$.
>
> **Q4. What is CBO and what did the rf do?** The whole beam sloshes sideways because the injected beam does not match the ring acceptance; the rf damped it more than 5 times, cutting its effect on $\omega_a$ from 0.8 to 0.1 ppm.
>
> **Q5. Why start the fit at 30 $\mu$s?** The ESQ fields and the beam need time to stabilize after injection.
>
> **Q6. Why blind?** So that nobody, even unconsciously, tunes the analysis toward an expected answer; the blind is removed only after the analysis is frozen.
>
> **Q7. What limits the precision?** Statistics: 114 ppb against 76 ppb total systematic; more positrons would be needed.
>
> **Q8. Is there new physics?** The result agrees with WP2025 (lattice-QCD hadronic vacuum polarization). The earlier disagreement came from the $e^+e^-$-based theory value, which is now in tension with newer cross-section data.
>

---
[[09 The result and what it means|← previous]]  ·  [[Muon g-2 paper from zero|Index]]  ·  [[11 One-page exam sheet|next →]]
