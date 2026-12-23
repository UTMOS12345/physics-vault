---
tags: [g-2, research-paper]
---

## Clock 1: the momentum turns (cyclotron frequency)

In a uniform vertical field $B$, the Lorentz force $qvB$ is always perpendicular to $\vec v$, so the muon moves on a circle. With relativistic momentum $p=\gamma mv$: 
$$
qvB=\frac{\gamma mv^2}{r}\ \Rightarrow\ r=\frac{p}{qB},\qquad \omega_c=\frac vr=\frac{eB}{\gamma m}.
$$

## Clock 2: the spin turns

The spin is a little magnet in a field, so it precesses. The relativistic result (the Thomas–BMT equation, take it as given) for a muon moving perpendicular to a pure magnetic field is 
$$
\omega_s=\frac{eB}{m}\Big(a+\frac1\gamma\Big).
$$
 Two checks that make this believable:

-   At rest ($\gamma=1$): $\omega_s=(1+a)eB/m=g\,eB/(2m)$, the ordinary Larmor precession of a magnetic moment.

-   If $g$ were exactly 2 ($a=0$): $\omega_s=eB/(\gamma m)=\omega_c$. The spin would follow the momentum forever.

## The difference is the anomaly

$$
\boxed{\omega_a=\omega_s-\omega_c=a_\mu\frac{eB}{m}}
$$
 $\gamma$ cancels: you do not need to know the exact speed of each muon. The spin runs ahead of the momentum *only because* $a\neq0$, so $\omega_a$ measures $a$ directly.

![[g2-fig1.png]]

## The numbers (with $B=1.4513\,\mathrm{T}$, $\gamma=29.3$)

|                   |                                                                                                                                   |
|:------------------|:----------------------------------------------------------------------------------------------------------------------------------|
| Cyclotron         | $f_c=eB/(2\pi\gamma m_\mu)=6.705\,\mathrm{MHz}$; one lap takes $149.1\,\mathrm{ns}$ (Fig. 1 inset: bins of 149.2 ns, one per lap) |
| Anomalous         | $f_a=a_\mu eB/(2\pi m_\mu)=229.08\,\mathrm{kHz}$; one wiggle takes $4.365\,\mathrm{\mu s}$ (Table II offsets start at 229 077 Hz) |
| Laps per wiggle   | $f_c/f_a=1/(a_\mu\gamma)=29.3$                                                                                                    |
| Spin gain per lap | $360^\circ\times a_\mu\gamma=12.3^\circ$                                                                                          |

---
[[02 The quantity - magnetic moments, g and the anomaly|← previous]]  ·  [[Muon g-2 paper from zero|Index]]  ·  [[04 The storage ring - magic momentum, focusing, time dilation|next →]]
