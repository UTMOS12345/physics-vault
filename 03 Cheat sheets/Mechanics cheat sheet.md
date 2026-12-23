---
tags: [cheatsheet, mechanics]
---

PDF version: [[Mechanics_cheat_sheet.pdf]]


## 0. Constants and which law to use

$g=9.81\,\mathrm{m/s^2}$, $G=6.674\times10^{-11}\,\mathrm{N\,m^2/kg^2}$, $GM_E=3.986\times10^{14}\,\mathrm{m^3/s^2}$, $R_E=6371\,\mathrm{km}$, $R=8.314\,\mathrm{J/(mol\,K)}$.

| The question asks about...            | Use                                             |
|:--------------------------------------|:------------------------------------------------|
| forces or acceleration at one instant | Newton, $\sum\vec F=m\vec a$ per body, per axis |
| speed after a path, height reached    | energy (+ heat if friction)                     |
| collision, explosion, recoil          | momentum (energy only if elastic)               |
| spinning, rolling, torque             | $\tau=I\alpha$, $L=I\omega$, rolling energy     |
| repeating motion                      | find $\omega$ (SHM)                             |

**Every problem:** Picture (free-body diagram for *each* body) $\to$ Physics (name the law) $\to$ Chain $\to$ Solve in symbols, then numbers $\to$ Check (units, limits).

## 1. Kinematics

$$
v=v_0+at,\qquad x=v_0t+\tfrac12at^2,\qquad v^2=v_0^2+2as,\qquad a=v\frac{dv}{dx}
$$

|                                                 |                                                                                                                       |
|:------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------|
| Projectile ($v_0$, angle $\theta$, flat ground) | $t=\dfrac{2v_0\sin\theta}{g}$, $H=\dfrac{v_0^2\sin^2\theta}{2g}$, $R=\dfrac{v_0^2\sin2\theta}{g}$ (max at $45^\circ$) |
| Trajectory                                      | $y=x\tan\theta-\dfrac{gx^2}{2v_0^2\cos^2\theta}$                                                                      |
| Thrown horizontally from $h$                    | $t=\sqrt{2h/g}$, range $v_0\sqrt{2h/g}$                                                                               |
| Circular motion                                 | $v=\omega r$, $a_c=v^2/r=\omega^2r$, $a_t=r\alpha$                                                                    |
| Relative velocity                               | $\vec v_{AB}=\vec v_A-\vec v_B$                                                                                       |
| River of width $d$                              | fastest: head straight across, $t=d/v_{\text{boat}}$; no drift: $\sin\theta=v_{\text{river}}/v_{\text{boat}}$         |

**Draw:** the path with $\vec v_0$ split into $x$ and $y$; $x$ and $y$ are independent.

**Trap:** at the top $v_y=0$ but $v_x\neq0$; a launch from a height is not the flat-ground formula.

## 2. Newton's laws and forces

![[mechanics_cheat_sheet-fig1.png]]

Axes along and across the slope:
$N=mg\cos\theta$
sliding down: $a=g(\sin\theta-\mu\cos\theta)$
stays at rest if $\tan\theta\le\mu_s$
friction: $f_s\le\mu_sN$, $f_k=\mu_kN$

|                                        |                                                                |
|:---------------------------------------|:---------------------------------------------------------------|
| Atwood ($m_1>m_2$)                     | $a=\dfrac{(m_1-m_2)g}{m_1+m_2}$, $T=\dfrac{2m_1m_2g}{m_1+m_2}$ |
| Block on table pulled by hanging $m_2$ | $a=\dfrac{m_2g}{m_1+m_2}$ (no friction)                        |
| Elevator accelerating up at $a$        | scale reads $N=m(g+a)$                                         |
| Flat curve, friction only              | $v_{\max}=\sqrt{\mu gr}$                                       |
| Banked curve, no friction              | $\tan\theta=v^2/(rg)$                                          |
| Conical pendulum, string $L$           | $\omega^2=g/(L\cos\theta)$                                     |
| Accelerating frame                     | add pseudo-force $-m\vec a_{\text{frame}}$                     |

**Draw:** one free-body diagram per body; take an axis along the acceleration.

**Trap:** $N\neq mg$ on slopes, in lifts and on curves; one rope means the same $|a|$ and the same $T$ (massless pulley).

## 3. Work, energy, power

$$
\begin{gathered}
W=Fs\cos\alpha,\qquad \Delta K=W_{\text{all forces}},\qquad P=\frac{dW}{dt}=Fv\\
K_1+U_1=K_2+U_2+Q_{\text{heat}},\qquad Q_{\text{friction}}=\mu N\cdot(\text{path length})\\
U_{\text{grav}}=mgh,\qquad U_{\text{spring}}=\tfrac12kx^2
\end{gathered}
$$

![[mechanics_cheat_sheet-fig2.png]]

Vertical circle on a string (or the inside of a loop):
top: $mg+T=mv^2/R\Rightarrow v_{\text{top}}\ge\sqrt{gR}$
bottom: $v\ge\sqrt{5gR}$, $T_{\text{bot}}-T_{\text{top}}=6mg$
rigid rod: $v_{\text{top}}$ may be 0, so $v_{\text{bot}}\ge\sqrt{4gR}$

|                                              |                                         |
|:---------------------------------------------|:----------------------------------------|
| Bead or block into a loop, from rest         | $H_{\min}=2.5R$                         |
| Solid ball rolling (no slipping) into a loop | $H_{\min}=2.7R$                         |
| Sliding off a smooth sphere from the top     | leaves at $\cos\theta=2/3$ ($48^\circ$) |

**Trap:** the normal force does no work; friction heat uses the path length, not the displacement.

## 4. Momentum and collisions

$$
\vec p=m\vec v,\qquad \vec F\,\Delta t=\Delta\vec p
$$
 Total $\vec p$ is conserved if there is no external force, or the collision is very short.

|                           |                                                                                        |
|:--------------------------|:---------------------------------------------------------------------------------------|
| Elastic, $m_2$ at rest    | $v_1'=\dfrac{m_1-m_2}{m_1+m_2}v_1$, $v_2'=\dfrac{2m_1}{m_1+m_2}v_1$; equal masses swap |
| Perfectly inelastic       | $V=\dfrac{m_1v_1+m_2v_2}{m_1+m_2}$                                                     |
| Kinetic energy lost in it | $\dfrac{m_1m_2(v_1-v_2)^2}{2(m_1+m_2)}$                                                |
| Restitution               | $e=\dfrac{v_2'-v_1'}{v_1-v_2}$; 1 elastic, 0 sticks                                    |
| Centre of mass            | $x_{cm}=\sum m_ix_i/\sum m_i$; moves uniformly if no external force                    |
| Explosion in flight       | centre of mass continues on the same parabola                                          |
| Rocket                    | $\Delta v=u\ln(m_0/m)$; thrust $=u\,dm/dt$                                             |
| Ballistic pendulum        | momentum for the impact, then energy for the swing                                     |

**Trap:** kinetic energy is not conserved in inelastic collisions; in 2D conserve each component.

## 5. Rotation and rolling

$$
\begin{gathered}
\tau=rF\sin\varphi=I\alpha,\qquad K_{\text{rot}}=\tfrac12I\omega^2\\ L=I\omega\quad(\text{point mass: }L=mvr)
\end{gathered}
$$

|                                     |                                |
|:------------------------------------|:-------------------------------|
| Ring / thin hoop: $MR^2$            | Disc, cylinder: $\tfrac12MR^2$ |
| Solid sphere: $\tfrac25MR^2$        | Hollow sphere: $\tfrac23MR^2$  |
| Rod about centre: $\tfrac1{12}ML^2$ | Rod about end: $\tfrac13ML^2$  |
| Parallel axis: $I=I_{cm}+Md^2$      |                                |

Rolling without slipping: $v=\omega R$, $a=\alpha R$, static friction does no work. 
$$
\begin{gathered}
K=\tfrac12mv^2\Big(1+\frac{I}{mR^2}\Big),\qquad a_{\text{incline}}=\frac{g\sin\theta}{1+I/(mR^2)}
\end{gathered}
$$
 Down a slope: sphere $\tfrac57g\sin\theta$ $>$ disc $\tfrac23g\sin\theta$ $>$ ring $\tfrac12g\sin\theta$, whatever the mass and radius.
Yo-yo (string unwinding, radius $r$): $a=g/(1+I/mr^2)$.
$L$ conserved with no external torque (skater pulls arms in: $I\downarrow$, $\omega\uparrow$, $K\uparrow$).
Equilibrium: $\sum F=0$ and $\sum\tau=0$ about *any* point; pick the point where unknown forces act. Ladder on a smooth wall at angle $\theta$ to the floor: $\mu_{\min}=1/(2\tan\theta)$.

**Trap:** rolling bodies have both kinetic energies; torque about the contact point removes friction from the equation.

## 6. Gravitation and orbits

$$
F=\frac{GMm}{r^2},\qquad g=\frac{GM}{R^2},\qquad U=-\frac{GMm}{r}
$$
 ($r$ is measured from the centre.)

|                         |                                                                                     |
|:------------------------|:------------------------------------------------------------------------------------|
| Circular orbit          | $v=\sqrt{GM/r}$, $T^2=\dfrac{4\pi^2r^3}{GM}$, $E=-\dfrac{GMm}{2r}$ ($K=-E$)         |
| Escape speed            | $\sqrt{2GM/R}$: Earth $11.2\,\mathrm{km/s}$ (orbit at surface $7.9\,\mathrm{km/s}$) |
| Geostationary           | $r=42\,200\,\mathrm{km}$ ($35\,800\,\mathrm{km}$ above the surface)                 |
| Ellipse                 | $E=-GMm/2a$, $T^2\propto a^3$, $r_pv_p=r_av_a$ (Kepler 2 = $L$ conserved)           |
| Inside a uniform planet | $g(r)=g\,r/R$; tunnel through Earth: SHM, $T=2\pi\sqrt{R/g}=84\,\mathrm{min}$       |

**Trap:** use $r=R+h$; a lower orbit is faster but has less total energy.

## 7. Oscillations

$$
\begin{gathered}
x=A\cos(\omega t+\varphi),\qquad T=\frac{2\pi}{\omega}\\ v_{\max}=A\omega,\qquad a_{\max}=A\omega^2,\qquad E=\tfrac12kA^2
\end{gathered}
$$

|                           |                                                                         |
|:--------------------------|:------------------------------------------------------------------------|
| Spring                    | $\omega=\sqrt{k/m}$ (vertical: same $\omega$, centre shifted by $mg/k$) |
| Simple pendulum           | $\omega=\sqrt{g/L}$; in a lift accelerating up: $g\to g+a$              |
| Physical pendulum         | $\omega^2=mgd/I$ ($d$ = pivot to centre of mass)                        |
| Springs parallel / series | $k_1+k_2$  /  $k_1k_2/(k_1+k_2)$                                        |
| Floating block bobbing    | $\omega^2=\rho_{\text{fluid}}gA/m$                                      |
| Any small oscillation     | $\omega^2=U''(x_0)/m$, or write $\ddot x=-\omega^2x$                    |

**Trap:** a spring's period does not depend on $g$; a pendulum's does not depend on mass or amplitude (small angles).

## 8. Fluids and heat essentials

$$
\begin{gathered}
p=p_0+\rho gh,\qquad F_{\text{buoy}}=\rho_{\text{fluid}}gV_{\text{sub}},\qquad \frac{V_{\text{sub}}}{V}=\frac{\rho_{\text{obj}}}{\rho_{\text{fluid}}}\\
A_1v_1=A_2v_2,\qquad p+\tfrac12\rho v^2+\rho gh=\text{const},\qquad v_{\text{hole}}=\sqrt{2gh}
\end{gathered}
$$
 **Heat:** $Q=mc\Delta T$, melting $Q=m\lambda$; heat lost = heat gained. *First check whether all the ice melts or all the steam condenses.* 
$$
\begin{gathered}
pV=nRT,\qquad Q=\Delta U+W\\ \Delta U=\tfrac32nR\Delta T\ \text{(monatomic)},\quad \tfrac52nR\Delta T\ \text{(diatomic)}\\
W_{\text{isobaric}}=p\Delta V,\qquad W_{\text{isothermal}}=nRT\ln\frac{V_2}{V_1}\\ pV^\gamma=\text{const (adiabatic)}
\end{gathered}
$$

**Trap:** temperatures in kelvin in every gas law; the melted ice must also be warmed.

## Traps checklist before you hand in

1.  A free-body diagram for every body, before any equation.

2.  One sign convention, fixed at the start.

3.  Right conservation law? Energy is lost in inelastic collisions and to friction.

4.  Rolling: add the rotational kinetic energy.

5.  Gravity: $r$ from the centre, $r=R+h$.

6.  Units: km$\to$m, g$\to$kg, cm$^2\to$m$^2$, $^\circ$C$\to$K.

7.  Limits: does the answer behave for $\theta\to0$, $\mu\to0$, $m_2\to\infty$?

8.  Symbols first, then numbers, boxed with units. Never blank.
