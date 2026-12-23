---
tags: [g-2, solutions]
---

PDF version: [[Research_Set_2_Answers.pdf]]

**Model Answers**

Page numbers are the PDF pages of the article (1–13).

> [!note] Weak vs full-mark answer (example for question c)
>
> **Weak (0.5):** "The positrons go in the direction of the spin, so the count oscillates."
> **Full (1):** "Parity violation in muon decay makes the decay positrons go preferentially along the muon spin, and the Lorentz boost of the beam makes those emitted forward the most energetic in the lab. So the rate of high-energy positrons ($E>1\,\mathrm{GeV}$) measured by the 24 calorimeters oscillates at $\omega_a$ (Eq. 3)."
> The difference is the *two named mechanisms*, *one number*, and *the equation it leads to*.
>

## Set A

> [!success] (a) What is measured, and why muons?
>
> The magnetic anomaly $a_\mu=(g-2)/2$ of the positive muon, which comes from radiative corrections by virtual particles. Because of its larger mass, $a_\mu$ is about $4\times10^4$ times more sensitive to much physics beyond the Standard Model than $a_e$: the sensitivity grows as mass squared, $(m_\mu/m_e)^2\approx207^2$.
>
> **Where:** page 3, Introduction.
>
> **Graders look for:** "anomaly / $(g-2)/2$", "virtual particles", "mass", "$4\times10^4$".
>

> [!success] (b) Why no tesla?
>
> It measures two frequencies in the same field: the muon anomalous precession frequency $\omega_a$ (spin minus cyclotron) and the NMR frequency $\tilde\omega'_p$ of shielded protons in water, averaged over the muon distribution. Both are proportional to $B$, so $B$ cancels in the ratio $\mathcal R'_\mu=\omega_a/\tilde\omega'_p$, and Eq. (2) gives $a_\mu$ using the precisely known constants $\mu'_p/\mu_B$ and $m_\mu/m_e$; frequency ratios can be measured to ppb, a field in tesla cannot.
>
> **Where:** page 3, Experimental principle; Eq. (2) on page 4; constants in Ref. \[33\].
>
> **Graders look for:** "two frequencies", "protons / NMR", "$B$ cancels", "ratio".
>

> [!success] (c) How the spin is seen
>
> Parity violation in muon decay sends the positrons preferentially along the muon spin, and the Lorentz boost of the beam makes forward-emitted positrons the most energetic in the lab. So the rate of high-energy positrons recorded by the 24 PbF$_2$ calorimeters oscillates at $\omega_a$; the oscillation amplitude is the energy-dependent asymmetry $A(E)$.
>
> **Where:** page 3 ("Parity violation ... Lorentz boost"); Eq. (3) and asymmetry weighting on page 4.
>
> **Graders look for:** "parity violation", "Lorentz boost", "high-energy positrons", "oscillation at $\omega_a$".
>

> [!success] (d) Why 3.1 GeV/$c$
>
> At this design ("magic") momentum the contributions of the focusing electric fields of the ESQ to the spin precession cancel, so $\omega_a$ depends only on $B$; this happens when $a_\mu=1/(\gamma^2-1)$, i.e. $\gamma\approx29.3$. At another momentum the electric field would add its own spin precession and bias $\omega_a$; the small leftover from the 0.1% momentum spread is the correction $C_e=347\,\mathrm{ppb}$.
>
> **Where:** page 3 ("At the design momentum ... cancel"); $C_e$ on page 5; Table I.
>
> **Graders look for:** "electric field (ESQ) contribution cancels", "magic $\gamma\approx29.3$", link to $C_e$.
>

> [!success] (e) CBO and the rf system
>
> CBO is a coherent sideways oscillation of the whole stored beam, caused by the mismatch between the phase space of the beam entering through the narrow aperture and the ring's acceptance; it modulates the positron detection efficiency and appears as the $f_{\text{CBO}}$ peak in Fig. 1. The rf system modulated the ESQ voltage ($\sim1\,\mathrm{kV}$) at the CBO frequency for the first $6\,\mathrm{\mu s}$, damping the CBO by more than a factor of 5: omitting the CBO terms from the fit shifts $\omega_a$ by $0.8\,\mathrm{ppm}$ without rf but only $0.1\,\mathrm{ppm}$ with rf.
>
> **Where:** page 3 (CBO and datasets); End Matter, "rf system", pages 11–12; Fig. 1.
>
> **Graders look for:** "mismatch / aperture", "coherent beam motion", "resonant damping", "factor 5" or "0.8 vs 0.1 ppm".
>

> [!success] (f) 30 s and blinding
>
> The fits begin near $30\,\mathrm{\mu s}$ so that the ESQ fields, and therefore the muon beam, have stabilized. Each analysis used an unknown fixed offset in the frequency, on top of a hardware blind of the digitization clock set by people outside the collaboration, so nobody could steer the result toward an expected value; the blinds were removed only after the whole analysis was frozen.
>
> **Where:** page 4 (end of the fit-model paragraph); page 5 (first paragraph); Acknowledgments page 8.
>
> **Graders look for:** "ESQ / beam stabilize", "hidden offset", "avoid bias", "unblinded after frozen".
>

> [!success] (g) Dominant uncertainty
>
> The statistical uncertainty of $\omega_a$, $114\,\mathrm{ppb}$, is larger than the total systematic uncertainty of $76\,\mathrm{ppb}$ (total $139\,\mathrm{ppb}$ for Run-4/5/6). Reducing it needs more detected positrons: since the statistical error falls as $1/\sqrt N$, halving it needs four times the data.
>
> **Where:** Table I (page 4); page 5 ("The $\omega_a^m$ statistical uncertainty of 114 ppb dominates").
>
> **Graders look for:** "statistical", "114 ppb", "more data / $1/\sqrt N$".
>

> [!success] (h) Comparison with theory
>
> The combined result $a_\mu=1\,165\,920\,705(148)\times10^{-12}$ (127 ppb), and the world average, agree with the 2025 Standard Model value. WP2025 takes the leading-order hadronic vacuum polarization exclusively from lattice-QCD calculations. WP2020 used $e^+e^-\to$ hadrons cross-section data in a dispersion integral and disagreed with experiment; a newer cross-section measurement increased the tension among those inputs, so the dispersive value was left out of WP2025.
>
> **Where:** page 7, the paragraph on the Muon $g-2$ Theory Initiative; Fig. 3.
>
> **Graders look for:** "agrees with WP2025", "hadronic vacuum polarization", "lattice QCD vs $e^+e^-$ data".
>

## Set B

> [!success] (i) Figure 2
>
> Contour lines of the azimuthally averaged magnetic field (in ppm, white) over the time-averaged muon distribution for the xyRF5 dataset. The field is not perfectly uniform across the 45 mm storage region, so the field that matters is the one the muons actually sample: the field maps are weighted by the muon distribution $M$ measured with the straw trackers, $\langle\omega'_p\times M\rangle$.
>
> **Where:** Fig. 2 (page 6); page 3 (tracker stations); page 5 (45 mm, 194 maps).
>

> [!success] (j) Figure 1
>
> The Fourier transform of the residuals (data minus fit) for the summed fits, without (blue) and with (purple) the beam-oscillation terms. The peaks are betatron frequencies such as $f_{\text{CBO}}$, and the dashed line marks $f_a$. Residuals free of artifacts mean the fit function has captured every real frequency, so what is left is noise and does not bias $\omega_a$. The inset shows the oscillating positron time spectrum and the fit.
>
> **Where:** Fig. 1 caption (page 4); page 5 ("a good $\chi^2$ and a Fourier transform ...").
>

> [!success] (k) $\chi^2=0.96$ for 3 degrees of freedom
>
> The four datasets (with and without rf) differ from their mean by no more than their statistical errors predict: the expected $\chi^2$ for 3 degrees of freedom is about 3, and a value this low or lower is typical (probability of 80% for a larger $\chi^2$). So the different rf configurations do not introduce a hidden systematic difference.
>
> **Where:** bottom of page 6, top of page 7.
>

> [!success] (l) Gain sag
>
> The flash of particles at injection, and each positron shower, temporarily lowers the calorimeter gain as capacitors deplete; the gain recovers with a time constant of about $6\,\mathrm{\mu s}$. Because the sag is proportional to the deposited energy, and its recovery time is close to the $\omega_a$ period ($4.4\,\mathrm{\mu s}$), the oscillating positron energy imprints a phase-shifted $\omega_a$ oscillation onto the gain. That biases $\omega_a$; it caused a $40\,\mathrm{ppb}$ shift and is now corrected.
>
> **Where:** page 5 (systematics paragraph); End Matter, "Residual gain correction", pages 12–13.
>

> [!success] (m) Kicker transients $B_k$
>
> The fast kicker pulses induce eddy currents in nearby conductors (Faraday's law), which make a transient magnetic field synchronised with injection that the NMR field maps do not capture. It was measured in situ with two magnetometers using Faraday rotation of laser light in terbium gallium garnet crystals. $B_k=-37\,\mathrm{ppb}$ means the muons feel a slightly lower field than the maps show; since $(1+B_k)$ sits in the denominator of Eq. (1), it raises $\mathcal R'_\mu$.
>
> **Where:** page 6, "Magnetic field transients"; Table I; Eq. (1).
>

> [!success] (n) Differential decay $C_{dd}$
>
> Muons with different momenta start with slightly different spin phases (from the beamline and the injection). Faster muons have a larger $\gamma$ and live longer in the lab, so the surviving population drifts to higher momentum, $dp/dt\approx\sigma_p^2/(\bar p\,\gamma\tau_\mu)$. The average phase therefore changes slowly in time, which looks like a small frequency shift: $C_{dd}=(1/\omega_a)(d\varphi_0/dp)(dp/dt)=26\pm27\,\mathrm{ppb}$.
>
> **Where:** page 5 (beam-dynamics corrections); End Matter Eqs. (A3)–(A4), page 13.
>

> [!note]
>
> **Scoring yourself (Set A, 8 points):** 1 point if both parts of the question are answered with the right mechanism; 0.5 if only one part, or the mechanism is vague; 0 if it only repeats the question. Anything below 6/8: reread the pages listed under "Where" for the questions you missed.
>
