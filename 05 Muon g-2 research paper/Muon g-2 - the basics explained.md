---
tags: [g-2, lesson, research-paper]
---

The chat explanation of the paper from zero, as one story: what $\mu$, $g$, $a_\mu$ and $\alpha$ are, how the experiment measures $a_\mu$, what the error budget and "ppb" mean, and what the result tells us. The detailed notes start at [[01 How to use this note and how to read the paper]].

## Step 1. A magnetic moment is a tiny compass

A current loop of area $A$ carrying current $I$ behaves like a small bar magnet. Its strength is the **magnetic moment**:

$$
\mu = IA
$$

In a field $\vec B$ it feels a **torque** that turns it to line up with the field (a compass needle), and it has energy $U = -\vec\mu\cdot\vec B$.

## Step 2. An orbiting charge has a moment tied to its angular momentum

Charge $q$, mass $m$, speed $v$, on a circle of radius $r$. It passes any point once per period $T = 2\pi r/v$, so

$$
I = \frac qT = \frac{qv}{2\pi r},\qquad \mu = I\pi r^2 = \frac{qvr}{2} = \frac{q}{2m}\,(mvr) = \frac{q}{2m}L
$$

So $\mu = \dfrac{q}{2m}L$ for any classical orbiting charge.

## Step 3. Spin and the g-factor

Particles like the electron and the muon also carry built-in angular momentum, **spin** $S$, and a moment with it. We write

$$
\boxed{\mu = g\,\frac{q}{2m}\,S}
$$

$g$ is just a number that says how strong the moment is compared with the classical formula. Classical: $g = 1$. Dirac's equation (relativity plus quantum mechanics): exactly $g = 2$.

## Step 4. The anomaly $a = (g-2)/2$

Experiments find $g$ slightly bigger than 2. The interesting part is only the small excess, so physicists define

$$
\boxed{a = \frac{g-2}{2}}\qquad(g = 2 \Rightarrow a = 0)
$$

The $/2$ makes $a$ come out as the simple series below. For the muon, $a_\mu \approx 0.00116592$, so $g_\mu \approx 2.00233$.

## Step 5. Why $g$ is not exactly 2: $\alpha$ and virtual particles

Empty space is not empty: the muon keeps emitting and reabsorbing virtual photons, and briefly creates particle pairs. These change its magnetic moment a little. The strength of electromagnetism is set by the **fine-structure constant**:

$$
\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c} \approx \frac{1}{137}
$$

The first correction (Schwinger, 1948) is

$$
a = \frac{\alpha}{2\pi} = 0.001161
$$

That is already within $0.4\%$ of the measured value. Higher terms add the rest: more photon loops, weak bosons ($W$, $Z$, Higgs), and the hardest part, **hadrons** (quarks and gluons). A particle nobody has discovered yet would also add its own piece. That is why measuring $a_\mu$ precisely is a test of *everything*.

## Step 6. Torque turns the spin; force turns the path

This was the confusing part, so separately:

| | What it acts on | Formula | What it does in the ring |
|:--|:--|:--|:--|
| **Force** (Lorentz) | the muon's *charge* | $\vec F = q\vec v\times\vec B$ | bends the *path* into a circle (turns the momentum) |
| **Torque** | the muon's *magnetic moment* | $\vec\tau = \vec\mu\times\vec B$ | rotates the *spin* direction (precession) |

In a uniform field the force on a magnetic moment is zero (the two poles are pulled equally). So the moment feels only a torque, and the charge feels only the Lorentz force. Two different effects, two different rotation rates.

## Step 7. Two clocks in one magnet

**Clock 1, the momentum** turns at the cyclotron frequency:

$$
\omega_c = \frac{eB}{\gamma m}
$$

**Clock 2, the spin** turns at (including the relativistic Thomas term)

$$
\omega_s = \frac{geB}{2m} + (1-\gamma)\frac{eB}{\gamma m}
$$

Subtract:

$$
\boxed{\omega_a = \omega_s - \omega_c = \Big(\frac g2 - 1\Big)\frac{eB}{m} = a_\mu\frac{eB}{m}}
$$

If $g$ were exactly 2, the spin would turn exactly with the momentum and $\omega_a = 0$. The spin gains on the momentum only because of $a_\mu$. Measure $\omega_a$ and $B$, and you have $a_\mu$ directly, without measuring the tiny moment itself. ($\gamma$ drops out too.) Details: [[03 The central trick - two clocks in one magnet]].

Numbers: $B = 1.4513\,\mathrm T$ gives $\omega_a = 1.439\times10^6\,\mathrm{rad/s}$, so $f_a = 229\,\mathrm{kHz}$: the spin gains one full turn every $4.4\,\mu\mathrm s$, about 30 laps.

## Step 8. How they see $\omega_a$: the wiggle

Muons decay into positrons, and because of **parity violation** the energetic positrons fly out mostly along the muon's spin. Detectors on the inside of the ring count high-energy positrons. As the spin turns relative to the momentum, the count rate goes up and down at $\omega_a$, on top of the exponential decay:

$$
N(t) = N_0\,e^{-t/\gamma\tau}\big[1 + A\cos(\omega_at + \varphi)\big]
$$

Fit this curve and you get $\omega_a$. The muons live $\gamma\tau = 64.4\,\mu\mathrm s$ instead of $2.2\,\mu\mathrm s$ thanks to [[Relativity lesson|time dilation]]. See [[05 Seeing the spin - parity violation and the wiggle]].

## Step 9. How they measure $B$: protons (Eq. 2)

The field is measured with **proton NMR**: protons in water precess at $\omega_p = 2\mu_pB/\hbar$, measured very precisely, so they report $\tilde\omega'_p$ (the field the muons saw, in proton-frequency units). Then $B$ cancels in the ratio and everything else is a known constant:

$$
\boxed{a_\mu = \frac{\omega_a}{\tilde\omega'_p}\cdot\frac{\mu'_p}{\mu_B}\cdot\frac{m_\mu}{m_e}}
$$

with $\mu'_p/\mu_B = 1.5209931551\times10^{-3}$ and $m_\mu/m_e = 206.7682827$. Details: [[06 Measuring the field with protons]] and [[07 Putting it together - Eqs. (1) and (2) and the corrections]].

## Step 10. The corrections

The simple formula assumes every muon has exactly the magic momentum and moves in a perfect flat circle. They do not, so the measured $\omega_a$ gets small corrections, in ppb: $C_e = 347$ (momentum spread in the electric focusing field), $C_p = 175$ (vertical bobbing, "pitch"), $C_{pa} = -33$, $C_{dd} = 26$, $C_{ml} = 0$; and the field gets $B_k$, $B_q$ corrections (transient fields from kickers and quadrupoles). Total shift about $572$ ppb, all measured and corrected.

## Step 11. Error budget and ppb

**ppb = parts per billion**, a *relative* error: $1\,\mathrm{ppb} = 10^{-9}$ of the value. $127\,\mathrm{ppb}$ of $a_\mu$ is $127\times10^{-9}\times1.1659\times10^{-3} = 148\times10^{-12}$, which is why the paper writes $(148)\times10^{-12}$.

The **error budget** is the list of all uncertainty sources and their sizes:

- **Statistical:** from the finite number of positrons, falls as $1/\sqrt N$. Run-4/5/6: $114\,\mathrm{ppb}$ from $222\times10^9$ positrons. Four times the data halves it.
- **Systematic:** imperfect knowledge of the apparatus (the corrections above, the field maps, detector gain, pileup). Run-4/5/6: $76\,\mathrm{ppb}$.
- **External:** the constants in Eq. 2: $23\,\mathrm{ppb}$.

Independent errors add **in quadrature**: $\sqrt{114^2 + 76^2 + 23^2} = 139\,\mathrm{ppb}$. More in [[08 Uncertainties and the statistics toolbox]].

## Step 12. The result and what it means

| | $a_\mu$ | precision |
|:--|:--|:--|
| Run-4/5/6 alone | $1\,165\,920\,710(162)\times10^{-12}$ | 139 ppb |
| Fermilab, Run-1 to Run-6 | $1\,165\,920\,705(148)\times10^{-12}$ | 127 ppb |
| World average (with Brookhaven) | $1\,165\,920\,715(145)\times10^{-12}$ | 124 ppb |

For years, experiment and the 2020 theory prediction disagreed (the "muon g-2 anomaly"), and that looked like a sign of new particles. The 2025 theory prediction computes the hadronic piece with lattice QCD instead of using $e^+e^-$ collision data, and it **agrees** with the measurement. So the experiment did not move; the theory did. The result is the most precise measurement of $a_\mu$ ever, and any new-physics model now has to fit inside its error bar. The open question has moved to the hadronic contribution. See [[09 The result and what it means]].

Test yourself: [[10 Problem bank (paper open, cover the solutions)]], [[Research Set 2 - reading questions]], [[Research Set 3 - new problem types]].
