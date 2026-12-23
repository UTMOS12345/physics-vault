---
tags: [g-2, research-paper]
---

## Why a spinning charge is a magnet, and where $g$ comes from

A charge $q$ going round a circle of radius $r$ at speed $v$ is a current loop. Its current is the charge passing a point per second, $I=q/T=qv/(2\pi r)$, and its magnetic moment is $\mu=IA$: 
$$
\mu=\frac{qv}{2\pi r}\cdot\pi r^2=\frac{qvr}{2}=\frac{q}{2m}\,(mvr)=\frac{q}{2m}\,L.
$$
 So classically $\mu=(q/2m)L$. For spin one writes 
$$
\vec\mu=g\,\frac{q}{2m}\,\vec S,
$$
 and $g$ measures how much stronger a magnet the particle is than the classical rule predicts.

-   Classical spinning ball with charge and mass spread the same way: $g=1$.

-   Dirac's relativistic quantum theory (1928): $g=2$ exactly.

-   Real world: the particle is surrounded by virtual particles that appear and disappear. They make $g$ slightly larger than 2. Schwinger's first correction is $a=\alpha/2\pi=0.001\,161$.

$$
\boxed{a\equiv\frac{g-2}{2}}\qquad a_\mu=0.001\,165\,920\,705(148)\ \ (\text{this paper, Run-1 to Run-6})
$$

## What contributes to $a_\mu$

Every kind of virtual particle that couples to the muon contributes. In order of size: QED (photons and leptons, about 99.99% of the total), the weak interaction ($W$, $Z$, Higgs), and the hadronic part (quarks and gluons). The hadronic part is the hardest to calculate. Its largest piece is called **hadronic vacuum polarization (HVP)**. It can be computed in two ways: from measured $e^+e^-\to$ hadrons cross sections ("dispersion integral"), or directly on a supercomputer ("lattice QCD"). This is the heart of the theory story in the section.

## Why muons and not electrons

The electron anomaly $a_e$ is measured about 1000 times more precisely, but the effect of a heavy unknown particle of mass $M$ scales as $(m_\ell/M)^2$. So 
$$
\frac{\text{sensitivity of }a_\mu}{\text{sensitivity of }a_e}=\Big(\frac{m_\mu}{m_e}\Big)^2=206.77^2\approx4.3\times10^4.
$$
 That is the paper's "about $4\times10^4$ times more sensitive to much BSM physics" (page 3). The tau would be even more sensitive, but it lives far too briefly to measure this way.

---
[[01 How to use this note and how to read the paper|← previous]]  ·  [[Muon g-2 paper from zero|Index]]  ·  [[03 The central trick - two clocks in one magnet|next →]]
