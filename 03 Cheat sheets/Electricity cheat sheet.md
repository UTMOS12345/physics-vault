---
tags: [cheatsheet, electrodynamics]
---

PDF version: [[Electricity_cheat_sheet.pdf]]


## 0. Constants and the 5-step method

|                         |                                                                                                  |
|:------------------------|:-------------------------------------------------------------------------------------------------|
| $k=1/4\pi\varepsilon_0$ | $8.99\times10^{9}\,\mathrm{N\,m^2/C^2}$                                                          |
| $\varepsilon_0$         | $8.85\times10^{-12}\,\mathrm{F/m}$                                                               |
| $\mu_0$                 | $4\pi\times10^{-7}\,\mathrm{T\,m/A}$ ($\mu_0/4\pi=10^{-7}$)                                      |
| $e$; $h$                | $1.602\times10^{-19}\,\mathrm{C}$; $6.63\times10^{-34}\,\mathrm{J\,s}$                           |
| $m_e$; $m_p$            | $9.11\times10^{-31}\,\mathrm{kg}=0.511\,\mathrm{MeV}/c^2$; $938\,\mathrm{MeV}/c^2$               |
| $c$                     | $3.00\times10^{8}\,\mathrm{m/s}=1/\sqrt{\mu_0\varepsilon_0}$                                     |
| $ke^2$                  | $1.44\,\mathrm{eV\,nm}=1.44\,\mathrm{MeV\,fm}$; $1\,\mathrm{eV}=1.602\times10^{-19}\,\mathrm{J}$ |

**Every problem:** **1 Picture** (charges/currents, field arrows, axes, the surface or loop) $\to$ **2 Physics** (name the law, write it in symbols) $\to$ **3 Chain** (symmetry, what cancels) $\to$ **4 Solve** (symbols to the end, then numbers with units) $\to$ **5 Check** (units, limits $x\to0,\infty$, sign and direction).

## 1. Coulomb's law and electric field

$$
F=k\frac{q_1q_2}{r^2},\qquad \vec E=\frac{\vec F}{q},\qquad \vec E_{\text{tot}}=\sum_i\vec E_i\ \text{(vectors!)}
$$

| Source                                                                          | Field $E$                                                                                                                       |
|:--------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------|
| Point charge $q$                                                                | $kq/r^2$, away from $+$, toward $-$                                                                                             |
| Ring $Q$, radius $R$, axis at $x$                                               | $\dfrac{kQx}{(R^2+x^2)^{3/2}}$; 0 at centre, max at $x=R/\sqrt2$                                                                |
| Rod $\lambda$, distance $d$, ends at $\alpha_1,\alpha_2$ from the perpendicular | $E_\perp=\dfrac{k\lambda}{d}(\sin\alpha_2-\sin\alpha_1)$, $E_\parallel=\dfrac{k\lambda}{d}\vert \cos\alpha_1-\cos\alpha_2\vert$ |
| Symmetric rod, half-angle $\alpha_0$                                            | $2k\lambda\sin\alpha_0/d$                                                                                                       |
| Infinite line $\lambda$                                                         | $2k\lambda/r=\lambda/(2\pi\varepsilon_0 r)$                                                                                     |
| Disc $\sigma$, radius $R$, axis at $x$                                          | $\dfrac{\sigma}{2\varepsilon_0}\Big(1-\dfrac{x}{\sqrt{x^2+R^2}}\Big)$                                                           |
| Infinite plane $\sigma$                                                         | $\sigma/2\varepsilon_0$ at any distance                                                                                         |
| Plates $+\sigma,-\sigma$                                                        | $\sigma/\varepsilon_0$ between, 0 outside                                                                                       |
| Dipole $p=qd$, far                                                              | $2kp/r^3$ on axis, $kp/r^3$ on bisector; torque $pE\sin\theta$, energy $-pE\cos\theta$                                          |

![[electricity_cheat_sheet-fig1.png]]

Slice trick: a piece seen under angle $d\alpha$ gives $dE=k\lambda\,d\alpha/d$, pointing away from the piece. Angles are signed from the perpendicular foot.

Between plates (length $L$, entry speed $v_0$): 
$$
a=\frac{qE}{m},\qquad y_{\text{exit}}=\frac{qEL^2}{2mv_0^2},\qquad \tan\theta=\frac{qEL}{mv_0^2}
$$
 Third charge in equilibrium between same-sign $q_1,q_2$ (distance $L$): $x=\dfrac{L\sqrt{q_1}}{\sqrt{q_1}+\sqrt{q_2}}$ from $q_1$, whatever its own charge.

**Draw:** one arrow per source at the point, then components; symmetric pairs cancel sideways.

**Trap:** add vectors, not magnitudes; a negative charge's field points toward it.

## 2. Gauss's law

$$
\oint\vec E\cdot d\vec A=\frac{Q_{\text{enc}}}{\varepsilon_0}
$$
 Sphere: $E\cdot4\pi r^2=Q_{\text{enc}}/\varepsilon_0$. Cylinder: $E\cdot2\pi rL=Q_{\text{enc}}/\varepsilon_0$. Pillbox: $\sigma/2\varepsilon_0$ (sheet), $\sigma/\varepsilon_0$ (just outside a conductor).

| Object                 | Inside                               | Outside                     |
|:-----------------------|:-------------------------------------|:----------------------------|
| Uniform ball $Q,R$     | $kQr/R^3$                            | $kQ/r^2$                    |
| Thin shell $Q$         | $0$                                  | $kQ/r^2$                    |
| Thick shell $a<r<b$    | $\dfrac{kQ(r^3-a^3)}{(b^3-a^3)r^2}$  | $kQ/r^2$                    |
| Long cylinder $\rho,R$ | $\rho r/2\varepsilon_0$              | $\rho R^2/2\varepsilon_0 r$ |
| Coax, inner $\lambda$  | $\lambda/2\pi\varepsilon_0r$ between | 0 if outer has $-\lambda$   |

$$
\begin{gathered}
\text{cavity (offset }\vec d\text{): }\vec E=\frac{\rho\,\vec d}{3\varepsilon_0}\ \text{uniform}\\ \text{tunnel through the ball: }\omega^2=\frac{kQ|q|}{mR^3}\ \text{(SHM)}
\end{gathered}
$$

**Draw:** the Gaussian surface through the point where you want $E$, matching the symmetry.

**Trap:** inside a ball $Q_{\text{enc}}=Qr^3/R^3$; a cavity = full ball $(+\rho)$ + small ball $(-\rho)$.

## 3. Potential and energy

Potential is a scalar: add with signs, no components. 
$$
\begin{gathered}
V=\frac{kq}{r},\quad E_x=-\frac{dV}{dx},\quad \Delta V=-\!\int\!\vec E\cdot d\vec l\\ \Delta K=-q\Delta V,\qquad W=\sum_{i<j}\frac{kq_iq_j}{r_{ij}}\ \text{(each pair once)}
\end{gathered}
$$

|                                 |                                                                                                |
|:--------------------------------|:-----------------------------------------------------------------------------------------------|
| Accelerated through $U$         | $K=qU$ (1 eV per volt per $e$); uniform field $\Delta V=Ed$                                    |
| Equilateral triangle of $q$     | $W=3kq^2/a$                                                                                    |
| Closest approach (fixed target) | $r_{\min}=kq_1q_2/K$; $1.44\,\mathrm{MeV\,fm}\cdot Z_1Z_2/K$                                   |
| Two charges released            | $m_1v_1=m_2v_2$ and $\tfrac12m_1v_1^2+\tfrac12m_2v_2^2=kq_1q_2\big(\tfrac1{r_0}-\tfrac1r\big)$ |
| Conducting sphere               | $V=kQ/R$ on and inside                                                                         |
| Two spheres joined              | same $V$: $Q_1/R_1=Q_2/R_2$, $\sigma\propto1/R$                                                |
| Field energy                    | $u=\varepsilon_0E^2/2$; shell $kQ^2/2R$, ball $3kQ^2/5R$                                       |

**Draw:** start and end with their potentials; field lines cross equipotentials at $90^\circ$.

**Trap:** $V=0$ does not mean $E=0$ (dipole midpoint); $E=0$ does not mean $V=0$ (inside a sphere).

## 4. Conductors and image charges

Inside a conductor $E=0$, $V=$ const; charge on the surface; $E=\sigma/\varepsilon_0$ just outside, perpendicular.

![[electricity_cheat_sheet-fig2.png]]

![[electricity_cheat_sheet-fig3.png]]

filled = real charge, hollow = image

$$
F=\frac{kq^2}{(2d)^2}=\frac{kq^2}{4d^2}\ \text{(attracts)},\qquad W_{\infty\to d}=-\frac{kq^2}{4d}
$$
 **Why $\tfrac12$:** the image moves with you and the field exists only on the real side, so only half the two-charge energy is real: 
$$
W=\tfrac12\sum_i q_i\,\varphi_{\text{images}}(\text{at }q_i)
$$

|                                        |                                                                                                                                                                        |
|:---------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| $90^\circ$ corner, $d$ from both walls | images $-q,-q$ at $2d$; $+q$ at $2\sqrt2d$. $W=-\dfrac{(2\sqrt2-1)kq^2}{4\sqrt2\,d}\approx-0.32\,\dfrac{kq^2}{d}$; $F\approx0.23\,\dfrac{kq^2}{d^2}$ toward the corner |
| Grounded sphere $R$, $q$ at $a$        | $q'=-qR/a$ at $R^2/a$; $F=\dfrac{kq^2Ra}{(a^2-R^2)^2}$                                                                                                                 |
| Isolated neutral sphere                | add $+qR/a$ at the centre                                                                                                                                              |
| Electron 1 nm from metal               | $F=5.8\times10^{-11}\,\mathrm{N}$, $W=-0.36\,\mathrm{eV}$                                                                                                              |
| Induced $\sigma$ on a plane            | $\sigma(\rho)=-\dfrac{qd}{2\pi(\rho^2+d^2)^{3/2}}$, total $-q$                                                                                                         |

**Draw:** metal, real charge, every mirror charge; then forget the metal.

**Trap:** forces come straight from the images; energy needs the $\tfrac12$.

## 5. Capacitors

First decide: battery connected $\Rightarrow U$ fixed; disconnected $\Rightarrow Q$ fixed. 
$$
\begin{gathered}
C=\frac QU,\qquad C_{\text{plates}}=\frac{\varepsilon\varepsilon_0S}{d}\\ W=\frac{QU}2=\frac{CU^2}2=\frac{Q^2}{2C},\qquad u=\frac{\varepsilon\varepsilon_0E^2}{2}
\end{gathered}
$$

|                             |                                                                               |
|:----------------------------|:------------------------------------------------------------------------------|
| Sphere $R$; spherical $a<b$ | $4\pi\varepsilon_0R$; $4\pi\varepsilon_0ab/(b-a)$                             |
| Cylindrical, length $L$     | $2\pi\varepsilon\varepsilon_0L/\ln(b/a)$                                      |
| Series; parallel            | $1/C=\sum1/C_i$ (same $Q$); $C=\sum C_i$ (same $U$)                           |
| Slab $t$ in gap $d$         | dielectric $\varepsilon_0S/(d-t+t/\varepsilon)$; metal $\varepsilon_0S/(d-t)$ |

| Change               | Connected ($U$ fixed)                                                                  | Disconnected ($Q$ fixed)                                                    |
|:---------------------|:---------------------------------------------------------------------------------------|:----------------------------------------------------------------------------|
| Insert $\varepsilon$ | $C\!\times\!\varepsilon$, $Q\!\times\!\varepsilon$, $E$ same, $W\!\times\!\varepsilon$ | $C\!\times\!\varepsilon$, $U/\varepsilon$, $E/\varepsilon$, $W/\varepsilon$ |
| Double $d$           | $C/2$, $Q/2$, $E/2$, $W/2$                                                             | $C/2$, $U\!\times\!2$, $E$ same, $W\!\times\!2$                             |

$$
F_{\text{plates}}=\frac{Q^2}{2\varepsilon_0S}=\frac{QE}{2},\qquad F_{\text{dielectric pulled in}}=\frac{\varepsilon_0(\varepsilon-1)bU^2}{2d}
$$
 Battery charges $C$ through any $R$: gives $C\mathcal E^2$, stores $C\mathcal E^2/2$, heat $C\mathcal E^2/2$.
Two capacitors joined: $U=\dfrac{Q_1+Q_2}{C_1+C_2}$, lost $\dfrac{C_1C_2(U_1-U_2)^2}{2(C_1+C_2)}$.
Virtual work: $F=-dW/dx$ at const $Q$; $F=+dW/dx$ at const $U$.

**Draw:** the circuit with $+/-$ on each plate; write "$Q$ const" or "$U$ const" in a box.

**Trap:** joined with opposite polarity: $Q_1-Q_2$; plate force has the $\tfrac12$ (each plate feels only the other's $\sigma/2\varepsilon_0$).

## 6. DC circuits and RC

$$
\begin{gathered}
I=nqv_dS,\quad R=\rho\frac LS,\quad U=IR\\ P=UI=I^2R=\frac{U^2}R,\qquad I=\frac{\mathcal E}{R+r}
\end{gathered}
$$
 **Kirchhoff:** junction $\sum I_{\text{in}}=\sum I_{\text{out}}$; loop: battery $-\to+$ is $+\mathcal E$, across $R$ along $I$ is $-IR$. Negative current = opposite direction.
Symmetry: equal-potential points can be joined or cut.

|                                         |                                                        |
|:----------------------------------------|:-------------------------------------------------------|
| Max power into load                     | $R=r$, $P=\mathcal E^2/4r$; terminal $U=\mathcal E-Ir$ |
| Cube: opposite / face diagonal / edge   | $5R/6$  /  $3R/4$  /  $7R/12$                          |
| Infinite ladder ($R$ series, $R$ shunt) | $R(1+\sqrt5)/2$                                        |
| Ideal ammeter / voltmeter               | $0\,\Omega$ in series / $\infty$ in parallel           |

$$
\begin{gathered}
\text{charge: } q=C\mathcal E(1-e^{-t/RC}),\quad I=\frac{\mathcal E}{R}e^{-t/RC}\\ \text{discharge: } q=q_0e^{-t/RC},\quad t_{1/2}=RC\ln2
\end{gathered}
$$
 At $t=0$ an empty $C$ is a wire; at $t\to\infty$ it is a break.

**Draw:** potential at every node, pick current directions, go round each loop once.

**Trap:** heat in $R$ while discharging $=q_0^2/2C$, independent of $R$.

## 7. Magnetic field of currents

Split any wire into straight pieces and arcs; add with directions from the right-hand grip. 
$$
d\vec B=\frac{\mu_0}{4\pi}\frac{I\,d\vec l\times\hat r}{r^2},\qquad \oint\vec B\cdot d\vec l=\mu_0I_{\text{enc}}
$$

| Source                                                                               | $B$                                                 |
|:-------------------------------------------------------------------------------------|:----------------------------------------------------|
| Segment, distance $d$, angles $\theta_1,\theta_2$ between wire and lines to its ends | $\dfrac{\mu_0I}{4\pi d}(\cos\theta_1-\cos\theta_2)$ |
| Infinite wire; semi-infinite (beside its end)                                        | $\mu_0I/2\pi d$; $\mu_0I/4\pi d$                    |
| Loop centre; arc $\varphi$ (rad)                                                     | $\mu_0I/2R$; $\mu_0I\varphi/4\pi R$                 |
| Loop on axis at $x$                                                                  | $\mu_0IR^2/2(R^2+x^2)^{3/2}$                        |
| Square side $a$, centre                                                              | $2\sqrt2\,\mu_0I/\pi a$                             |
| Hairpin (semicircle + 2 long legs)                                                   | $\dfrac{\mu_0I}{4R}\big(1+\tfrac2\pi\big)$          |
| Solenoid ($n$ turns/m); toroid                                                       | $\mu_0nI$ inside; $\mu_0NI/2\pi r$                  |
| Thick wire $R$                                                                       | in $\mu_0Ir/2\pi R^2$, out $\mu_0I/2\pi r$          |
| Sheet, $K$ (A/m)                                                                     | $\mu_0K/2$                                          |

Compass beside a wire: $\tan\theta=B_{\text{wire}}/B_{\text{Earth,hor}}$.

**Draw:** $\otimes$ into page, $\odot$ out; thumb along $I$, fingers along $B$; mark each piece's direction before adding.

**Trap:** a point on the line of a straight piece gets 0 from it; opposite currents add between the wires.

## Traps checklist before you hand in

1.  Negative charge: force and field direction flipped?

2.  $E,F,B$ added as vectors; $V$ and energy as signed scalars.

3.  The $\tfrac12$s: image energy, plate force, $W=QU/2$.

4.  Capacitor: is $Q$ or $U$ constant?

5.  Relativity needed? $K\sim mc^2\Rightarrow p=\gamma mv$.

6.  Units: eV$\leftrightarrow$J, cm$\to$m, $\mu=10^{-6}$, n $=10^{-9}$; $k$ vs $\varepsilon_0$.

7.  Every segment's $\otimes/\odot$ checked with the right hand.

8.  Limits: far away does it become a point charge / infinite wire?

9.  Symbols first, then the number, boxed with units. Never blank: the setup earns points.

## 8. Magnetic forces

$\vec F\perp\vec v$: no work, speed constant, circle or helix. 
$$
\begin{gathered}
\vec F=q(\vec E+\vec v\times\vec B),\qquad r=\frac{mv}{qB}=\frac{p}{qB}\\ T=\frac{2\pi m}{qB},\qquad \omega=\frac{qB}{m}
\end{gathered}
$$

![[electricity_cheat_sheet-fig4.png]]

$$
\begin{gathered}
\text{helix: } r=\frac{mv\sin\alpha}{qB}\\ h=\frac{2\pi mv\cos\alpha}{qB}\\ \text{after }U:\ v=\sqrt{\frac{2qU}{m}},\ r=\frac1B\sqrt{\frac{2mU}{q}}
\end{gathered}
$$

|                                |                                                                     |
|:-------------------------------|:--------------------------------------------------------------------|
| Velocity selector ($E\perp B$) | passes $v=E/B$                                                      |
| Mass spectrometer              | $r=mv/qB$; isotopes land $2\Delta r$ apart                          |
| Cyclotron                      | $f=qB/2\pi m$, $K_{\max}=(qBR)^2/2m$                                |
| Hall (thickness $t$ along $B$) | $U_H=IB/(nqt)$                                                      |
| Field strip of width $L$       | crosses only if $r>L$; $\sin\theta=L/r$                             |
| Wire; two parallel wires       | $F=BIL\sin\alpha$; $F/L=\mu_0I_1I_2/2\pi d$, same direction attract |
| Loop, $N$ turns, area $A$      | $\mu=NIA$, $\tau=\mu B\sin\theta$, $U=-\mu B\cos\theta$             |

**Draw:** $v$, $B$ ($\otimes/\odot$), $F=qv\times B$ at entry; the centre lies along $F$ at distance $r$.

**Trap:** electrons: reverse the right-hand result; $T$ does not depend on speed (until relativity).

## 9. Induction

$$
\Phi=BS\cos\alpha,\qquad \mathcal E=-N\frac{d\Phi}{dt},\qquad q_{\text{passed}}=\frac{N\,\Delta\Phi}{R}
$$
 **Lenz, 4 steps:** (1) which flux changes, which way? (2) the loop makes its own $B$ against the change; (3) right-hand grip $\to$ current direction; (4) the force opposes the motion.

| What changes                   | EMF                     |
|:-------------------------------|:------------------------|
| $B$ in time; area (rod at $v$) | $S\,dB/dt$; $BLv$       |
| Angle (coil at $\omega$)       | $NBS\omega\sin\omega t$ |
| Rod $L$ spinning about one end | $B\omega L^2/2$         |

Rails ($R$, length $L$): $I=BLv/R$, braking $F=B^2L^2v/R$.
Pulled by $F_0$: $v_{\text{term}}=F_0R/B^2L^2$; falling loop: $v=mgR/B^2L^2$.
Launched at $v_0$, no force: $v=v_0e^{-t/\tau}$, $\tau=mR/B^2L^2$, stops after $mv_0R/B^2L^2$.
Energy check: $Fv=I^2R$. Induced $E$ around a solenoid of radius $a$:
$$
E_{\text{in}}=\frac r2\frac{dB}{dt},\qquad E_{\text{out}}=\frac{a^2}{2r}\frac{dB}{dt}
$$

|        |                                                   |
|:-------|:--------------------------------------------------|
| Self   | $\mathcal E=-L\,dI/dt$; solenoid $L=\mu_0N^2S/l$  |
| Energy | $LI^2/2$; density $B^2/2\mu_0$                    |
| RL     | $I=\frac{\mathcal E}{R}(1-e^{-tR/L})$, $\tau=L/R$ |
| LC     | $\omega=1/\sqrt{LC}$, $I_0=U_0\sqrt{C/L}$         |
| Mutual | $\mathcal E_2=-M\,dI_1/dt$                        |

**Draw:** loop, $B$ ($\otimes/\odot$), the change, then induced $I$ and the force.

**Trap:** flux uses only the part of $B$ perpendicular to the area; multiply by $N$.

## 10. Maxwell's equations and EM waves

$$
\begin{gathered}
\oint\vec E\cdot d\vec A=\frac Q{\varepsilon_0},\qquad \oint\vec B\cdot d\vec A=0\\ \oint\vec E\cdot d\vec l=-\frac{d\Phi_B}{dt},\qquad \oint\vec B\cdot d\vec l=\mu_0\Big(I+\varepsilon_0\frac{d\Phi_E}{dt}\Big)
\end{gathered}
$$
 Charging capacitor (plates radius $R$): $I_d=\varepsilon_0\,d\Phi_E/dt=I$; $B=\mu_0Ir/2\pi R^2$ ($r<R$), $\mu_0I/2\pi r$ ($r>R$). 
$$
\begin{gathered}
E=cB,\qquad I=\tfrac12c\varepsilon_0E_0^2=\frac{E_0B_0}{2\mu_0}=\frac{P}{4\pi r^2}\\ p_{\text{rad}}=\frac Ic\ \text{(absorbed)},\qquad \frac{2I}c\ \text{(reflected)}
\end{gathered}
$$

|                                        |                                                                                         |
|:---------------------------------------|:----------------------------------------------------------------------------------------|
| Directions                             | $E\perp B\perp$ travel; $\vec E\times\vec B$ along travel                               |
| Sunlight $1.36\,\mathrm{kW/m^2}$       | $E_0\approx1.0\,\mathrm{kV/m}$, $B_0\approx3.4\,\mathrm{\mu T}$, $4.5\,\mathrm{\mu Pa}$ |
| Photon                                 | $E=hf$, $p=E/c=h/\lambda$                                                               |
| Unpolarised through polariser          | $I/2$; Malus $I=I_0\cos^2\theta$                                                        |
| Polarisers $0^\circ,45^\circ,90^\circ$ | $I_0/8$                                                                                 |
| Brewster                               | $\tan\theta_B=n_2/n_1$; reflected fully polarised, $\perp$ refracted                    |
| Visible                                | $400$--$700\,\mathrm{nm}$                                                               |

**Trap:** intensity $\propto$ amplitude$^2$; the first polariser halves unpolarised light.

## 11. Fast charges and the g$-$2 paper

Use relativity when $K$ is not tiny vs $mc^2$ (electrons above $\sim50\,\mathrm{keV}$); $r=p/qB$ still holds. 
$$
\begin{gathered}
\gamma=\frac1{\sqrt{1-v^2/c^2}},\quad p=\gamma mv,\quad E=\gamma mc^2,\quad K=(\gamma-1)mc^2\\ E^2=(pc)^2+(mc^2)^2,\qquad \frac vc=\frac{pc}E
\end{gathered}
$$

|                     |                                                                                                         |
|:--------------------|:--------------------------------------------------------------------------------------------------------|
| After $U$           | $\gamma=1+qU/mc^2$; electron 100 kV: $\gamma=1.196$, $v=0.55c$ (classical $0.63c$)                      |
| From $K$            | $pc=\sqrt{K^2+2Kmc^2}$; 1 MeV electron: $pc=1.42\,\mathrm{MeV}$                                         |
| Radius (charge $e$) | $p\,[\mathrm{GeV}/c]=0.3\,B\,[\mathrm T]\,r\,[\mathrm m]$; 1 MeV $e^-$ in 0.1 T: 4.7 cm (classical 3.4) |
| Cyclotron freq.     | $\omega=qB/\gamma m$ (drops as $\gamma$ grows); lab lifetime $\gamma\tau$                               |

**g$-$2 in six lines:** 
$$
\omega_c=\frac{eB}{\gamma m},\quad \omega_s=\frac{eB}{m}\Big(a+\frac1\gamma\Big),\quad \omega_a=\omega_s-\omega_c=a\frac{eB}{m}
$$
 
$$
\begin{gathered}
\gamma_{\text{magic}}=\sqrt{1+\tfrac1a}=29.3,\qquad p=\frac{mc}{\sqrt a}=3.094\,\mathrm{GeV}/c\\ R=\frac p{eB}=7.112\,\mathrm{m}\quad (B=1.4513\,\mathrm{T})
\end{gathered}
$$
 
$$
\begin{gathered}
\gamma\tau=64.4\,\mathrm{\mu s},\qquad a_\mu=\frac{\omega_a}{\omega_p}\cdot\frac{\mu'_p}{\mu_B}\cdot\frac{m_\mu}{m_e}\\ \sigma=\sqrt{\sigma_1^2+\sigma_2^2+\dots},\qquad \sigma_{\text{stat}}\propto\frac1{\sqrt N}
\end{gathered}
$$
 $f_c=6.705\,\mathrm{MHz}$ (149 ns/lap), $f_a=229\,077\,\mathrm{Hz}$ (4.37 $\mu$s/wiggle), 29.3 laps per wiggle, $12.3^\circ$ spin gain per lap, final precision 127 ppb. Wiggle: $N=N_0e^{-t/\gamma\tau}[1+A\cos(\omega_at-\varphi)]$.

**Trap:** forgetting $\gamma$ in $r=\gamma mv/qB$ and in $\omega_c$.
