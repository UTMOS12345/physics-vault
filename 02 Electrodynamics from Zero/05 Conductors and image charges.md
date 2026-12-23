---
tags: [electrodynamics, course]
---


> [!info] Idea
>
> Bring a charge near a piece of metal and it is pulled in, even if the metal is neutral. The metal's free electrons rearrange and create an induced charge of the opposite sign right next to it. Computing where that charge sits is hard; the *image trick* replaces it by one fake charge behind the surface. This chapter answers the 2026 regional problem: how much work it takes to bring a charge up to metal plates, and why the answer contains a factor $\tfrac12$.
>

## Why metal attracts any charge

![[ed05-fig1.png]]

A positive charge pulls the metal's free electrons to the near side; a negative charge pushes them away and leaves the near side positive. Either way the nearest induced charge has the opposite sign, so the charge is attracted. The field lines leave $q$ and end on the surface, *perpendicular to it* (inside the metal $E=0$, and a field along the surface would move charges).

## The image trick

**The rule.** A charge $q$ at distance $d$ from a large grounded metal plane: put a fake charge $-q$ at distance $d$ *behind* the plane, as in a mirror. In front of the plane, the field of "$q$ + image" is *exactly* the real field.

**Why this is allowed.** The plane is grounded, so its potential is zero everywhere. The pair $q$ and $-q$ also gives zero potential at every point of the mirror plane (each such point is equally far from both, and $kq/r-kq/r=0$). In the region in front of the metal the two situations have the same charge ($q$ alone) and the same potential on the boundary. A basic theorem of electrostatics says that then the field is the same. Behind the plane the two are different (the real field inside the metal is zero), but we never use the fake world there.

![[ed05-fig2.png]]

## The force

The image is $2d$ from the real charge, so the metal pulls with 
$$
F=\frac{kq^2}{(2d)^2}=\frac{kq^2}{4d^2},\quad\text{toward the plate.}
$$
 The same formula holds for an electron ($q=e$): its image is $+e$.

## The work to bring the charge in, and the factor $\tfrac12$

Move the charge *slowly* from very far away to distance $d$. The metal pulls it in the whole way, so you must hold it back. How much work does that take? Four steps, which together explain everything.

#### Step 1: the honest calculation.

When the charge is at distance $x$, its image is $x$ behind the plate, so $2x$ away, and the pull is $F(x)=\dfrac{kq^2}{4x^2}$. Add force times distance over the whole trip: 
$$
A_{\rm field}=\int_d^{\infty}\frac{kq^2}{4x^2}\,dx=\frac{kq^2}{4}\left[-\frac1x\right]_d^{\infty}=\frac{kq^2}{4d},\qquad A_{\rm you}=-\frac{kq^2}{4d}.
$$
 No halving was used: the result simply came out of the integral.

#### Step 2: the tempting wrong answer.

With the charge at $d$, the pair "$q$ and image" has energy $-\dfrac{kq^2}{2d}$, and it is tempting to say the work is $\dfrac{kq^2}{2d}$. That is *twice too big*. It would be right only if the image were nailed at its final position while the charge came in. Compare the two pictures at the same moment, with the charge at $x=3d$:

| Charge at $x=3d$            |      Image sits       | Distance to it |     Force      |
|:----------------------------|:---------------------:|:--------------:|:--------------:|
| fixed image (wrong)         | $d$ behind the plate  |      $4d$      | $kq^2/(16d^2)$ |
| real image (moves with $q$) | $3d$ behind the plate |      $6d$      | $kq^2/(36d^2)$ |

The real image is far away while the charge is far away; it comes close only at the end. So the real force is weaker during the whole approach, and the integrals differ by exactly a factor of two: 
$$
\int_d^{\infty}\frac{kq^2}{(x+d)^2}\,dx=\frac{kq^2}{2d}\ \ \text{(fixed image)},\qquad \int_d^{\infty}\frac{kq^2}{4x^2}\,dx=\frac{kq^2}{4d}\ \ \text{(real image)}.
$$

#### Step 3: why exactly half, always.

The energy of a system of charges is stored in its field. The fake system "$q$ + image" has a field that is perfectly mirror-symmetric: one half in front of the plate, an identical half behind it. The real system has only the front half; behind the plane, inside the metal, its field is zero. So the real energy is exactly half the energy of the fake pair: 
$$
U_{\rm real}=\frac12\,U_{q+\rm image}=\frac12\left(-\frac{kq^2}{2d}\right)=-\frac{kq^2}{4d}.
$$
 Same as Step 1, and it explains why the half is exact for *any* arrangement of images.

#### Step 4: the potential shortcut.

Potential is work already integrated: bringing $q$ to a point where *fixed* charges make potential $\varphi$ costs $q\varphi$. Images are not fixed, so (Step 3) we take half: 
$$
\boxed{\,A_{\rm you}=\frac12\,q\,\varphi_{\rm images}\quad(\varphi_{\rm images}\text{ at the charge's final position})\,}
$$
 Check with one plate: $\varphi_{\rm im}=-\dfrac{kq}{2d}$, so $A=\tfrac12\,q\left(-\dfrac{kq}{2d}\right)=-\dfrac{kq^2}{4d}$, as in Step 1. With several images, forces become a vector nightmare while potentials stay a sum of numbers. That is the reason to use the shortcut.

> [!example] Worked problem 5.1: two plates at a right angle (Uzbek regional 2026, problem 1)
>
> *Two large grounded metal plates meet at $90^\circ$. A charge $q$ is brought slowly from infinity to a point at distance $d$ from both plates. Find the work of the external forces.*
>
> **Picture.** The corner figure above: the real charge at $(d,d)$; images $-q$ at $(-d,d)$, $-q$ at $(d,-d)$ and $+q$ at $(-d,-d)$.
>
> **Why three images.** Mirroring in the vertical plate gives $-q$ on the left; mirroring in the horizontal plate gives $-q$ below. Each of those breaks the other plate's zero potential, so their mirror images, $+q$ at the far corner, fix it. With all four charges both plates are at zero potential.
>
> **Method A, potential.** Distances from the real charge: $2d$, $2d$ and $2\sqrt2\,d$. Potentials add as numbers: 
> $$
> \varphi_{\rm im}=-\frac{kq}{2d}-\frac{kq}{2d}+\frac{kq}{2\sqrt2\,d}=-\frac{kq}{d}\left(1-\frac{1}{2\sqrt2}\right),
> $$
>
> $$
> A=\frac12\,q\,\varphi_{\rm im}=-\frac{kq^2}{d}\left(\frac12-\frac{1}{4\sqrt2}\right)=\boxed{-\frac{(2\sqrt 2-1)\,q^2}{16\sqrt 2\,\pi\varepsilon_0d}\approx-0.32\,\frac{kq^2}{d}}.
> $$
>
>
> **Method B, force (to prove it).** Bring the charge in along the diagonal; at the point $(s,s)$ the images are at $2s$, $2s$ and $2\sqrt2\,s$.
>
> -   The two $-q$ images pull with $\dfrac{kq^2}{4s^2}$ each, one along $-x$ and one along $-y$; together $\sqrt2\,\dfrac{kq^2}{4s^2}$ toward the corner.
>
> -   The $+q$ image pushes away along the diagonal with $\dfrac{kq^2}{8s^2}$.
>
> -   Net pull toward the corner: $F=\dfrac{kq^2}{s^2}\left(\dfrac{\sqrt2}{4}-\dfrac18\right)$. The path length along the diagonal is $\sqrt2\,ds$:
>
>
> $$
> A_{\rm field}=\int_d^{\infty}\frac{kq^2}{s^2}\left(\frac{\sqrt2}{4}-\frac18\right)\sqrt2\,ds=\frac{kq^2}{d}\left(\frac12-\frac{\sqrt2}{8}\right)\approx0.32\,\frac{kq^2}{d}.
> $$
>  Same number, with the opposite sign because this is the field's work. Method B needed components, a path and an integral; Method A needed three fractions.
>
> **Check.** The work is negative (the corner attracts the charge) and bigger in size than for one plate, $0.25\,kq^2/d$, because two plates pull. Sensible.
>

> [!example] Worked problem 5.2: an electron near a metal surface
>
> *An electron is $1\,\mathrm{nm}$ from a flat metal surface. Find the attractive force and the energy needed to pull it far away.* 
> $$
> F=\frac{ke^2}{4d^2}=\frac{9\cdot10^9\cdot(1.6\cdot10^{-19})^2}{4\cdot10^{-18}}=\boxed{5.8\cdot 10^{-11}\,\mathrm{N}},\qquad \frac{ke^2}{4d}=5.8\cdot10^{-20}\,\mathrm{J}=\boxed{0.36\,\mathrm{eV}}.
> $$
>  **Meaning:** electrons leaving a metal must climb out of this "image potential". It is part of why a metal has a work function of a few electron-volts (the photoelectric effect).
>

> [!example] Worked problem 5.3: how much charge is induced, and where
>
> *A charge $q$ is at distance $d$ from a grounded plane. Find the induced surface charge density on the plane, and the total induced charge.*
>
> **Chain.** Just outside a conductor $E=\sigma/\varepsilon_0$ (Chapter 3), so $\sigma=-\varepsilon_0E$ where $E$ is the field pointing into the metal.
>
> **Solve.** At a point of the plane a distance $\rho$ from the foot of the perpendicular, the charge and its image are both $\sqrt{\rho^2+d^2}$ away. Their components along the plane cancel; the components into the plane add: 
> $$
> E=2\cdot\frac{kq}{\rho^2+d^2}\cdot\frac{d}{\sqrt{\rho^2+d^2}}\quad\Rightarrow\quad \sigma=-\frac{q\,d}{2\pi(\rho^2+d^2)^{3/2}}.
> $$
>  Total: integrate over rings of area $2\pi\rho\,d\rho$: 
> $$
> Q_{\rm ind}=\int_0^{\infty}\sigma\,2\pi\rho\,d\rho=-qd\int_0^{\infty}\frac{\rho\,d\rho}{(\rho^2+d^2)^{3/2}}=-qd\left[-\frac{1}{\sqrt{\rho^2+d^2}}\right]_0^{\infty}=-qd\cdot\frac1d=\boxed{-q}.
> $$
>
>
> **Meaning.** Every field line leaving $q$ ends on the plate, so exactly $-q$ is induced, concentrated under the charge (density falls as $1/\rho^3$ far away).
>

## A charged capacitor is a different situation

Two plates carrying $+Q$ and $-Q$: outside an ideal parallel-plate capacitor the two plates' fields cancel, so bringing an electron from infinity up to the *outside* of the plates costs no work. Only between the plates does it feel $F=eE=e\sigma/\varepsilon_0$, and crossing from one plate to the other the field does work $eU$. Neutral metal attracts through induced charge (images); a charged capacitor pushes only on charges between its plates.

## For the final round: a grounded sphere

A charge $q$ at distance $a$ from the centre of a grounded metal sphere of radius $R$ has an image $q'=-qR/a$ at distance $R^2/a$ from the centre. The attraction is $F=\dfrac{kq^2Ra}{(a^2-R^2)^2}$. Check: far from a huge sphere ($R\to\infty$, $a=R+d$) the image becomes $-q$ at distance $2d$, and $F\to kq^2/(4d^2)$, the plane result.

> [!warning] Traps
>
> -   The image is not a real charge: never put the image's own energy into your answer, and never use the fake field behind the plate.
>
> -   Work and energy with conductors: $\tfrac12\,q\,\varphi_{\rm images}$, not $q\,\varphi_{\rm images}$. The force, on the other hand, is the full force from the images.
>
> -   The sign: the external force does negative work bringing a charge toward metal (the metal pulls).
>

> [!question] Practice (solutions at the end)
>
> 1.  In worked problem 5.1, find the size and direction of the force on the charge at $(d,d)$.
>
> 2.  A charge $q$ sits at distance $d$ from a grounded plane. How much work must you do to move it slowly to distance $2d$?
>


---
[[04 Potential and energy|← 04 Potential and energy]]  ·  [[Electrodynamics from Zero|Course index]]  ·  [[06 Capacitors|06 Capacitors →]]
