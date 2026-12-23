---
tags: [g-2, research-paper]
---

## Eq. (2): why $B$ cancels (derive it)

$$
\frac{\omega_a}{\omega_p}=\frac{a_\mu eB/m_\mu}{2\mu'_pB/\hbar}=a_\mu\,\frac{e\hbar}{2m_e}\cdot\frac{m_e}{m_\mu}\cdot\frac1{\mu'_p}=a_\mu\,\frac{\mu_B}{\mu'_p}\,\frac{m_e}{m_\mu}\quad(\mu_B=e\hbar/2m_e)
$$
 
$$
\boxed{a_\mu=\frac{\omega_a}{\tilde\omega'_p}\cdot\frac{\mu'_p}{\mu_B}\cdot\frac{m_\mu}{m_e}}\qquad\text{constants (Ref.~[33]): }\frac{\mu'_p}{\mu_B}=1.5209931551\times10^{-3},\ \frac{m_\mu}{m_e}=206.7682827.
$$
 **Check, Run-1 to Run-6:** Table II gives $\mathcal R'_\mu=(370\,730\,000+88)\times10^{-11}$, so 
$$
a_\mu=0.003\,707\,300\,88\times1.5209931551\times10^{-3}\times206.7682827=1.165\,920\,70\times10^{-3}\ ✓
$$

## Eq. (1): the corrected ratio

$$
\mathcal R'_\mu=\frac{\omega_a^m\,(1+C_e+C_p+C_{pa}+C_{dd}+C_{ml})}{\langle\omega'_p\times M\rangle\,(1+B_k+B_q)}
$$
 The $C$'s correct the measured frequency; the $B$'s correct the field, and sit in the denominator. Net shift: $(347+175-33+26+0)-(-37-21)=573\approx572$ ppb (Table I). Negative $B$'s *raise* $\mathcal R'_\mu$.

## Each correction: physics and a back-of-envelope derivation

> [!example] $C_e=+347$ ppb: not every muon is exactly magic
>
> The momentum spread is about 0.1%. A muon with $\Delta p$ circulates at a radial offset $x=\frac{R_0}{1-n}\frac{\Delta p}{p}$, where the ESQ field is $E\propto x$. Near the magic $\gamma$ the coefficient $(a_\mu-\frac1{\gamma^2-1})$ is also $\propto\Delta p$. The product of two things $\propto\Delta p$ gives 
> $$
> C_e=2n(1-n)\beta^2\frac{\langle x^2\rangle}{R_0^2}.
> $$
>  Inverting with $C_e=347$ ppb, $n=0.108$, $R_0=7.112$ m: $x_{\text{rms}}=9.5$ mm and $\sigma_p/p=0.12\%$, matching "about a 0.1% relative width". Key idea: the first-order effect vanishes; that is the point of the magic momentum.
>

> [!example] $C_p=+175$ ppb: the beam bobs up and down (pitch)
>
> Vertical betatron motion tilts the momentum by a small angle $\psi$, so $B$ is not exactly perpendicular to it and the precession slows by $\psi^2/2$. A muon with vertical amplitude $A$ has $\psi_{\max}=A\sqrt n/R_0$, and averaging $\sin^2$ gives $\langle\psi^2\rangle=\psi_{\max}^2/2$: 
> $$
> C_p=\frac{\langle\psi^2\rangle}{2}=\frac{n\langle A^2\rangle}{4R_0^2}\ \Rightarrow\ A_{\text{rms}}\approx18\,\mathrm{mm}\ \text{for 175 ppb}.
> $$
>
>

> [!example] $C_{pa}=-33$ ppb, $C_{dd}=+26$ ppb, $C_{ml}=0$: the average phase drifts
>
> The detected wiggle is an average over many muons with slightly different starting phases. If the mix of detected muons changes during the fill, the average phase $\varphi_0$ drifts, and a drifting phase looks exactly like a frequency shift: $\cos(\omega t-\varphi_0(t))$ has an apparent frequency $\omega-d\varphi_0/dt$.
>
> -   $C_{pa}$: the beam's shape changes, so the calorimeters' acceptance picks different muons (phase–acceptance).
>
> -   $C_{dd}$ (differential decay): faster muons have a larger $\gamma$ and live longer, so the surviving population drifts to higher momentum. With lifetime $\gamma\tau\propto p$, the mean momentum moves at 
> $$
> \frac{d\bar p}{dt}\approx\frac{\sigma_p^2}{\bar p\,\gamma\tau_\mu}\quad(\text{A4}),\qquad C_{dd}=\frac1{\omega_a}\frac{d\varphi_0}{dp}\frac{d\bar p}{dt}\quad(\text{A3}).
> $$
>
>
> -   $C_{ml}$: momentum-dependent muon losses; now negligible.
>

---
[[06 Measuring the field with protons|← previous]]  ·  [[Muon g-2 paper from zero|Index]]  ·  [[08 Uncertainties and the statistics toolbox|next →]]
