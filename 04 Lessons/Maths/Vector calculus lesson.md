---
tags: [lesson, electrodynamics, mechanics]
---

Vector calculus is the maths of quantities that have a value at every point in space: potential, temperature, electric field, magnetic field, fluid velocity. It has four operations, all built from the single symbol $\nabla$ ("del"): **gradient**, **divergence**, **curl** and **Laplacian**. They turn the big integral laws you already use, Gauss's law ([[03 Gauss's law]]) and Ampère's law ([[08 Magnetic field of currents]]), into laws at a single point, which is how [[11 Maxwell's equations]] are written. They also give you the wave equation for light ([[12 Electromagnetic waves]]). Everything below is derived from things you know: ordinary derivatives, the dot and cross product, flux, and line integrals.

> [!info] The whole topic in one sentence
> $\nabla=\left(\frac{\partial}{\partial x},\frac{\partial}{\partial y},\frac{\partial}{\partial z}\right)$ behaves like a vector. Put it next to a scalar and you get the **gradient** (which way is uphill). Dot it with a vector field and you get the **divergence** (how much the field spreads out of a point). Cross it with a vector field and you get the **curl** (how much the field swirls around a point). The divergence of the gradient is the **Laplacian**, which compares a value with the average of its neighbours.

## 1. Partial derivatives and the total differential

### Partial derivative
Let $f(x,y,z)$ depend on three variables. The **partial derivative** $\dfrac{\partial f}{\partial x}$ is the ordinary derivative with respect to $x$ while $y$ and $z$ are held constant. The curly $\partial$ is a warning that other variables exist and are frozen.

For $f=x^2y+\sin y$:
$$
\frac{\partial f}{\partial x}=2xy,\qquad \frac{\partial f}{\partial y}=x^2+\cos y
$$
When we differentiate in $x$, the term $\sin y$ is a constant, so it gives $0$.

For any smooth function the order of mixed derivatives does not matter:
$$
\frac{\partial^2 f}{\partial y\,\partial x}=\frac{\partial^2 f}{\partial x\,\partial y}
$$
Check: $\partial_y(2xy)=2x$ and $\partial_x(x^2+\cos y)=2x$. This fact proves both identities in Section 7.

### Total differential
Now let every variable change a little: $x\to x+dx$, $y\to y+dy$. The rectangle area $A=xy$ shows how the change works out.

Start with $x=3$ and $y=2$, so $A=6$. Stretch the rectangle by $dx=0.1$ and $dy=0.05$. The new area is the old one plus three pieces:
- a strip on the right, $y\,dx=0.20$;
- a strip on top, $x\,dy=0.15$;
- a corner, $dx\,dy=0.005$.

The corner is a small number times a small number, so it is negligible. Shrink both changes by a factor of 10 and the corner shrinks by a factor of 100. So:
$$
dA=\frac{\partial A}{\partial x}dx+\frac{\partial A}{\partial y}dy=y\,dx+x\,dy
$$
In general, the total change is the sum, over the variables, of (rate for that variable) × (how much that variable moved):
$$
\boxed{df=\frac{\partial f}{\partial x}dx+\frac{\partial f}{\partial y}dy+\frac{\partial f}{\partial z}dz}
$$

## 2. Scalar fields and vector fields

A **scalar field** gives one number at every point. Examples are potential $V(x,y,z)$, potential energy $U$ and temperature $T$.

A **vector field** gives a vector at every point. Each of its three components is a function of position:
$$
\vec F(x,y,z)=\big(F_x(x,y,z),\,F_y(x,y,z),\,F_z(x,y,z)\big)
$$
Examples are the electric field $\vec E$, the magnetic field $\vec B$ and the velocity $\vec v$ of water in a river. A single vector is one arrow. A vector field is a rule: you give it a point, and it gives back an arrow.

To draw a vector field, pick a grid of points, compute $\vec F$ at each one, and draw that arrow starting at its point.

![[vector-calculus-fig1.png]]

> [!tip] What to draw
> On the left, $\vec F=(x,y)$: at $(1,0)$ the arrow is $(1,0)$, at $(2,2)$ it is $(2,2)$. Every arrow points away from the origin and grows with distance. On the right, $\vec F=(-y,x)$: at $(1,0)$ it is $(0,1)$ (up), at $(0,1)$ it is $(-1,0)$ (left). The arrows go round the origin counter-clockwise.

## 3. Gradient (scalar → vector)

### 3.1 Definition
Write the step in space as $d\vec r=(dx,dy,dz)$. The total differential from Section 1 is then exactly a dot product:
$$
df=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y},\frac{\partial f}{\partial z}\right)\cdot(dx,dy,dz)
$$
The first vector is the **gradient** of $f$:
$$
\boxed{\nabla f=\left(\frac{\partial f}{\partial x},\,\frac{\partial f}{\partial y},\,\frac{\partial f}{\partial z}\right),\qquad df=\nabla f\cdot d\vec r}
$$
Only a scalar has a gradient. The result is a vector at every point, so the gradient of a scalar field is a vector field.

### 3.2 What the gradient tells you
Take a short step of length $ds$ in the direction of a unit vector $\hat u$, so that $d\vec r=\hat u\,ds$. Then:
$$
\frac{df}{ds}=\nabla f\cdot\hat u=\lvert\nabla f\rvert\cos\theta
$$
Here $\theta$ is the angle between $\nabla f$ and $\hat u$. This quantity is the **directional derivative**. Reading off the cosine gives three facts:
- $\theta=0$ gives the largest rate. So $\nabla f$ points in the direction in which $f$ increases fastest, and $\lvert\nabla f\rvert$ is that fastest rate.
- $\theta=\pi$ gives the fastest decrease.
- $\theta=\pi/2$ gives $df=0$: you are moving along a curve (or surface) of constant $f$. So **$\nabla f$ is perpendicular to the level curves of $f$**.

![[vector-calculus-fig2.png]]

> [!tip] What to draw
> Draw the ellipses $U=k(x^2+4y^2)=\mathrm{const}$ and pick one point on one of them. $\nabla U$ points outward, perpendicular to the ellipse through that point (uphill). The force $\vec F=-\nabla U$ points the opposite way, inward (downhill).

### 3.3 Force from a potential
In 1D you know $F=-\dfrac{dU}{dx}$ (see [[04 Potential and energy]]). The 3D version follows from $dU=\nabla U\cdot d\vec r$ together with the work–energy relation $dU=-\vec F\cdot d\vec r$, which must hold for every step $d\vec r$:
$$
\boxed{\vec F=-\nabla U},\qquad \boxed{\vec E=-\nabla V}
$$
The minus sign means that forces push towards lower potential energy.

**Gradient of a function of the distance $r$ only.** Let $r=\sqrt{x^2+y^2+z^2}$. By the chain rule:
$$
\frac{\partial r}{\partial x}=\frac{2x}{2\sqrt{x^2+y^2+z^2}}=\frac{x}{r}
$$
The same holds for $y$ and $z$, so $\nabla r=\dfrac{(x,y,z)}{r}=\hat r$, the outward unit vector. The chain rule again gives, for any $g(r)$:
$$
\boxed{\nabla g(r)=g'(r)\,\hat r}
$$

> [!example] Worked problem 1: field of a point charge from its potential
> A charge $q=2.0\,\mathrm{nC}$ sits at the origin. Find $\vec E$ at $P=(3,4,0)\,\mathrm{cm}$ by taking the gradient of $V=\dfrac{kq}{r}$, with $k=8.99\times10^{9}\,\mathrm{N\,m^2/C^2}$.
>
> **Chain.** $V=kq/r$ → $\vec E=-\nabla V$ → $\nabla(1/r)$ by the chain rule → put in the numbers at $P$.
>
> **Solve.**
> $$
> \frac{\partial}{\partial x}\left(\frac1r\right)=-\frac{1}{r^2}\frac{\partial r}{\partial x}=-\frac{x}{r^3}
> \quad\Rightarrow\quad
> \vec E=-\nabla V=\frac{kq}{r^3}\,(x,\,y,\,z)
> $$
> At $P$: $r=\sqrt{0.03^2+0.04^2}=0.050\,\mathrm{m}$, and $kq/r^3=(8.99\times10^{9})(2.0\times10^{-9})/(0.050)^3=1.44\times10^{5}\,\mathrm{V/m^2}$.
> $$
> \begin{aligned}
> E_x&=1.44\times10^{5}\times0.03=4.31\times10^{3}\,\mathrm{V/m}\\
> E_y&=1.44\times10^{5}\times0.04=5.75\times10^{3}\,\mathrm{V/m}
> \end{aligned}
> $$
> $$
> \boxed{\vec E=(4.31,\;5.75,\;0)\times10^{3}\,\mathrm{V/m},\quad \lvert\vec E\rvert=7.19\times10^{3}\,\mathrm{V/m}}
> $$
>
> **Check.** Coulomb's law gives $kq/r^2=(8.99\times10^{9})(2.0\times10^{-9})/0.0025=7.19\times10^{3}\,\mathrm{V/m}$ ✓. The direction is $(0.6,0.8)=\hat r$, away from a positive charge ✓. Units: $\mathrm{V/m^2}\times\mathrm{m}=\mathrm{V/m}$ ✓.

## 4. Divergence (vector → scalar)

### 4.1 Derivation: flux out of a tiny box
Take a tiny box with sides $dx$, $dy$, $dz$ and a vector field $\vec F$. **Flux** means (field component normal to a face) × (area of the face).

![[vector-calculus-fig3.png]]

> [!tip] What to draw
> A small box. On the left face, at $x$, the field component $F_x(x)$ enters. On the right face, at $x+dx$, the component $F_x(x+dx)$ leaves. Each of these faces has area $dy\,dz$.

The net flux out through the two $x$-faces is:
$$
\big[F_x(x+dx)-F_x(x)\big]\,dy\,dz=\frac{\partial F_x}{\partial x}\,dx\,dy\,dz
$$
Do the same for the $y$-faces and the $z$-faces, and add the three pairs:
$$
\text{net flux out}=\left(\frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z}\right)dV
$$
The bracket is the **divergence**. It is the dot product of $\nabla$ with $\vec F$:
$$
\boxed{\nabla\cdot\vec F=\frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z}=\frac{\text{flux out of a tiny volume}}{\text{volume}}}
$$
A positive value is a source (more flows out than in). A negative value is a sink. Zero means everything that flows in also flows out.

Examples: $\vec F=(x,y,z)$ gives $1+1+1=3$, so it spreads out everywhere. $\vec F=(-y,x,0)$ gives $0+0+0=0$, so it does not spread at all.

### 4.2 Divergence theorem and Gauss's law at a point
Fill any volume with tiny boxes. On a wall shared by two neighbouring boxes, the flux out of one is the flux into the other, so these cancel. Only the outer surface is left:
$$
\boxed{\oint_S\vec F\cdot d\vec A=\int_V\nabla\cdot\vec F\,dV}
$$
Apply this to Gauss's law, $\oint\vec E\cdot d\vec A=Q_{\text{enc}}/\varepsilon_0=\frac{1}{\varepsilon_0}\int\rho\,dV$. It must hold for every volume, however small, so the integrands must be equal:
$$
\boxed{\nabla\cdot\vec E=\frac{\rho}{\varepsilon_0}}
$$
This is Gauss's law at a single point. Charges are the sources of $\vec E$.

### 4.3 Radial fields: a thin shell instead of a box
Let $\vec F=F(r)\,\hat r$. Use a thin spherical shell between $r$ and $r+dr$ instead of a box. The flux out is $4\pi r^2F$ evaluated at $r+dr$, minus the same at $r$, which is $\frac{d}{dr}(4\pi r^2F)\,dr$. The volume of the shell is $4\pi r^2\,dr$. Dividing:
$$
\boxed{\nabla\cdot\big(F(r)\,\hat r\big)=\frac{1}{r^2}\frac{d}{dr}\big(r^2F\big)}
$$

> [!example] Worked problem 2: inside and outside a charged ball
> A ball of radius $R$ has uniform charge density $\rho=1.0\,\mu\mathrm{C/m^3}$. Find $\nabla\cdot\vec E$ inside and outside, and check the result against Gauss's law.
>
> **Chain.** Gauss's law on a sphere → $E(r)$ → divergence in Cartesian coordinates (inside) and with the shell formula (outside).
>
> **Solve.** Inside ($r<R$): $E\cdot4\pi r^2=\rho\cdot\tfrac43\pi r^3/\varepsilon_0$, so $E=\dfrac{\rho r}{3\varepsilon_0}$. In components:
> $$
> \vec E=\frac{\rho}{3\varepsilon_0}(x,\,y,\,z)\quad\Rightarrow\quad\nabla\cdot\vec E=\frac{\rho}{3\varepsilon_0}(1+1+1)=\frac{\rho}{\varepsilon_0}
> $$
> $$
> \boxed{\nabla\cdot\vec E=\frac{1.0\times10^{-6}}{8.85\times10^{-12}}=1.13\times10^{5}\,\mathrm{V/m^2}}
> $$
> Outside ($r>R$): $E=\dfrac{kQ}{r^2}$, so $r^2E=kQ$ is a constant:
> $$
> \nabla\cdot\vec E=\frac{1}{r^2}\frac{d}{dr}(kQ)=\boxed{0}
> $$
>
> **Check.** Gauss's law at a point says $\nabla\cdot\vec E=\rho/\varepsilon_0$: inside, $\rho$ is not zero ✓; outside, $\rho=0$ ✓. Units: $\mathrm{(C/m^3)/(C^2/(N\,m^2))}=\mathrm{N/(C\,m)}=\mathrm{V/m^2}$ ✓.

## 5. Curl (vector → vector)

### 5.1 Derivation: circulation round a tiny square
**Circulation** means the line integral $\oint\vec F\cdot d\vec l$ once round a closed loop. Take a tiny square in the $xy$-plane with sides $dx$ and $dy$, and go round it counter-clockwise.

![[vector-calculus-fig4.png]]

> [!tip] What to draw
> A small square with its lower-left corner at $(x,y)$ and the path running counter-clockwise. Bottom edge: $+F_x(y)\,dx$. Right edge: $+F_y(x+dx)\,dy$. Top edge, travelled backwards: $-F_x(y+dy)\,dx$. Left edge, travelled downwards: $-F_y(x)\,dy$.

Add the four edges, pairing opposite sides:
$$
\begin{aligned}
\oint\vec F\cdot d\vec l&=\big[F_y(x+dx)-F_y(x)\big]dy-\big[F_x(y+dy)-F_x(y)\big]dx\\
&=\left(\frac{\partial F_y}{\partial x}-\frac{\partial F_x}{\partial y}\right)dx\,dy
\end{aligned}
$$
The bracket is circulation per unit area in the $xy$-plane. This is the $z$-component of the **curl**. The other two components follow by cycling $x\to y\to z\to x$:
$$
\boxed{\nabla\times\vec F=\left(\frac{\partial F_z}{\partial y}-\frac{\partial F_y}{\partial z},\;\frac{\partial F_x}{\partial z}-\frac{\partial F_z}{\partial x},\;\frac{\partial F_y}{\partial x}-\frac{\partial F_x}{\partial y}\right)}
$$
An easy way to remember it is the cross-product determinant, with "multiply" read as "differentiate the component below":
$$
\nabla\times\vec F=\begin{vmatrix}\hat x&\hat y&\hat z\\ \partial_x&\partial_y&\partial_z\\ F_x&F_y&F_z\end{vmatrix}
$$
Examples: $\vec F=(-y,x,0)$ gives $\big(0,\,0,\,1-(-1)\big)=(0,0,2)$, a swirl about the $z$-axis. A rigidly rotating body has $\vec v=\vec\omega\times\vec r$, and $\nabla\times\vec v=2\vec\omega$.

### 5.2 Stokes' theorem and Ampère's law at a point
Tile any surface with tiny squares. On an inside edge, two neighbouring squares travel in opposite directions, so those contributions cancel. Only the boundary is left:
$$
\boxed{\oint_C\vec F\cdot d\vec l=\int_S(\nabla\times\vec F)\cdot d\vec A}
$$
Apply this to Ampère's law, $\oint\vec B\cdot d\vec l=\mu_0I_{\text{enc}}=\mu_0\int\vec J\cdot d\vec A$, where $\vec J$ is the current density. It must hold for every surface, so:
$$
\boxed{\nabla\times\vec B=\mu_0\vec J}\quad\text{(steady currents)}
$$
In the same way, Faraday's law ([[10 Induction]]) becomes $\nabla\times\vec E=-\dfrac{\partial\vec B}{\partial t}$.

> [!example] Worked problem 3: curl of $\vec B$ inside and outside a wire
> A long straight wire of radius $R=1.0\,\mathrm{mm}$ carries $I=10\,\mathrm{A}$, spread uniformly over its cross-section. Find $\nabla\times\vec B$ inside and outside, and the circulation round a circle of radius $s=2.0\,\mathrm{mm}$.
>
> **Chain.** Ampère's law on a circle → $B(s)$ → write $\vec B$ in Cartesian coordinates → curl.
>
> **Solve.** Inside, the circle encloses the current $I s^2/R^2$, so $B\cdot2\pi s=\mu_0Is^2/R^2$. The unit vector going round the wire is $\hat\varphi=(-y,x,0)/s$, so:
> $$
> \vec B=\frac{\mu_0I}{2\pi R^2}(-y,\,x,\,0)\quad\Rightarrow\quad\nabla\times\vec B=\frac{\mu_0I}{2\pi R^2}\,(0,0,2)=\frac{\mu_0I}{\pi R^2}\,\hat z=\mu_0\vec J
> $$
> $$
> J=\frac{I}{\pi R^2}=3.18\times10^{6}\,\mathrm{A/m^2},\qquad\boxed{\lvert\nabla\times\vec B\rvert=\mu_0J=4.00\,\mathrm{T/m}}
> $$
> Outside, $\vec B=\dfrac{\mu_0I}{2\pi}\dfrac{(-y,\,x,\,0)}{x^2+y^2}$. Computing the $z$-component term by term gives $\boxed{\nabla\times\vec B=0}$.
>
> Circulation at $s=2.0\,\mathrm{mm}$:
> $$
> B=\frac{\mu_0I}{2\pi s}=1.00\,\mathrm{mT},\qquad\oint\vec B\cdot d\vec l=B\cdot2\pi s=\boxed{1.26\times10^{-5}\,\mathrm{T\,m}}=\mu_0I
> $$
>
> **Check.** The curl outside is zero, yet the circulation is not. This is no contradiction: by Stokes' theorem the circulation comes from the curl inside the loop, and the loop encloses the wire, where the curl is $\mu_0J$. Indeed $\mu_0J\cdot\pi R^2=\mu_0I$ ✓. At $s=R$, the inside and outside formulas both give $2.00\,\mathrm{mT}$ ✓.

## 6. Laplacian (scalar → scalar)

### 6.1 Definition and meaning
The **Laplacian** is the divergence of the gradient:
$$
\boxed{\nabla^2f=\nabla\cdot(\nabla f)=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}}
$$
To see what it means, start in 1D with a Taylor expansion and a small step $h$:
$$
f(x\pm h)\approx f(x)\pm f'(x)h+\tfrac12f''(x)h^2
$$
Add the two:
$$
f''(x)\approx\frac{2}{h^2}\left[\frac{f(x+h)+f(x-h)}{2}-f(x)\right]
$$
In 2D, with the four neighbours left, right, up and down, the factor becomes $4/h^2$. In 3D, with six neighbours, it becomes $6/h^2$. So:
- $\nabla^2f>0$: $f$ here is **lower** than the average around it (the bottom of a bowl);
- $\nabla^2f<0$: it is **higher** than the average (the top of a hill);
- $\nabla^2f=0$: it is **equal** to the average.

### 6.2 Poisson and Laplace equations
Put $\vec E=-\nabla V$ into $\nabla\cdot\vec E=\rho/\varepsilon_0$:
$$
\boxed{\nabla^2V=-\frac{\rho}{\varepsilon_0}}\ \text{(Poisson)},\qquad\boxed{\nabla^2V=0}\ \text{in empty space (Laplace)}
$$
In empty space, then, $V$ at each point equals the average of $V$ around it. It cannot have a local minimum or maximum there. This is the idea behind **Earnshaw's theorem**: no arrangement of static charges can hold another charge in stable equilibrium. (This is a sketch of the argument, not a full proof.)

For a radial function, combine $\nabla f=f'(r)\hat r$ with the shell formula:
$$
\boxed{\nabla^2f(r)=\frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{df}{dr}\right)}
$$
For $f=1/r$: $r^2f'=-1$, a constant, so $\nabla^2(1/r)=0$ for $r\neq0$. The Coulomb potential obeys Laplace's equation everywhere except at the charge itself.

> [!example] Worked problem 4: is $V=a(x^2-y^2)$ a possible potential in empty space?
> Take $a=1\,\mathrm{V/m^2}$. Decide whether this $V$ can exist in a region with no charge, and test the "average of neighbours" meaning with numbers at $(1,1)\,\mathrm{m}$, using $h=0.1\,\mathrm{m}$.
>
> **Chain.** Laplacian → compare with Laplace's equation → numerical check with the four neighbours.
>
> **Solve.**
> $$
> \nabla^2V=a(2-2+0)=\boxed{0}
> $$
> So it obeys Laplace's equation and is allowed in empty space. This is the potential near the centre of four charged rods, as in a quadrupole ion trap.
>
> Neighbour values: $V(1.1,1)=0.21$, $V(0.9,1)=-0.19$, $V(1,1.1)=-0.21$, $V(1,0.9)=0.19$ (in volts). Their average is $0$, which equals $V(1,1)=0$ ✓.
>
> **Check.** Compare $f=x^2+y^2$, which has $\nabla^2f=4$. Its neighbours average $2.01$, against $f(1,1)=2$, and $\frac{4}{h^2}(2.01-2)=4.0$ ✓. The point $(0,0)$ of $V=a(x^2-y^2)$ is a saddle, uphill along $x$ and downhill along $y$, so there is no stable trapping point. Earnshaw's theorem again: real ion traps use oscillating voltages to get round it.

## 7. Identities and the wave equation

### 7.1 Two identities that are always zero
**The curl of a gradient is zero.** The $z$-component is:
$$
(\nabla\times\nabla f)_z=\frac{\partial}{\partial x}\frac{\partial f}{\partial y}-\frac{\partial}{\partial y}\frac{\partial f}{\partial x}=0
$$
This vanishes because mixed derivatives are equal (Section 1). The $x$- and $y$-components work the same way. Meaning: a force $\vec F=-\nabla U$ has no swirl, so it is conservative. In electrostatics, $\nabla\times\vec E=0$.

**The divergence of a curl is zero.**
$$
\partial_x(\partial_yF_z-\partial_zF_y)+\partial_y(\partial_zF_x-\partial_xF_z)+\partial_z(\partial_xF_y-\partial_yF_x)=0
$$
The terms cancel in pairs. Meaning: $\vec B=\nabla\times\vec A$ always has $\nabla\cdot\vec B=0$. There are no magnetic charges.

### 7.2 Curl of a curl
Let $\vec C=\nabla\times\vec F$. The $x$-component of its curl is:
$$
\begin{aligned}
(\nabla\times\vec C)_x&=\partial_y(\partial_xF_y-\partial_yF_x)-\partial_z(\partial_zF_x-\partial_xF_z)\\
&=\partial_x(\partial_xF_x+\partial_yF_y+\partial_zF_z)-(\partial_x^2+\partial_y^2+\partial_z^2)F_x
\end{aligned}
$$
In the second line we added and subtracted $\partial_x^2F_x$. The $y$- and $z$-components follow in the same way, so:
$$
\boxed{\nabla\times(\nabla\times\vec F)=\nabla(\nabla\cdot\vec F)-\nabla^2\vec F}
$$
Here $\nabla^2\vec F$ means the Laplacian of each component separately.

### 7.3 Payoff: light
In vacuum ($\rho=0$, $\vec J=0$), Maxwell's equations give $\nabla\cdot\vec E=0$, $\nabla\times\vec E=-\partial_t\vec B$ and $\nabla\times\vec B=\mu_0\varepsilon_0\,\partial_t\vec E$. Take the curl of Faraday's law:
$$
\nabla(\underbrace{\nabla\cdot\vec E}_{0})-\nabla^2\vec E=-\frac{\partial}{\partial t}(\nabla\times\vec B)=-\mu_0\varepsilon_0\frac{\partial^2\vec E}{\partial t^2}
$$
$$
\boxed{\nabla^2\vec E=\mu_0\varepsilon_0\frac{\partial^2\vec E}{\partial t^2}},\qquad c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}=\frac{1}{\sqrt{(1.257\times10^{-6})(8.854\times10^{-12})}}=2.998\times10^{8}\,\mathrm{m/s}
$$
This is a wave equation, and its speed is the speed of light. See [[12 Electromagnetic waves]].

## 8. Summary

| Operation | Acts on | Gives | Formula | Meaning |
|---|---|---|---|---|
| Gradient $\nabla f$ | scalar | vector | $(\partial_xf,\ \partial_yf,\ \partial_zf)$ | uphill direction; length = steepness |
| Divergence $\nabla\cdot\vec F$ | vector | scalar | $\partial_xF_x+\partial_yF_y+\partial_zF_z$ | flux out per volume |
| Curl $\nabla\times\vec F$ | vector | vector | determinant, Section 5 | circulation per area |
| Laplacian $\nabla^2f$ | scalar | scalar | $\partial_x^2f+\partial_y^2f+\partial_z^2f$ | (average of neighbours) − (value here) |

| Law | Integral form | At a point |
|---|---|---|
| Gauss | $\oint\vec E\cdot d\vec A=Q/\varepsilon_0$ | $\nabla\cdot\vec E=\rho/\varepsilon_0$ |
| No monopoles | $\oint\vec B\cdot d\vec A=0$ | $\nabla\cdot\vec B=0$ |
| Faraday | $\oint\vec E\cdot d\vec l=-\frac{d\Phi_B}{dt}$ | $\nabla\times\vec E=-\partial_t\vec B$ |
| Ampère (steady) | $\oint\vec B\cdot d\vec l=\mu_0I$ | $\nabla\times\vec B=\mu_0\vec J$ |

Radial shortcuts, for $f(r)$ and $F(r)\hat r$ only:
$$
\nabla f=f'(r)\,\hat r,\qquad\nabla\cdot(F\hat r)=\frac{1}{r^2}\frac{d}{dr}(r^2F),\qquad\nabla^2f=\frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{df}{dr}\right)
$$

> [!warning] Traps
> - The gradient acts only on a scalar. Divergence and curl act only on a vector. $\nabla\cdot f$ and $\nabla\times f$ for a scalar $f$ mean nothing.
> - $\vec F=-\nabla U$: students lose the minus sign, and then the force points uphill.
> - The middle component of the curl is $\partial_zF_x-\partial_xF_z$. Writing it the other way round is the most common sign error.
> - A partial derivative freezes the other variables: $\partial_x(x^2y)=2xy$, not $2xy+x^2$.
> - Zero curl outside a wire does **not** mean zero circulation round it. A loop that encloses the current picks up $\mu_0I$ (Worked problem 3).
> - $\nabla\cdot(\hat r/r^2)=0$ only for $r\neq0$. At the origin the point charge sits, and the "divergence" there is infinite. Its exact treatment (the delta function) is beyond this note.
> - The radial formulas work only when the field depends on $r$ alone and points along $\hat r$. They are **not** $\partial^2/\partial r^2$: $\nabla^2(1/r)=0$, but $\frac{d^2}{dr^2}(1/r)=2/r^3$.
> - $\nabla^2f$ (a second derivative) is not $(\nabla f)^2$ (the square of a first derivative).

> [!question] Practice
> 1. Find $\nabla f$ for $f=x^2yz^3$ at the point $(1,2,1)$.
> 2. For $\vec F=(yz,\,xz,\,xy)$, find $\nabla\cdot\vec F$ and $\nabla\times\vec F$. Then find a potential $U$ with $\vec F=\nabla U$.
> 3. Can $\vec E=c\,(-y,\,x,\,0)$ with $c\neq0$ be an electrostatic field? If not, what could produce it?
> 4. For $\vec F=\hat r/r^n$, which value of $n$ gives $\nabla\cdot\vec F=0$ everywhere away from the origin?
> 5. In some region $\vec E=a\,x^2\,\hat x$ with $a=100\,\mathrm{V/m^3}$. Find the charge density at $x=0.50\,\mathrm{m}$.
> 6. For $\vec F=(x^2y,\,yz,\,zx)$, compute $\nabla\times\vec F$, then check that its divergence is zero.

> [!success]- Solution 1
> $$
> \nabla f=(2xyz^3,\;x^2z^3,\;3x^2yz^2)\quad\Rightarrow\quad\boxed{\nabla f(1,2,1)=(4,\;1,\;6)}
> $$

> [!success]- Solution 2
> $$
> \nabla\cdot\vec F=\partial_x(yz)+\partial_y(xz)+\partial_z(xy)=\boxed{0}
> $$
> $$
> \nabla\times\vec F=(\partial_y(xy)-\partial_z(xz),\;\partial_z(yz)-\partial_x(xy),\;\partial_x(xz)-\partial_y(yz))=(x-x,\;y-y,\;z-z)=\boxed{\vec 0}
> $$
> The curl is zero, so a potential exists. Guess $U=xyz$: then $\nabla U=(yz,xz,xy)=\vec F$ ✓, so $\boxed{U=xyz}$.

> [!success]- Solution 3
> $\nabla\times\vec E=(0,\,0,\,c-(-c))=(0,0,2c)\neq\vec0$. An electrostatic field always has $\nabla\times\vec E=0$, because it is a gradient. So $\boxed{\text{no}}$. It could be an **induced** field: Faraday's law $\nabla\times\vec E=-\partial_t\vec B$ needs $\partial_tB_z=-2c$, a uniform magnetic field along $z$ that changes at a steady rate (see [[Induction lesson]]).

> [!success]- Solution 4
> $$
> \nabla\cdot\vec F=\frac{1}{r^2}\frac{d}{dr}\left(r^{2-n}\right)=\frac{2-n}{r^{n+1}}=0\quad\Rightarrow\quad\boxed{n=2}
> $$
> Only the inverse-square law has no sources in empty space. That is why Gauss's law works for Coulomb and Newtonian gravity.

> [!success]- Solution 5
> $$
> \rho=\varepsilon_0\nabla\cdot\vec E=\varepsilon_0\cdot2ax=(8.85\times10^{-12})(2)(100)(0.50)=\boxed{8.85\times10^{-10}\,\mathrm{C/m^3}}
> $$
> Units: $\mathrm{C^2/(N\,m^2)}\times\mathrm{V/m^2}=\mathrm{C/m^3}$ ✓.

> [!success]- Solution 6
> $$
> \nabla\times\vec F=\big(\partial_y(zx)-\partial_z(yz),\;\partial_z(x^2y)-\partial_x(zx),\;\partial_x(yz)-\partial_y(x^2y)\big)=\boxed{(-y,\;-z,\;-x^2)}
> $$
> $$
> \nabla\cdot(-y,\,-z,\,-x^2)=\partial_x(-y)+\partial_y(-z)+\partial_z(-x^2)=0+0+0=0
> $$

Practice: [[14 Practice solutions]]. Formulas: [[Maths cheat sheet]], [[Electricity cheat sheet]]. Course: [[Electrodynamics from Zero]] → [[11 Maxwell's equations]].
