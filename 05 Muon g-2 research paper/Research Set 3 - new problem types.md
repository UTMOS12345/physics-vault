---
tags: [g-2, practice]
---

PDF version: [[Research_Set_3.pdf]]

**Research Set 3: What Else They Can Ask**

14 problems the earlier sets did not cover, with full solutions

> [!note] The eight kinds of question a research problem can ask
>
> |                                          |                                                                             |
> |:-----------------------------------------|:----------------------------------------------------------------------------|
> | 1\. Explain a mechanism                  | why the count wiggles, why protons, why 3.1 GeV/$c$ (sets 1–2)             |
> | 2\. Reproduce a number                   | $\gamma$, $p$, $B$, $\gamma\tau$, $f_c$, $f_a$, Eq. (2) (sets 1–2, mock C) |
> | 3\. Read a table or figure               | offsets in Table II, Table III, Fig. 1 peaks (mock 2)                       |
> | 4\. Statistics                           | quadrature, $1/\sqrt N$, weighted mean, $\chi^2$ (sets 1–2)                |
> | 5\. **Change one thing**                 | stronger magnet, $g=2$ exactly, negative muons: **R1, R13, R14**            |
> | 6\. **Relativity and EM in a new frame** | muon's own frame, radiation loss: **R2, R3, R11**                           |
> | 7\. **Estimate an effect**               | focusing field, pileup, phase drift, weighting, gain sag: **R4–R8**        |
> | 8\. **Design trade-offs**                | fit start, how long to watch, reference temperature: **R9, R10, R12**       |
>

**Data:** $a_\mu=1.16592\times10^{-3}$, $\gamma=29.30$, $\beta=0.99942$, $B=1.4513\,\mathrm{T}$, $R_0=7.112\,\mathrm{m}$, $n=0.108$, $\tau_\mu=2.197\,\mathrm{\mu s}$, $m_\mu c^2=105.66\,\mathrm{MeV}$, $\omega_a=1.439\times10^{6}\,\mathrm{rad/s}$, $\varepsilon_0=8.854\times10^{-12}\,\mathrm{F/m}$, $e=1.602\times10^{-19}\,\mathrm{C}$, $c=3.00\times10^8\,\mathrm{m/s}$.

## Problems

**R1.** **Spin seen from the lab.** Find the ratio $\omega_s/\omega_c$, and the angle the spin turns (in the lab) during one lap.

**R2.** **The muon's own frame.** In the muon's rest frame there is a strong electric field. Find it, and explain in one sentence why the spin still precesses there.

**R3.** **Radiation loss.** A charge on a circle radiates $\Delta E=\dfrac{q^2\beta^3\gamma^4}{3\varepsilon_0R}$ per turn. Find $\Delta E$ for the muon, and the total over one dilated lifetime. Why can the experiment ignore it?

**R4.** **The focusing field.** The field index is defined by $n=\dfrac{\kappa R_0}{\beta cB}$, where the ESQ field grows as $E=\kappa x$ with distance $x$ from the center. Find $\kappa$ and $E$ at the edge of the 45 mm storage region. Is it consistent with the 18.2 kV ESQ voltage in Table IV?

**R5.** **Pileup.** Two positrons arriving almost together look like one ("pileup", page 4). Show that the pileup rate falls with a time constant $\gamma\tau_\mu/2$, find it, and compare how much the signal and the pileup fall between 30 and 100 $\mu$s.

**R6.** **Phase drift.** If the average phase $\varphi_0$ drifts by 1 mrad over 100 $\mu$s, what frequency shift (in ppm) does the fit see? What drift over 100 $\mu$s corresponds to the 26 ppb of $C_{dd}$?

**R7.** **Muon weighting.** Suppose the field changes by 1 ppm across the 45 mm storage region and the muon centroid is known only to $\pm0.5$ mm. Estimate the resulting field error, and compare with the 6–7 ppb muon-weighting uncertainty quoted on page 6.

**R8.** **Gain sag (rough model).** Treat the calorimeter gain like an RC circuit with recovery time $6\,\mathrm{\mu s}$ driven at $\omega_a$. Find the phase lag $\arctan(\omega_a\tau)$, and explain why a lagged copy of the wiggle in the gain biases $\omega_a$.

**R9.** **Fit start.** Starting the fit at 50 $\mu$s instead of 30 $\mu$s: what fraction of the muons is left, and roughly how much larger would the statistical error be?

**R10.** **How long to watch.** After injection, when are only 1/1000 of the muons left, and how many wiggles have passed by then?

**R11.** **Testing relativity.** Compare $\gamma\tau_\mu$ computed from the magic $\gamma$ with the "$\approx64.4\,\mathrm{\mu s}$" in Eq. (3). What does the agreement show?

**R12.** **Reference temperature.** The shielding of protons in water changes by about $10.36\,\mathrm{ppb/K}$. Earlier publications used $T_r=34.7\,^\circ$C; this one uses 25 $^\circ$C. Estimate the size of the shift, and compare with the $101\,\mathrm{ppb}$ adjustment on page 7.

**R13.** **If $g$ were exactly 2.** Sketch what the positron time spectrum would look like, and explain.

**R14.** **Negative muons.** What changes if the ring stores $\mu^-$ instead of $\mu^+$ (charge, field direction, decay particle, wiggle), and what would comparing the two test?

## Solutions

> [!success]- R1. Spin seen from the lab
>
> $\omega_s=\omega_c+\omega_a$, so $\omega_s/\omega_c=1+a_\mu\gamma=1.0342$. Per lap the spin turns $360^\circ\times1.0342=372.3^\circ$: one full turn plus $12.3^\circ$.
>

> [!success]- R2. The muon's own frame
>
> A magnetic field seen by a moving observer becomes an electric field: $E'=\gamma vB=29.30\times0.99942\times3.00\times10^8\times1.4513=\boxed{1.27\times10^{10}\,\mathrm{V/m}}$.
> In its own frame the muon is at rest, but the field is a mix of $E'$ and $B'=\gamma B$; the spin's magnetic moment still feels $B'$, and the frame itself rotates (Thomas precession). Together these give exactly the lab result $\omega_a=a_\mu eB/m$.
>

> [!success]- R3. Radiation loss
>
>
> $$
> \Delta E=\frac{e^2\beta^3\gamma^4}{3\varepsilon_0R_0}=\frac{(1.602\times10^{-19})^2\cdot0.998\cdot7.37\times10^5}{3\cdot8.854\times10^{-12}\cdot7.112}=1.0\times10^{-22}\,\mathrm{J}=\boxed{6\times10^{-4}\,\mathrm{eV}}
> $$
>  per turn. In one lifetime (432 turns): $0.27\,\mathrm{eV}$, out of $3.1\,\mathrm{GeV}$: a fraction $10^{-10}$. Muons are 207 times heavier than electrons, so at the same energy they radiate $207^4\approx2\times10^9$ times less.
>

> [!success]- R4. The focusing field
>
> $\kappa=\dfrac{n\beta cB}{R_0}=\dfrac{0.108\cdot0.9994\cdot3.00\times10^8\cdot1.4513}{7.112}=\boxed{6.6\times10^6\,\mathrm{V/m^2}}$.
> At $x=45\,\mathrm{mm}$: $E=\kappa x=3.0\times10^5\,\mathrm{V/m}=3.0\,\mathrm{kV/cm}$. Plates at about $\pm18\,\mathrm{kV}$ a few cm from the center give fields of a few kV/cm: consistent in order of magnitude.
>

> [!success]- R5. Pileup
>
> The positron rate is $r(t)\propto e^{-t/\gamma\tau}$. The chance that a second positron lands within the resolving time $\Delta t$ is $\approx r(t)\Delta t$, so the pileup rate is $\propto r^2\propto e^{-2t/\gamma\tau}$: time constant $\gamma\tau/2=\boxed{32\,\mathrm{\mu s}}$.
> From 30 to 100 $\mu$s: signal $\times e^{-70/64.4}=0.34$; pileup $\times e^{-140/64.4}=0.11$. Pileup is an early-time problem; if uncorrected it distorts the early part of the fit, so it can bias $\omega_a$ and the lifetime.
>

> [!success]- R6. Phase drift
>
> A drifting phase $\varphi_0(t)$ makes $\cos(\omega_at-\varphi_0(t))$ oscillate at $\omega_a-d\varphi_0/dt$.
> $d\varphi_0/dt=10^{-3}/10^{-4}\,\mathrm{s}=10\,\mathrm{rad/s}$, so $\Delta\omega/\omega=10/1.439\times10^6=\boxed{7\,\mathrm{ppm}}$.
> For 26 ppb: $\Delta\varphi=26\times10^{-9}\cdot\omega_a\cdot100\,\mathrm{\mu s}=\boxed{3.7\,\mathrm{\mu rad}}$ over 100 $\mu$s. That is why phase drifts must be understood at the microradian level.
>

> [!success]- R7. Muon weighting
>
> Gradient $=1\,\mathrm{ppm}/45\,\mathrm{mm}=22\,\mathrm{ppb/mm}$; centroid error $0.5\,\mathrm{mm}$ gives $\approx\boxed{11\,\mathrm{ppb}}$. The paper's 6–7 ppb means the beam position and the field gradients are known even better than this rough assumption. This is exactly why the trackers measure $M$.
>

> [!success]- R8. Gain sag (rough model)
>
> $\omega_a\tau=1.439\times10^6\cdot6\times10^{-6}=8.6$, so the lag is $\arctan8.6=\boxed{83^\circ}$. The gain dips most after the most energetic (most numerous) positrons, so it carries a copy of the wiggle, shifted in phase. Multiplying the true wiggle by a slightly shifted copy distorts the fitted phase in a time-dependent way, which biases $\omega_a$ (40 ppb before correction, page 5). This RC picture is only a model to see the mechanism.
>

> [!success]- R9. Fit start
>
> Left at 50 $\mu$s relative to 30 $\mu$s: $e^{-20/64.4}=73\%$. Statistical error $\propto1/\sqrt N$, so it grows by about $1/\sqrt{0.73}=1.17$: $\approx17\%$ worse. Later starts give a cleaner beam but cost statistics; 30 $\mu$s is the compromise.
>

> [!success]- R10. How long to watch
>
> $t=\gamma\tau\ln1000=64.4\times6.91=\boxed{445\,\mathrm{\mu s}}$, about $445/4.365\approx102$ wiggles.
>

> [!success]- R11. Testing relativity
>
> $\gamma\tau_\mu=29.30\times2.197=64.38\,\mathrm{\mu s}$, agreeing with the fitted $\approx64.4\,\mathrm{\mu s}$. Every fill is a time-dilation experiment: without relativity the muons would vanish 29 times faster.
>

> [!success]- R12. Reference temperature
>
> $\Delta T=34.7-25=9.7\,\mathrm{K}$, so $9.7\times10.36\approx\boxed{100\,\mathrm{ppb}}$, essentially the $101\,\mathrm{ppb}$ adjustment on page 7 (which also includes updated external constants). The paper notes that $a_\mu$ itself does not change: the constant $\mu'_p/\mu_B$ is quoted at the same temperature, so the change cancels in Eq. (2).
>

> [!success]- R13. If $g$ were exactly 2
>
> Then $a=0$, $\omega_s=\omega_c$, and the spin keeps a fixed angle to the momentum. The fraction of high-energy positrons never changes, so the spectrum is a smooth exponential $N_0e^{-t/\gamma\tau}$ (with a constant $1+A\cos\varphi_0$ factor): no wiggle at all. The wiggle exists *only* because $g\neq2$.
>

> [!success]- R14. Negative muons
>
> The charge flips, so the field must be reversed to bend them the same way. $\mu^-\to e^-\bar\nu_e\nu_\mu$; the electron goes preferentially *opposite* to the spin, so the wiggle's phase flips but its frequency is still $\omega_a$. CPT symmetry predicts $a_{\mu^+}=a_{\mu^-}$, so comparing them tests CPT (BNL measured both).
>
