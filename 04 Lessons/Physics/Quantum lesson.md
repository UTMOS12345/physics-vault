---
tags: [lesson, quantum]
---

Quantum physics at the level of olympiads and the first year of university: light comes in lumps (photons), matter behaves like waves, and bound systems have only certain energies. The last section connects it to spin and the [[Muon g-2 - the basics explained|muon's g-factor]].

## 1. Photons

$$
\boxed{E = hf = \frac{hc}{\lambda},\qquad p = \frac{h}{\lambda} = \frac Ec}
$$

Shortcut: $hc = 1240\,\mathrm{eV\,nm}$. A $400\,\mathrm{nm}$ violet photon carries $1240/400 = 3.10\,\mathrm{eV}$. Red ($650\,\mathrm{nm}$): $1.91\,\mathrm{eV}$.

## 2. The photoelectric effect

![[lesson_quantum-fig1.png]]

Shine light on a metal. One photon gives all its energy to one electron. Freeing the electron costs at least the **work function** $\phi$; the rest is kinetic energy:

$$
\boxed{K_{\max} = hf - \phi = eV_{\text{stop}}}
$$

What the wave picture cannot explain, and photons can:

- Below the threshold $f_0 = \phi/h$ no electrons come out, however bright the light. (A brighter beam means more photons, not bigger ones.)
- $K_{\max}$ depends on the frequency, not on the brightness.
- The electrons come out instantly, with no "charging up" time.
- The slope of $K_{\max}$ against $f$ is $h$, the same for every metal.

**Worked:** $400\,\mathrm{nm}$ light on sodium ($\phi = 2.28\,\mathrm{eV}$): $K_{\max} = 3.10 - 2.28 = 0.82\,\mathrm{eV}$, so the stopping voltage is $0.82\,\mathrm V$.

**Compton scattering** (a photon bouncing off an electron, angle $\theta$) proves photons carry momentum:

$$
\lambda' - \lambda = \frac{h}{m_ec}(1-\cos\theta),\qquad \frac{h}{m_ec} = 2.43\,\mathrm{pm}
$$

## 3. Matter waves (de Broglie)

Every particle has a wavelength:

$$
\boxed{\lambda = \frac hp}
$$

An electron accelerated through a voltage $V$ has $p = \sqrt{2m_eeV}$:

$$
\lambda = \frac{h}{\sqrt{2m_eeV}} \approx \frac{1.226}{\sqrt{V}}\,\mathrm{nm}\qquad(100\,\mathrm V \to 0.123\,\mathrm{nm})
$$

That is the spacing of atoms in a crystal, so crystals diffract electrons like a grating diffracts light (Davisson–Germer). Electron microscopes use this short wavelength to see tiny things.

## 4. The Bohr atom (derived)

Electron of mass $m$ on a circle of radius $r$ around a proton. Two equations:

$$
\frac{mv^2}{r} = \frac{ke^2}{r^2}\quad(\text{Coulomb force is the centripetal force}),\qquad mvr = n\hbar\quad(\text{Bohr's rule})
$$

The rule says a whole number $n$ of de Broglie wavelengths fits around the orbit: $2\pi r = n\lambda = nh/(mv)$. Solve the pair:

$$
r_n = n^2a_0,\quad a_0 = \frac{\hbar^2}{mke^2} = 0.0529\,\mathrm{nm};\qquad
E_n = \tfrac12mv^2 - \frac{ke^2}{r} = -\frac{13.6\,\mathrm{eV}}{n^2}
$$

A jump from level $n_2$ down to $n_1$ emits a photon of energy

$$
hf = 13.6\,\mathrm{eV}\Big(\frac1{n_1^2} - \frac1{n_2^2}\Big)
$$

**Worked:** $3 \to 2$ gives $13.6(1/4 - 1/9) = 1.89\,\mathrm{eV}$, so $\lambda = 1240/1.89 = 656\,\mathrm{nm}$: the red H-alpha line. You can see it with the [[Project - DVD spectrometer|DVD spectrometer]] if you have a hydrogen lamp.

## 5. Uncertainty and confinement

$$
\Delta x\,\Delta p \ge \frac\hbar2
$$

Squeeze a particle into a small space and its momentum, so its energy, must grow. **Particle in a box** of width $L$: a whole number of half-wavelengths fits, $L = n\lambda/2$, so $p = nh/(2L)$ and

$$
E_n = \frac{p^2}{2m} = \frac{n^2h^2}{8mL^2}
$$

An electron in a box of $0.1\,\mathrm{nm}$ (about an atom) has $E_1 = 37.6\,\mathrm{eV}$: atomic energies are tens of eV. A proton in a nucleus ($\sim$fm) gets MeV: nuclear energies are millions of times larger.

## 6. Spin: the link to g-2

Electrons and muons carry an intrinsic angular momentum, **spin** $S = \hbar/2$, and with it a magnetic moment:

$$
\mu = g\,\frac{e}{2m}\,S
$$

A classical spinning charge would have $g = 1$. Dirac's relativistic quantum equation predicts exactly $g = 2$. Quantum field theory (QED) adds small corrections from virtual particles; the first one is Schwinger's:

$$
a = \frac{g-2}{2} \approx \frac{\alpha}{2\pi} = 0.00116,\qquad \alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c} \approx \frac1{137}
$$

Measuring $a_\mu$ to $10^{-10}$ tests every particle the Standard Model knows about. That is the whole [[Muon g-2 paper from zero|g-2 paper]].

> [!warning] Traps
> - Brighter light means more photons, not more energy per photon.
> - Use $\lambda = h/p$ with the *relativistic* $p$ when the particle is fast.
> - Work in eV: $hc = 1240\,\mathrm{eV\,nm}$, $m_ec^2 = 0.511\,\mathrm{MeV}$, $ke^2 = 1.44\,\mathrm{eV\,nm}$.
