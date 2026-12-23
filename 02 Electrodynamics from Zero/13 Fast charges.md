---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Every formula so far assumed slow charges. When a particle's kinetic energy is not small compared with its rest energy $mc^2$, the classical formulas for momentum and speed fail, sometimes by 40%. The field laws stay the same; only the particle's mechanics changes. IPhyC's advanced problem is allowed to mix electromagnetism with relativity, so this check belongs in every problem with fast particles.
>

## When relativity matters

Compare the kinetic energy with the rest energy ($m_ec^2=0.511\,\mathrm{MeV}$, $m_pc^2=938\,\mathrm{MeV}$):

| $K/mc^2$          | Use                                 |
|:------------------|:------------------------------------|
| below about $1\%$ | classical: $K=\tfrac12mv^2$, $p=mv$ |
| larger            | relativistic formulas below         |

## The formulas

$$
\gamma=\frac{1}{\sqrt{1-v^2/c^2}},\qquad E=\gamma mc^2,\qquad K=(\gamma-1)mc^2,\qquad p=\gamma mv,\qquad (pc)^2=E^2-(mc^2)^2.
$$
 **What survives unchanged:** $r=p/(qB)$ with the relativistic $p$; $K=qU$ after acceleration through $U$; the magnetic force still does no work. The period becomes $T=2\pi\gamma m/(qB)$, growing with energy, which is why simple cyclotrons fail at high energies.

**Work in MeV:** keep $E$, $K$ and $pc$ in MeV, and convert only at the end, $p=(pc\text{ in joules})/c$.

> [!example] Worked problem 13.1: the radius of a 1 MeV electron
>
> *An electron with $K=1\,\mathrm{MeV}$ moves perpendicular to $B=0.1\,\mathrm{T}$. Find the radius.*
>
> **Check first.** $K/mc^2=1/0.511\approx2$: very relativistic.
>
> **Solve.** $E=K+mc^2=1.511\,\mathrm{MeV}$; $pc=\sqrt{1.511^2-0.511^2}=1.42\,\mathrm{MeV}$; 
> $$
> p=\frac{1.42\cdot10^6\cdot1.6\cdot10^{-19}}{3\cdot10^8}=7.6\cdot10^{-22}\,\mathrm{kg\,m/s},\qquad r=\frac{p}{eB}=\boxed{4.7\,\mathrm{cm}}.
> $$
>
>
> **The trap.** The classical $p=\sqrt{2mK}$ gives $3.4\,\mathrm{cm}$: 40% wrong.
>

> [!example] Worked problem 13.2: speed after 100 kV
>
> *An electron starts from rest and is accelerated through $100\,\mathrm{kV}$. Find its speed.*
>
> **Solve.** $K=0.1\,\mathrm{MeV}$, $\gamma=1+K/mc^2=1.196$, so 
> $$
> v=c\sqrt{1-1/\gamma^2}=\boxed{0.55\,c=1.64\cdot 10^8\,\mathrm{m/s}}.
> $$
>
>
> **The trap.** The classical $\sqrt{2eU/m}$ gives $0.62\,c$, 14% too high; above about $256\,\mathrm{kV}$ it would even give $v>c$. A speed above $c$ means a classical formula was used where it does not hold.
>

> [!example] Worked problem 13.3: bending protons at the LHC
>
> *Protons with momentum $p=7\,\mathrm{TeV}/c$ travel round a ring of bending radius $2.8\,\mathrm{km}$. What magnetic field is needed?*
>
> **Solve.** $B=\dfrac{p}{eR}$. With $pc=7\cdot10^{12}\,\mathrm{eV}$ the charge $e$ cancels: 
> $$
> B=\frac{7\cdot10^{12}}{3\cdot10^8\cdot2804}=\boxed{8.3\,\mathrm{T}},
> $$
>  which is the field of the real LHC magnets. Shortcut: $B[\mathrm T]=\dfrac{p\,[\mathrm{GeV}/c]}{0.3\,R\,[\mathrm m]}$.
>

> [!example] Worked problem 13.4: annihilation (2025 Uzbek test, question 22)
>
> *An electron and a positron, each moving at $0.6c$, annihilate into two identical photons. Find the photon frequency.*
>
> **Solve.** $\gamma=1/\sqrt{1-0.36}=1.25$. Energy conservation: $2\gamma mc^2=2hf$, so 
> $$
> f=\frac{\gamma mc^2}{h}=\frac{1.25\cdot9.1\cdot10^{-31}\cdot9\cdot10^{16}}{6.6\cdot10^{-34}}=\boxed{1.55\cdot 10^{20}\,\mathrm{Hz}}.
> $$
>
>
> **Why two photons.** A single photon cannot carry zero total momentum, so momentum conservation requires (at least) two.
>

> [!warning] Traps
>
> -   Kinetic energy is $(\gamma-1)mc^2$, not $\tfrac12\gamma mv^2$.
>
> -   Read whether the problem gives total energy or kinetic energy.
>
> -   Nothing with mass reaches $c$.
>

> [!question] Practice (solutions at the end)
>
> 1.  An electron moves at $0.8c$ perpendicular to $B=0.01\,\mathrm{T}$. Find the radius of its path.
>
> 2.  What kinetic energy, in MeV, does an electron need to reach $0.99c$?
>


---
[[12 Electromagnetic waves|← 12 Electromagnetic waves]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[14 Practice solutions|14 Practice solutions →]]
