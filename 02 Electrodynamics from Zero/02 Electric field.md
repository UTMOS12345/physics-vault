---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Chapter 1 asked "what force does this charge feel?". A field answers the question once for every point: a charge changes the space around it, and any charge put there feels $F=qE$. Fields add like arrows, and with symmetry even a rod or a whole plane becomes easy.
>

## Definition

$$
\vec E=\frac{\vec F}{q}\quad[\mathrm{N/C}=\mathrm{V/m}],\qquad E_{\rm point}=\frac{kq}{r^2},\qquad \vec F=q\vec E.
$$
 $\vec E$ points away from $+$ charges and toward $-$ charges. A negative charge is pushed *against* $\vec E$. A charge's own field never pushes the charge itself.

## Superposition: the one rule

The field of many charges is the **vector sum** of their separate fields.

![[ed02-fig1.png]]

> [!example] Worked problem 2.1: field of two charges
>
> *$+2\,\mathrm{\mu C}$ at $(0,0)$ and $-2\,\mathrm{\mu C}$ at $(0.30\,\mathrm{m},0)$. Find $\vec E$ at $P=(0.15\,\mathrm{m},\,0.20\,\mathrm{m})$.*
>
> **Picture.** As above: one arrow from each charge at $P$.
>
> **Distances.** Both are $\sqrt{0.15^2+0.20^2}=0.25\,\mathrm{m}$.
>
> **Sizes.** $E_1=E_2=\dfrac{9\cdot10^9\cdot2\cdot10^{-6}}{0.25^2}=2.88\cdot10^5\,\mathrm{V/m}$.
>
> **Components.** Each arrow makes the same angle with the $x$-axis; its $x$-part is $0.15/0.25=0.6$ of its length. The $y$-parts are equal and opposite, so they cancel.
>
> **Answer.** $E=2\cdot0.6\cdot2.88\cdot10^5=\boxed{3.5\cdot 10^5\,\mathrm{V/m}}$, along $+x$, toward the negative charge.
>
> **Check.** Halfway between a $+$ and a $-$ charge the field must point from $+$ toward $-$. It does.
>

## Continuous charges: slice, use symmetry, add

Cut the object into tiny charges $dq$, give each its point-charge field $dE=k\,dq/r^2$, and add. **Before you integrate, use symmetry**: pieces on opposite sides cancel their sideways parts, so only one component survives. The vector problem becomes a sum of numbers.

#### The ring

(charge $q$, radius $R$), field on its axis at distance $x$:

![[ed02-fig2.png]]

1.  Every piece is the same distance $r=\sqrt{R^2+x^2}$ from $P$.

2.  Opposite pieces cancel sideways; each keeps only its part along the axis, $dE\cos\theta$, with $\cos\theta=x/r$.

3.  All pieces have the same $r$ and $\theta$, so adding them just replaces $dq$ by $q$:

$$
E_{\rm ring}=\frac{kq}{r^2}\cdot\frac{x}{r}=\frac{kqx}{(R^2+x^2)^{3/2}}.
$$
 **Checks:** at the centre ($x=0$) everything cancels, $E=0$. Far away ($x\gg R$) $E\to kq/x^2$: the ring looks like a point.

#### The rod

(charge $q$, length $l$, $\lambda=q/l$ per metre), at distance $r$ on its perpendicular bisector.

![[ed02-fig3.png]]

Each slice pushes $P$ *away from itself*, so the upper slice pushes down-and-out and the lower slice up-and-out. In pairs, the parts along the rod cancel and the parts away from it add. Describe each slice by the angle $\theta$ at which $P$ sees it (measured from the perpendicular). Its height is $y=r\tan\theta$, so $dy=r\,d\theta/\cos^2\theta$ and its distance is $r/\cos\theta$. Its contribution away from the rod is 
$$
dE_\perp=\frac{k\lambda\,dy}{(r/\cos\theta)^2}\cos\theta=\frac{k\lambda}{r}\cos\theta\,d\theta
\quad\Rightarrow\quad
E=\frac{k\lambda}{r}\left(\sin\theta_2-\sin\theta_1\right).
$$
 This angle formula works for *any* straight charged segment. On the bisector the ends are seen at $\pm\theta_0$ with $\sin\theta_0=\dfrac{l/2}{\sqrt{r^2+l^2/4}}$, so 
$$
E_{\rm rod}=\frac{2k\lambda}{r}\sin\theta_0=\frac{kq}{r\sqrt{r^2+l^2/4}}.
$$
 **The two limits tell the physics.** Far away ($r\gg l$): $E\to kq/r^2$, a point. Very close ($r\ll l$): $E\to 2k\lambda/r$, an endless line, whose field falls only as $1/r$, because moving away from a long line, more of the line points almost straight at you.

#### The infinite plane

(charge $\sigma$ per m$^2$). Build it from rings. A ring of radius $\rho$ and width $d\rho$ holds $dq=\sigma\,2\pi\rho\,d\rho$ and gives $dE=k\,dq\,x/(\rho^2+x^2)^{3/2}$ on the axis. Adding rings out to radius $R$: 
$$
E_{\rm disc}=2\pi k\sigma\left(1-\frac{x}{\sqrt{x^2+R^2}}\right)\xrightarrow{\;R\to\infty\;}2\pi k\sigma=\frac{\sigma}{2\varepsilon_0}.
$$
 The answer **does not depend on the distance**: a plane is so large that moving away loses nothing. Between two opposite plates (a capacitor) the two fields add to $\sigma/\varepsilon_0$; outside they cancel.

> [!example] Worked problem 2.2: ring, then an oscillating electron
>
> *A ring of radius $5\,\mathrm{cm}$ carries $10\,\mathrm{nC}$. (a) Find $E$ on its axis $12\,\mathrm{cm}$ from the centre. (b) An electron is released on the axis close to the centre. Describe its motion.*
>
> **(a).** $r=\sqrt{5^2+12^2}=13\,\mathrm{cm}$, so $E=\dfrac{9\cdot10^9\cdot10^{-8}\cdot0.12}{0.13^3}=\boxed{4.9\,\mathrm{kV/m}}$, along the axis away from the ring.
>
> **(b) Physics.** Near the centre ($x\ll R$) the ring formula becomes $E\approx kqx/R^3$. The electron feels $F=-eE=-\dfrac{ekq}{R^3}x$: a force proportional to the displacement and pointing back to the centre. That is a spring.
>
> **Solve.** For a spring $\omega=\sqrt{k_{\rm eff}/m}$ with $k_{\rm eff}=ekq/R^3$: 
> $$
> \omega=\sqrt{\frac{ekq}{mR^3}}=\sqrt{\frac{1.6\cdot10^{-19}\cdot9\cdot10^{9}\cdot10^{-8}}{9.11\cdot10^{-31}\cdot(0.05)^3}}=\boxed{3.6\cdot 10^{8}\,\mathrm{rad/s}}.
> $$
>
>
> **Lesson.** Whenever a small-displacement approximation gives $F\propto-x$, the motion is simple harmonic. This is how "advanced" problems turn a field into an oscillation.
>

> [!example] Worked problem 2.3: an electron between deflecting plates
>
> *An electron at $v_0=2\cdot10^7\,\mathrm{m/s}$ enters between plates $L=5\,\mathrm{cm}$ long; the field $E=10^4\,\mathrm{V/m}$ points across the plates. Find the sideways deflection and the exit angle.*
>
> **Picture.** $v_0$ along the plates; the force $eE$ across them, opposite to $\vec E$ for an electron.
>
> **Physics.** A constant sideways force and an unchanged forward speed: exactly a horizontal throw, with "gravity" $a=eE/m$.
>
> **Solve.** Time between the plates $t=L/v_0$. Deflection 
> $$
> y=\frac12\frac{eE}{m}\left(\frac{L}{v_0}\right)^2=\frac{eEL^2}{2mv_0^2}=\boxed{5.5\,\mathrm{mm}},\qquad \tan\theta=\frac{v_y}{v_0}=\frac{eEL}{mv_0^2}=\frac{2y}{L}=0.22.
> $$
>
>
> **Check.** Gravity on the electron is about $10^{15}$ times weaker than $eE$, so ignoring it is safe. This is how oscilloscopes and old TV tubes steer electrons.
>

> [!example] Worked problem 2.4: rod (2025 Uzbek test, question 30)
>
> *A thin rod $10\,\mathrm{cm}$ long carries $20\,\mathrm{nC}$. Find $E$ at $5\,\mathrm{cm}$ from its middle, on the perpendicular.* 
> $$
> E=\frac{kq}{r\sqrt{r^2+l^2/4}}=\frac{9\cdot10^9\cdot2\cdot10^{-8}}{0.05\cdot\sqrt{0.05^2+0.05^2}}=\boxed{51\,\mathrm{kV/m}}.
> $$
>  **Check:** a point charge at the middle would give $kq/r^2=72\,\mathrm{kV/m}$. The rod gives less, because its far parts are farther away and push partly sideways.
>

> [!warning] Traps
>
> -   Fields add as vectors; potentials (Chapter 4) add as plain numbers.
>
> -   Use symmetry before integrating: if you are integrating a component that should cancel, you missed it.
>
> -   A single plane gives $\sigma/(2\varepsilon_0)$; two opposite plates give $\sigma/\varepsilon_0$ between them and zero outside.
>

> [!question] Practice (solutions at the end)
>
> 1.  Charges $+q$ sit at the two top corners of a square of side $a$ and $-q$ at the two bottom corners. Find $\vec E$ at the centre.
>
> 2.  Where on the axis of a charged ring is the field strongest, and how strong is it there?
>


---
[[01 Charge and Coulomb's law|← 01 Charge and Coulomb's law]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[03 Gauss's law|03 Gauss's law →]]
