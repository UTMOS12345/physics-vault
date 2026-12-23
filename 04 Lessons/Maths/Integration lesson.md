---
tags: [lesson, math, mechanics]
---

Integration is adding up a huge number of tiny pieces: distance from velocity, charge from charge density, mass and moment of inertia of a body, work from a varying force, the field of a charged disk. It is also the reverse of differentiation ([[Differentiation lesson]]), and that connection turns infinite sums into simple subtraction. This note derives the fundamental theorem, then every technique you need for olympiad problems — symmetry, substitution, integration by parts, partial fractions — each with a physics problem, and ends with the "slice it, write the piece, add up" method used everywhere in [[Mechanics cheat sheet|mechanics]] and [[Electrodynamics from Zero|electrodynamics]].

> [!info] The whole topic in one sentence
> $\int_a^bf(x)\,dx$ is the sum of thin slices $f(x)\,dx$ from $a$ to $b$ (the signed area under the graph), and because adding one slice changes the running total by exactly $f(x)\,dx$, it equals $F(b)-F(a)$ for any $F$ with $F'=f$.

## 1. The integral as a sum of slices

### 1.1 Definition
A car's speed changes with time. Cut the time interval $[a,b]$ into $N$ short pieces of width $\Delta t$. In each piece the speed is almost constant, so the distance is almost $v\,\Delta t$. Add the pieces:
$$
\text{distance}\approx\sum_{i}v(t_i)\,\Delta t
$$
On a graph each term is a thin rectangle; the sum is the area under the curve. Make the pieces thinner ($N\to\infty$) and the approximation becomes exact. That limit is the **definite integral**:
$$
\boxed{\int_a^bf(x)\,dx=\lim_{N\to\infty}\sum_{i=1}^{N}f(x_i)\,\Delta x}
$$
The $\int$ is a stretched "S" for "sum"; $dx$ is the width of one slice. Area below the axis counts negative.

![[integration-fig1.png]]

> [!tip] What to draw
> The curve $v=3t^2$ from $t=0$ to $t=2\,\mathrm{s}$ with four rectangles of width $\Delta t=0.5\,\mathrm{s}$ under it. Each rectangle is one term $v\,\Delta t$; their total area approximates the distance.

### 1.2 The fundamental theorem
Let $A(x)=\int_a^xf\,dt$ be the area from $a$ up to a moving end $x$. Move the end by $dx$: the area gains one thin slice of height $f(x)$ and width $dx$:
$$
A(x+dx)-A(x)=f(x)\,dx\quad\Rightarrow\quad A'(x)=f(x)
$$
So the area function is an **antiderivative** of $f$. Any two antiderivatives differ by a constant, which cancels in a difference:
$$
\boxed{\int_a^bf(x)\,dx=F(b)-F(a)\equiv\Big[F(x)\Big]_a^b,\qquad F'=f}
$$
An infinite sum is replaced by a subtraction.

> [!example] Worked problem 1: distance from a velocity graph
> $v(t)=3t^2$ (in $\mathrm{m/s}$, $t$ in $\mathrm{s}$). How far does the car go from $t=0$ to $t=2.0\,\mathrm{s}$?
>
> **Chain.** distance $=\int v\,dt$ → antiderivative $t^3$ → subtract.
>
> **Solve.**
> $$
> x=\int_0^{2}3t^2\,dt=\Big[t^3\Big]_0^{2}=\boxed{8.0\,\mathrm{m}}
> $$
>
> **Check.** Sum of slices: four rectangles using the left edge give $5.25\,\mathrm{m}$ (too low, $v$ is rising); using the midpoint, $7.875\,\mathrm{m}$; with $100$ midpoint slices, $7.9998\,\mathrm{m}$ → $8$ ✓. Differentiate back: $\frac{d}{dt}t^3=3t^2$ ✓.

## 2. Antiderivatives and the constant of integration

### 2.1 Standard integrals
Every row is a row of the derivative table read backwards (check any one by differentiating the answer). Add $+C$ to each.

| $f(x)$ | $\int f\,dx$ | $f(x)$ | $\int f\,dx$ |
|---|---|---|---|
| $x^n$ ($n\neq-1$) | $\dfrac{x^{n+1}}{n+1}$ | $\sinh x$ | $\cosh x$ |
| $\dfrac1x$ | $\ln\lvert x\rvert$ | $\cosh x$ | $\sinh x$ |
| $e^{ax}$ | $\dfrac1ae^{ax}$ | $\dfrac{1}{1+x^2}$ | $\arctan x$ |
| $\sin ax$ | $-\dfrac1a\cos ax$ | $\dfrac{1}{\sqrt{1-x^2}}$ | $\arcsin x$ |
| $\cos ax$ | $\dfrac1a\sin ax$ | $\dfrac{1}{\sqrt{x^2+1}}$ | $\operatorname{arsinh}x$ |
| $\dfrac{1}{\cos^2x}$ | $\tan x$ | $\dfrac{1}{1-x^2}$ | $\operatorname{artanh}x$ ($\lvert x\rvert<1$) |

Rules: $\int(af+bg)=a\int f+b\int g$; $\int_a^b=-\int_b^a$; $\int_a^b=\int_a^c+\int_c^b$.

### 2.2 Finding the constant
An **indefinite** integral $\int f\,dx=F(x)+C$ has an unknown constant $C$. A known value (an initial condition) fixes it.

> [!example] Worked problem 2: from acceleration to position
> $a(t)=6t\,\mathrm{m/s^3}$, with $v(0)=2.0\,\mathrm{m/s}$ and $x(0)=0$. Find $v$ and $x$ at $t=1.0\,\mathrm{s}$.
>
> **Chain.** integrate $a$ → fix $C$ with $v(0)$ → integrate $v$ → fix with $x(0)$.
>
> **Solve.**
> $$
> \begin{aligned}
> v&=\int6t\,dt=3t^2+C_1,\quad v(0)=2\Rightarrow C_1=2\\
> x&=\int(3t^2+2)\,dt=t^3+2t+C_2,\quad x(0)=0\Rightarrow C_2=0
> \end{aligned}
> $$
> $$
> \boxed{v(1.0\,\mathrm{s})=5.0\,\mathrm{m/s},\qquad x(1.0\,\mathrm{s})=3.0\,\mathrm{m}}
> $$
>
> **Check.** Differentiate: $\dot x=3t^2+2=v$, $\dot v=6t=a$ ✓. At $t=0$ both conditions hold ✓.

## 3. Symmetry and identities

### 3.1 Odd and even functions
Split $\int_{-a}^{a}=\int_{-a}^{0}+\int_0^a$ and substitute $x\to-x$ in the first part:
| Function | Test | $\int_{-a}^{a}f\,dx$ |
|---|---|---|
| odd | $f(-x)=-f(x)$ | $0$ (the two halves cancel) |
| even | $f(-x)=f(x)$ | $2\int_0^af\,dx$ |

Odd × even = odd, so $\int_{-1}^{1}x^3\cos x\,dx=0$ with no calculation.

### 3.2 Squares of sine and cosine
From $\cos2x=1-2\sin^2x=2\cos^2x-1$:
$$
\boxed{\sin^2x=\frac{1-\cos2x}{2},\qquad\cos^2x=\frac{1+\cos2x}{2}}
$$
Over a whole number of periods the $\cos2x$ part averages to zero, so **the average of $\sin^2$ (or $\cos^2$) is $\tfrac12$**.

> [!example] Worked problem 3: average power in an AC circuit
> A current $I=I_0\sin\omega t$ with $I_0=2.0\,\mathrm{A}$ flows through $R=10\,\Omega$. Find the average power and the rms current.
>
> **Chain.** $P=I^2R$ → average over one period $T=2\pi/\omega$ → identity.
>
> **Solve.**
> $$
> \langle P\rangle=\frac1T\int_0^TI_0^2R\sin^2\omega t\,dt=\frac1T\int_0^TI_0^2R\,\frac{1-\cos2\omega t}{2}\,dt=\frac12I_0^2R=\boxed{20\,\mathrm{W}}
> $$
> The steady current with the same heating is $I_{\text{rms}}=I_0/\sqrt2=\boxed{1.41\,\mathrm{A}}$.
>
> **Check.** Half of the peak power $I_0^2R=40\,\mathrm{W}$, as expected since $\sin^2$ swings between $0$ and $1$ ✓. Units: $\mathrm{A^2\,\Omega}=\mathrm{W}$ ✓. See [[07 Current and circuits]].

## 4. Substitution

### 4.1 The rule
The chain rule says $\dfrac{d}{dx}F(g(x))=F'(g(x))\,g'(x)$. Read it backwards with $u=g(x)$, $du=g'(x)\,dx$:
$$
\boxed{\int f\big(g(x)\big)\,g'(x)\,dx=\int f(u)\,du}
$$
Steps: (1) choose $u$ = an inside function whose derivative also appears; (2) write $du=u'(x)\,dx$; (3) rewrite everything in $u$, **including the limits**; (4) integrate.

Example: $\int_0^1\dfrac{x}{1+x^2}dx$ with $u=1+x^2$, $du=2x\,dx$, limits $1\to2$: $\tfrac12\int_1^2\dfrac{du}u=\tfrac12\ln2$.

### 4.2 Trig substitution
When the integrand contains $\sqrt{a^2-x^2}$, put $x=a\sin\theta$: then $dx=a\cos\theta\,d\theta$ and $\sqrt{a^2-x^2}=a\cos\theta$. Quarter circle:
$$
\begin{aligned}
\int_0^a\sqrt{a^2-x^2}\,dx&=\int_0^{\pi/2}a\cos\theta\cdot a\cos\theta\,d\theta=a^2\int_0^{\pi/2}\frac{1+\cos2\theta}{2}\,d\theta\\
&=a^2\left[\frac\theta2+\frac{\sin2\theta}{4}\right]_0^{\pi/2}=\frac{\pi a^2}{4}
\end{aligned}
$$
| Integrand contains | Substitute | Because |
|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin\theta$ | $1-\sin^2=\cos^2$ |
| $a^2+x^2$ | $x=a\tan\theta$ | $1+\tan^2=1/\cos^2$ |
| $\sqrt{x^2-a^2}$ | $x=a\cosh t$ | $\cosh^2-1=\sinh^2$ |

![[integration-fig2.png]]

> [!tip] What to draw
> A disk of radius $R$ with uniform surface charge $\sigma$, seen at an angle. One thin ring of radius $r$ and width $dr$. A point $P$ on the axis at height $z$. The field from the ring at $P$ points along the axis (the sideways parts cancel by symmetry).

> [!example] Worked problem 4: field on the axis of a charged disk
> $\sigma=1.0\,\mu\mathrm{C/m^2}$, $R=10\,\mathrm{cm}$. Find $E$ on the axis at $z=5.0\,\mathrm{cm}$.
>
> **Chain.** slice into rings → field of one ring on its axis → add rings: $\int_0^R$ → substitution $u=z^2+r^2$.
>
> **Solve.** A ring has charge $dq=\sigma\,2\pi r\,dr$; every bit of it is at distance $\sqrt{z^2+r^2}$ and only the axial fraction $z/\sqrt{z^2+r^2}$ survives:
> $$
> dE=\frac{k\,dq}{z^2+r^2}\cdot\frac{z}{\sqrt{z^2+r^2}}=2\pi k\sigma z\,\frac{r\,dr}{(z^2+r^2)^{3/2}}
> $$
> With $u=z^2+r^2$, $du=2r\,dr$, limits $z^2\to z^2+R^2$:
> $$
> \int_0^R\frac{r\,dr}{(z^2+r^2)^{3/2}}=\frac12\int u^{-3/2}du=\Big[-u^{-1/2}\Big]=\frac1z-\frac{1}{\sqrt{z^2+R^2}}
> $$
> $$
> E=\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{z^2+R^2}}\right)=(5.65\times10^{4})(1-0.447)=\boxed{3.12\times10^{4}\,\mathrm{V/m}}
> $$
>
> **Check.** Limit $z\to0$: $E\to\sigma/(2\varepsilon_0)$, the infinite sheet of [[03 Gauss's law]] ✓. Limit $z\gg R$: $1-(1+R^2/z^2)^{-1/2}\approx R^2/(2z^2)$, so $E\approx\dfrac{\sigma\pi R^2}{4\pi\varepsilon_0z^2}=\dfrac{kQ}{z^2}$, a point charge ✓ (at $z=1\,\mathrm{m}$: $280.3$ vs $282.4\,\mathrm{V/m}$). The numerical sum of rings gives the same $3.12\times10^{4}\,\mathrm{V/m}$ ✓. See [[02 Electric field]].

## 5. Integration by parts

### 5.1 The rule
Integrate the product rule $(uv)'=u'v+uv'$ and rearrange:
$$
\boxed{\int u\,dv=uv-\int v\,du},\qquad\int_a^bu\,dv=\Big[uv\Big]_a^b-\int_a^bv\,du
$$
$u$ is the piece you **differentiate**, $dv$ the piece you **integrate**. Choose $u$ so that it gets simpler, by the order **LIATE**: Logarithm, Inverse trig, Algebraic ($x^n$), Trig, Exponential.

Example: $\int x\cos x\,dx$ with $u=x$, $dv=\cos x\,dx$, so $du=dx$, $v=\sin x$:
$$
\int x\cos x\,dx=x\sin x-\int\sin x\,dx=x\sin x+\cos x+C
$$

### 5.2 The D–I table (for repeated parts)
Column D: differentiate $u$ until it reaches $0$. Column I: integrate $dv$ the same number of times. Signs alternate $+,-,+,\dots$. Multiply each D entry by the I entry **one row lower**, with that row's sign, and add. For $\int x^2e^x\,dx$: D $=x^2,\,2x,\,2,\,0$; I $=e^x$ each time; result $x^2e^x-2xe^x+2e^x+C$.

### 5.3 Loop trick
For $I=\int e^x\sin x\,dx$, parts twice brings back $I$ itself: $I=e^x\sin x-e^x\cos x-I$, so $I=\tfrac12e^x(\sin x-\cos x)+C$.

> [!example] Worked problem 5: mean lifetime of a muon
> Muons that stop in a detector decay at random. The probability density of decaying at time $t$ is $p(t)=\dfrac1\tau e^{-t/\tau}$ with $\tau=2.197\,\mu\mathrm{s}$. Find the mean decay time $\langle t\rangle$ and the spread $\sigma$.
>
> **Chain.** mean $=\int t\,p\,dt$ → parts with $u=t$ → $\langle t^2\rangle$ by parts again → $\sigma^2=\langle t^2\rangle-\langle t\rangle^2$.
>
> **Solve.** With $u=t$, $dv=\frac1\tau e^{-t/\tau}dt$, $v=-e^{-t/\tau}$:
> $$
> \langle t\rangle=\Big[-te^{-t/\tau}\Big]_0^\infty+\int_0^\infty e^{-t/\tau}dt=0+\tau
> $$
> In the same way, $\langle t^2\rangle=\Big[-t^2e^{-t/\tau}\Big]_0^\infty+\int_0^\infty2t\,e^{-t/\tau}dt=2\tau\langle t\rangle=2\tau^2$. So
> $$
> \boxed{\langle t\rangle=\tau=2.197\,\mu\mathrm{s}},\qquad\sigma=\sqrt{2\tau^2-\tau^2}=\boxed{\tau=2.197\,\mu\mathrm{s}}
> $$
>
> **Check.** Boundary terms vanish: at $\infty$ the exponential beats any power of $t$; at $0$, $t=0$ ✓. Total probability $\int_0^\infty p\,dt=1$ ✓. Numerical integration gives the same ✓. For an exponential the spread equals the mean — individual decay times are very scattered. Relevant to [[Project - CosmicWatch muon detector]].

## 6. Partial fractions

### 6.1 Method
A fraction of polynomials is split into simple pieces that are in the table. First factor the bottom; each factor gives these pieces:

| Factor in the bottom | Pieces |
|---|---|
| $(x-p)$ | $\dfrac{A}{x-p}$ |
| $(x-p)^2$ | $\dfrac{A}{x-p}+\dfrac{B}{(x-p)^2}$ |
| $x^2+q$ (no real roots) | $\dfrac{Bx+C}{x^2+q}$ |
| top degree ≥ bottom degree | divide first |

Multiply by the whole bottom. The result is an **identity, true for every $x$**, so you may put in any $x$ you like: choose the values that kill all terms but one; compare coefficients for what is left. Example: $\dfrac{1}{x(x+1)}=\dfrac Ax+\dfrac{B}{x+1}$ gives $1=A(x+1)+Bx$; $x=0\Rightarrow A=1$, $x=-1\Rightarrow B=-1$.

> [!example] Worked problem 6: falling with air resistance
> A skydiver feels drag $bv^2$, so $\dot v=g\left(1-v^2/v_t^2\right)$ with terminal speed $v_t=50\,\mathrm{m/s}$. Starting from rest, find $v(t)$ and the time to reach $90\%$ of $v_t$.
>
> **Chain.** separate variables → $u=v/v_t$ → partial fractions → invert.
>
> **Solve.** $\displaystyle\int_0^v\frac{dv}{1-v^2/v_t^2}=gt$. With $u=v/v_t$: $\displaystyle v_t\int_0^{u}\frac{du}{(1-u)(1+u)}=gt$. Split: $\dfrac{1}{(1-u)(1+u)}=\dfrac{1/2}{1-u}+\dfrac{1/2}{1+u}$, so
> $$
> \frac{v_t}{2}\ln\frac{1+u}{1-u}=gt\quad\Rightarrow\quad\boxed{v(t)=v_t\tanh\!\left(\frac{gt}{v_t}\right)}
> $$
> For $u=0.9$:
> $$
> t=\frac{v_t}{2g}\ln\frac{1.9}{0.1}=\frac{50}{19.62}\ln19=\boxed{7.5\,\mathrm{s}}
> $$
>
> **Check.** Small $t$: $\tanh s\approx s$, so $v\approx gt$, free fall ✓. Large $t$: $v\to v_t$ ✓. Without drag, $45\,\mathrm{m/s}$ takes only $4.6\,\mathrm{s}$; drag makes it longer ✓. A numerical ODE solver gives $v(7.50\,\mathrm{s})=0.900\,v_t$ ✓.

![[integration-fig3.png]]

> [!tip] What to draw
> $v(t)$ for the skydiver: the curve $v_t\tanh(gt/v_t)$ rising and flattening onto the dashed line $v=v_t=50\,\mathrm{m/s}$, together with the straight line $v=gt$ (no drag) that it follows at first. Mark $t=7.5\,\mathrm{s}$ where $v=0.9v_t$.

## 7. Two definite integrals worth knowing

**Powers times an exponential.** Let $I_n=\int_0^\infty x^ne^{-x}dx$. Parts with $u=x^n$ (boundary term $0$) gives $I_n=nI_{n-1}$ — a **reduction formula**. Since $I_0=1$:
$$
\boxed{\int_0^\infty x^ne^{-x}dx=n!},\qquad\int_0^\infty x^ne^{-ax}dx=\frac{n!}{a^{n+1}}
$$
**The Gaussian integral.**
$$
\boxed{\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi}
$$
Honest note: $e^{-x^2}$ has no antiderivative in terms of ordinary functions. This result is proved with a double integral in polar coordinates (the next maths topic). Numerical check: $1.7725=\sqrt\pi$ ✓. It is the normalisation of the bell curve in [[Probability and uncertainty lesson]].

## 8. Setting up integrals: slice, write the piece, add up

| Quantity | One slice | Total |
|---|---|---|
| mass | $dm=\lambda\,dx$ (rod), $\sigma\,dA$, $\rho\,dV$ | $M=\int dm$ |
| centre of mass | $x\,dm$ | $x_{\text{cm}}=\frac1M\int x\,dm$ |
| moment of inertia | $r^2\,dm$ | $I=\int r^2\,dm$ |
| work | $F(x)\,dx$ | $W=\int F\,dx$ |
| charge | $\rho\,dV$ | $Q=\int\rho\,dV$ |

Here $\lambda$, $\sigma$, $\rho$ are mass (or charge) per length, per area and per volume.

![[integration-fig4.png]]

> [!tip] What to draw
> A uniform rod of length $L$ along the $x$-axis, the rotation axis at the left end ($x=0$), and one thin slice of width $dx$ at distance $x$, with mass $dm=(M/L)\,dx$.

> [!example] Worked problem 7: moments of inertia of a rod and a disk
> (a) A uniform rod, $M=0.50\,\mathrm{kg}$, $L=1.20\,\mathrm{m}$, about one end and about its centre. (b) A uniform disk, $M=2.0\,\mathrm{kg}$, $R=0.30\,\mathrm{m}$, about its axis.
>
> **Chain.** slice → $dm$ → $r^2\,dm$ → integrate.
>
> **Solve.** (a) $dm=\dfrac ML\,dx$:
> $$
> I_{\text{end}}=\int_0^L x^2\frac ML\,dx=\frac{ML^2}{3}=\boxed{0.24\,\mathrm{kg\,m^2}},\qquad I_{\text{centre}}=\int_{-L/2}^{L/2}x^2\frac ML\,dx=\frac{ML^2}{12}=\boxed{0.060\,\mathrm{kg\,m^2}}
> $$
> (b) Rings of radius $r$, width $dr$: $dm=\dfrac{M}{\pi R^2}\,2\pi r\,dr$, all at distance $r$:
> $$
> I=\int_0^Rr^2\,\frac{2M}{R^2}\,r\,dr=\frac{2M}{R^2}\cdot\frac{R^4}{4}=\frac12MR^2=\boxed{0.090\,\mathrm{kg\,m^2}}
> $$
>
> **Check.** Parallel-axis theorem: $\dfrac{ML^2}{12}+M\left(\dfrac L2\right)^2=\dfrac{ML^2}{3}$ ✓. The disk value is less than $MR^2$ (a ring), because most mass is closer to the axis ✓. Units $\mathrm{kg\,m^2}$ ✓.

## 9. Volumes, lengths and surfaces of revolution
Rotate the graph $y=f(x)$ about the $x$-axis.
- **Volume.** A slice is a disk of radius $y$, thickness $dx$: $dV=\pi y^2\,dx$.
- **Arc length.** A tiny piece of curve has $ds=\sqrt{dx^2+dy^2}=\sqrt{1+y'^2}\,dx$.
- **Surface.** A slice is a band of circumference $2\pi y$ and slant width $ds$.
$$
\boxed{V=\pi\int_a^by^2\,dx,\qquad s=\int_a^b\sqrt{1+y'^2}\,dx,\qquad S=2\pi\int_a^by\sqrt{1+y'^2}\,dx}
$$
Sphere ($y=\sqrt{R^2-x^2}$): $V=\pi\int_{-R}^{R}(R^2-x^2)\,dx=\tfrac43\pi R^3$ ✓; $y\sqrt{1+y'^2}=R$, so $S=2\pi R\cdot2R=4\pi R^2$ ✓. Cone ($y=Rx/H$): $V=\pi\dfrac{R^2}{H^2}\dfrac{H^3}{3}=\tfrac13\pi R^2H$ ✓.

> [!warning] Traps
> - Forgetting $+C$ in an indefinite integral, or forgetting to use the initial condition to find it.
> - Substitution: changing the variable but **not the limits** (or changing limits and then substituting back as well).
> - $\int\frac{dx}{x}=\ln\lvert x\rvert$, not $\frac{x^0}{0}$; the power rule fails for $n=-1$.
> - $\int e^{ax}dx=\frac1ae^{ax}$ and $\int\cos ax\,dx=\frac1a\sin ax$: the $\frac1a$ is often lost.
> - Signs: $\int\sin x\,dx=-\cos x$; $\int e^{-x/\tau}dx=-\tau e^{-x/\tau}$.
> - By parts with $u=e^x$ instead of $u=x^n$: the power never goes away.
> - Partial fractions: a repeated factor needs both powers; an irreducible quadratic needs $Bx+C$ on top; divide first if the top degree is too high.
> - Slicing: every bit of a ring must be at the **same** distance from the point or axis; otherwise slice differently.
> - A definite integral over a symmetric interval of an odd function is $0$ — but only if the limits really are symmetric.

> [!question] Practice
> 1. $\int_0^\pi\sin x\,dx$.
> 2. $\int_0^1x\sqrt{1-x^2}\,dx$.
> 3. $\int_0^\infty x^2e^{-x}\,dx$.
> 4. $\int\dfrac{dx}{x^2-1}$.
> 5. A rod of length $L$ has density $\lambda=\lambda_0x/L$. Find its mass and centre of mass.
> 6. $\int_0^{\pi/2}x\cos x\,dx$.
> 7. How much work is needed to stretch a spring with $k=200\,\mathrm{N/m}$ by $10\,\mathrm{cm}$ from its natural length?

> [!success]- Solution 1
> $$
> \Big[-\cos x\Big]_0^\pi=-(-1)-(-1)=\boxed{2}
> $$
> Check: the area of one arch of $\sin$ is positive and a little less than the rectangle $\pi\times1$ ✓.

> [!success]- Solution 2
> $u=1-x^2$, $du=-2x\,dx$, limits $1\to0$:
> $$
> -\frac12\int_1^0u^{1/2}du=\frac12\cdot\frac23\Big[u^{3/2}\Big]_0^1=\boxed{\frac13}
> $$

> [!success]- Solution 3
> Reduction formula with $n=2$: $\boxed{2!=2}$.

> [!success]- Solution 4
> $\dfrac{1}{(x-1)(x+1)}=\dfrac{A}{x-1}+\dfrac{B}{x+1}$, $1=A(x+1)+B(x-1)$: $x=1\Rightarrow A=\tfrac12$, $x=-1\Rightarrow B=-\tfrac12$.
> $$
> \int\frac{dx}{x^2-1}=\boxed{\frac12\ln\left\lvert\frac{x-1}{x+1}\right\rvert+C}
> $$

> [!success]- Solution 5
> $$
> M=\int_0^L\frac{\lambda_0x}{L}dx=\frac{\lambda_0L}{2},\qquad x_{\text{cm}}=\frac1M\int_0^Lx\frac{\lambda_0x}{L}dx=\frac{2}{\lambda_0L}\cdot\frac{\lambda_0L^2}{3}=\boxed{\frac{2L}{3}}
> $$
> Check: heavier towards $x=L$, so the centre of mass is past the middle ✓.

> [!success]- Solution 6
> By parts (Section 5.1): $\Big[x\sin x+\cos x\Big]_0^{\pi/2}=\left(\frac\pi2+0\right)-(0+1)=\boxed{\frac\pi2-1\approx0.571}$

> [!success]- Solution 7
> The force you apply is $F=kx$:
> $$
> W=\int_0^{0.10}200x\,dx=100\,(0.10)^2=\boxed{1.0\,\mathrm{J}}
> $$
> Check: $\tfrac12kx^2$, the spring energy ✓.

Next: [[Probability and uncertainty lesson]], [[Vector calculus lesson]]. Formulas: [[Maths cheat sheet]].
