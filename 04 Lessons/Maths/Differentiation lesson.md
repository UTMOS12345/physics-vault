---
tags: [lesson, math, mechanics]
---

A derivative measures how fast one quantity changes when another changes: velocity is the rate of change of position, acceleration of velocity, force is minus the rate of change of potential energy. Almost every law in [[Mechanics cheat sheet|mechanics]] and [[Electrodynamics from Zero|electrodynamics]] is written with derivatives. This note builds them from one definition (the slope of a tiny chord), derives every rule and standard derivative, and then uses them on real physics: equilibrium and small oscillations, Fermat's principle ([[Optics lesson]]), uncertainty estimates and optimisation with a constraint. Derivatives with several variables continue in [[Vector calculus lesson]]; the reverse operation is in [[Integration lesson]].

> [!info] The whole topic in one sentence
> The derivative $f'(x)$ is the slope of the graph at $x$: the limit of (change in $f$) ÷ (change in $x$) as the change in $x$ shrinks to zero; every rule (product, chain, quotient, implicit, parametric) follows from that one definition.

## 1. The derivative from first principles

### 1.1 Definition
For a straight line the slope is $\Delta y/\Delta x$ and it is the same everywhere. A curve has a different steepness at every point. Take two points on the graph of $f$: one at $x$, one a small step $h$ further, at $x+h$. The line through them (a **secant**) has slope
$$
\frac{f(x+h)-f(x)}{h}
$$
Now let $h$ shrink. The secant turns into the **tangent** line at $x$, and its slope is the **derivative**:
$$
\boxed{f'(x)=\frac{df}{dx}=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}}
$$
"$\lim_{h\to0}$" means: the value the fraction approaches as $h$ gets as close to $0$ as we like (we never set $h=0$, which would give $0/0$).

![[differentiation-fig1.png]]

> [!tip] What to draw
> The curve $y=x^2$, the point at $x=1$, a second point at $x=1+h$, the secant through both, and the tangent at $x=1$ with slope $2$. As $h$ shrinks the secant rotates onto the tangent.

### 1.2 Two examples
**$f=x^2$.** Expand the top:
$$
\frac{(x+h)^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h\;\xrightarrow{h\to0}\;2x
$$
**$f=x^n$ ($n$ a positive integer).** By the binomial theorem $(x+h)^n=x^n+nx^{n-1}h+(\text{terms with }h^2,h^3,\dots)$. Subtract $x^n$, divide by $h$; every leftover term still contains $h$ and vanishes:
$$
\boxed{\frac{d}{dx}x^n=nx^{n-1}}
$$
(Section 4 shows it holds for any real $n$, e.g. $\sqrt x=x^{1/2}$ gives $\tfrac12x^{-1/2}$.)

### 1.3 Notation
| Symbol | Meaning |
|---|---|
| $f'(x)$, $\dfrac{df}{dx}$ | derivative of $f$ with respect to $x$ |
| $f''(x)$, $\dfrac{d^2f}{dx^2}$ | second derivative (derivative of the derivative) |
| $\dot x=\dfrac{dx}{dt}$ | derivative with respect to time (physics notation) |
| $\ddot x=\dfrac{d^2x}{dt^2}$ | second time derivative |

> [!example] Worked problem 1: velocity of a falling ball from first principles
> A ball falls from rest, $x(t)=\tfrac12gt^2$ with $g=9.81\,\mathrm{m/s^2}$. Find its velocity at $t=2.0\,\mathrm{s}$ from secants, then exactly.
>
> **Chain.** definition of derivative → secant slopes for shrinking $h$ → limit.
>
> **Solve.** Secant slopes $\dfrac{x(2+h)-x(2)}{h}$:
> $$
> \begin{aligned}
> h=0.1\,\mathrm{s}&:\ 20.11\,\mathrm{m/s}\\
> h=0.01\,\mathrm{s}&:\ 19.67\,\mathrm{m/s}\\
> h=0.001\,\mathrm{s}&:\ 19.625\,\mathrm{m/s}
> \end{aligned}
> $$
> Exactly: $v=\dot x=\tfrac12g\cdot2t=gt$, so
> $$
> \boxed{v(2.0\,\mathrm{s})=19.62\,\mathrm{m/s}}
> $$
>
> **Check.** The secant slopes approach $19.62$ from above (the secant reaches into the future, where the ball is faster) ✓. Units: $\mathrm{m/s^2}\times\mathrm{s}=\mathrm{m/s}$ ✓. $v=gt$ is the familiar free-fall result ✓.

## 2. Standard derivatives

### 2.1 Sine and cosine
Use $\sin(x+h)=\sin x\cos h+\cos x\sin h$:
$$
\frac{\sin(x+h)-\sin x}{h}=\sin x\,\frac{\cos h-1}{h}+\cos x\,\frac{\sin h}{h}
$$
Two small-angle facts, true **only in radians**: $\dfrac{\sin h}{h}\to1$ (a tiny arc is almost a straight chord) and $\dfrac{\cos h-1}{h}\to0$ (because $\cos h\approx1-\tfrac12h^2$). With $h=0.1$: $\sin(0.1)/0.1=0.9983$ and $(\cos0.1-1)/0.1=-0.050$. So
$$
\boxed{\frac{d}{dx}\sin x=\cos x},\qquad\boxed{\frac{d}{dx}\cos x=-\sin x}
$$
(The cosine result comes the same way from $\cos(x+h)=\cos x\cos h-\sin x\sin h$.)

### 2.2 The exponential
Define the number $e$ by one property: the graph of $e^x$ has slope exactly $1$ at $x=0$, i.e. $\dfrac{e^h-1}{h}\to1$. Numerically $e=2.71828\dots$ (check: $(e^{0.01}-1)/0.01=1.005$). Then
$$
\frac{e^{x+h}-e^x}{h}=e^x\,\frac{e^h-1}{h}\;\to\;e^x\qquad\Rightarrow\qquad\boxed{\frac{d}{dx}e^x=e^x}
$$
$e^x$ is the function that equals its own slope. That is why it appears whenever "rate of change ∝ amount" (decay, charging capacitors, drag).

### 2.3 Hyperbolic functions
$\sinh x=\tfrac12(e^x-e^{-x})$ and $\cosh x=\tfrac12(e^x+e^{-x})$. Differentiate term by term (the chain rule of Section 3 gives $\frac{d}{dx}e^{-x}=-e^{-x}$):
$$
\frac{d}{dx}\sinh x=\cosh x,\qquad\frac{d}{dx}\cosh x=+\sinh x
$$

### 2.4 Table (memorise)
| $f(x)$ | $f'(x)$ | $f(x)$ | $f'(x)$ |
|---|---|---|---|
| $x^n$ | $nx^{n-1}$ | $\sinh x$ | $\cosh x$ |
| $\sin x$ | $\cos x$ | $\cosh x$ | $\sinh x$ |
| $\cos x$ | $-\sin x$ | $\tanh x$ | $1/\cosh^2x$ |
| $\tan x$ | $1/\cos^2x$ | $\arcsin x$ | $1/\sqrt{1-x^2}$ |
| $e^{ax}$ | $ae^{ax}$ | $\arccos x$ | $-1/\sqrt{1-x^2}$ |
| $a^x$ | $a^x\ln a$ | $\arctan x$ | $1/(1+x^2)$ |
| $\ln x$ | $1/x$ | $\operatorname{arsinh}x$ | $1/\sqrt{x^2+1}$ |

The rows not derived here ($\tan$, $\ln$, the inverse functions, $a^x=e^{x\ln a}$) follow in Sections 3 and 4.

## 3. Rules

### 3.1 Sum and constant
The limit of a sum is the sum of the limits, so $(af+bg)'=af'+bg'$ for constants $a,b$.

### 3.2 Product rule
Think of $u\,v$ as the area of a rectangle with sides $u$ and $v$. Change $x$ a little: the sides grow by $du$ and $dv$. The area gains a strip $v\,du$, a strip $u\,dv$ and a tiny corner $du\,dv$, which is negligible (small × small). Divide by $dx$:
$$
\boxed{(uv)'=u'v+uv'}
$$

### 3.3 Chain rule
If $y$ depends on $u$ and $u$ depends on $x$, a small change $\Delta x$ causes $\Delta u$, which causes $\Delta y$. Exactly $\dfrac{\Delta y}{\Delta x}=\dfrac{\Delta y}{\Delta u}\cdot\dfrac{\Delta u}{\Delta x}$; take the limit:
$$
\boxed{\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}}
$$
In words: derivative of the outside (inside left alone) × derivative of the inside. Example: $\dfrac{d}{dx}\sin(x^2)=\cos(x^2)\cdot2x$.

### 3.4 Quotient rule
Write $u/v=u\cdot v^{-1}$. By the chain rule $(v^{-1})'=-v^{-2}v'$. The product rule then gives
$$
\boxed{\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}}
$$
Example: $\tan x=\dfrac{\sin x}{\cos x}$ gives $\dfrac{\cos^2x+\sin^2x}{\cos^2x}=\dfrac{1}{\cos^2x}$.

> [!example] Worked problem 2: simple harmonic motion
> A mass on a spring moves as $x(t)=A\cos\omega t$ with $A=0.050\,\mathrm{m}$ and $\omega=4.0\,\mathrm{rad/s}$. Find $v(t)$, $a(t)$, their maximum values, and the relation between $a$ and $x$.
>
> **Chain.** chain rule (inside $\omega t$ has derivative $\omega$) → differentiate twice → compare with $x$.
>
> **Solve.**
> $$
> \begin{aligned}
> v=\dot x&=-A\omega\sin\omega t\\
> a=\ddot x&=-A\omega^2\cos\omega t=-\omega^2x
> \end{aligned}
> $$
> $$
> \boxed{v_{\max}=A\omega=0.20\,\mathrm{m/s}},\qquad\boxed{a_{\max}=A\omega^2=0.80\,\mathrm{m/s^2}}
> $$
>
> **Check.** At $x=\pm A$ the speed is $0$ and $\lvert a\rvert$ is largest (turning points) ✓. $a=-\omega^2x$ points back towards the centre ✓. Units: $\mathrm{m}\cdot\mathrm{s^{-1}}$ and $\mathrm{m}\cdot\mathrm{s^{-2}}$ ✓. $\ddot x=-\omega^2x$ is the equation of every small oscillation (Section 6).

## 4. Implicit differentiation and inverse functions

### 4.1 Implicit differentiation
Sometimes $y$ is not given as "$y=\dots$" but hidden in an equation. Differentiate both sides with respect to $x$; every time you differentiate something containing $y$, the chain rule adds a factor $dy/dx$. Circle $x^2+y^2=R^2$:
$$
2x+2y\frac{dy}{dx}=0\quad\Rightarrow\quad\frac{dy}{dx}=-\frac xy
$$
Check: the radius to $(x,y)$ has slope $y/x$; the product of the two slopes is $-1$, so the tangent is perpendicular to the radius ✓.

Physics: for an isothermal ideal gas $PV=\text{const}$, so $P\,dV+V\,dP=0$ and $\dfrac{dP}{dV}=-\dfrac PV$ (see [[Thermodynamics lesson - second law]]).

The same trick with $t$ as the variable gives **related rates**: when two quantities are tied by an equation, their rates are tied too.

![[differentiation-fig2.png]]

> [!tip] What to draw
> A ladder of length $L$ leaning on a wall. Bottom at distance $x$ from the wall, moving away with $\dot x$; top at height $y$, sliding down with $\dot y$. The right angle is at the foot of the wall.

> [!example] Worked problem 3: the sliding ladder
> A $5.0\,\mathrm{m}$ ladder slides; its foot moves away from the wall at $0.50\,\mathrm{m/s}$. How fast does the top move when the foot is $3.0\,\mathrm{m}$ from the wall?
>
> **Chain.** Pythagoras $x^2+y^2=L^2$ → differentiate in time → solve for $\dot y$.
>
> **Solve.** $2x\dot x+2y\dot y=0$, so $\dot y=-\dfrac{x}{y}\dot x$. At $x=3.0\,\mathrm{m}$, $y=\sqrt{25-9}=4.0\,\mathrm{m}$:
> $$
> \dot y=-\frac{3.0}{4.0}(0.50)=\boxed{-0.375\,\mathrm{m/s}}
> $$
>
> **Check.** Negative: the top moves down ✓. Limit $x\to0$: $\dot y\to0$ (ladder almost vertical, the top barely moves) ✓. Limit $y\to0$: $\dot y\to\infty$ — impossible in reality; the top leaves the wall before that, so the model breaks down (honest limit) ✓.

### 4.2 Inverse functions
If $y=f(x)$ then $x=f^{-1}(y)$. A small step satisfies $\Delta y/\Delta x=1/(\Delta x/\Delta y)$, so
$$
\boxed{\frac{dy}{dx}=\frac{1}{dx/dy}}
$$
**$\ln x$.** $y=\ln x$ means $x=e^y$, so $dx/dy=e^y=x$ and $\boxed{\dfrac{d}{dx}\ln x=\dfrac1x}$.

**Any real power.** $x^n=e^{n\ln x}$; chain rule: $e^{n\ln x}\cdot\dfrac nx=nx^{n-1}$ ✓ for every real $n$.

**$\arcsin x$.** $y=\arcsin x$ means $x=\sin y$, so $dx/dy=\cos y=\sqrt{1-\sin^2y}=\sqrt{1-x^2}$ (positive, since $-\pi/2\le y\le\pi/2$). Hence $\dfrac{d}{dx}\arcsin x=\dfrac{1}{\sqrt{1-x^2}}$. The same three steps give the other inverse rows of the table, e.g. $\arctan$: $dx/dy=1/\cos^2y=1+\tan^2y=1+x^2$.

## 5. Parametric curves
Often $x$ and $y$ both depend on a parameter $t$ (usually time). The chain rule $\dfrac{dy}{dt}=\dfrac{dy}{dx}\dfrac{dx}{dt}$ gives
$$
\boxed{\frac{dy}{dx}=\frac{dy/dt}{dx/dt}},\qquad\boxed{\frac{d^2y}{dx^2}=\frac{\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)}{dx/dt}}
$$
The second formula is the same rule applied to the function $dy/dx$. It is **not** $\ddot y/\ddot x$.

> [!example] Worked problem 4: slope and curvature of a projectile path
> A ball is thrown at $v_0=20\,\mathrm{m/s}$, $\theta=30^\circ$: $x=v_0\cos\theta\,t$, $y=v_0\sin\theta\,t-\tfrac12gt^2$. Find $dy/dx$ at $t=1.0\,\mathrm{s}$ and $d^2y/dx^2$.
>
> **Chain.** parametric slope → differentiate the slope in $t$ → divide by $\dot x$.
>
> **Solve.**
> $$
> \frac{dy}{dx}=\frac{v_0\sin\theta-gt}{v_0\cos\theta}=\frac{10.0-9.81}{17.32}=\boxed{0.011}
> $$
> $$
> \frac{d^2y}{dx^2}=\frac{-g/(v_0\cos\theta)}{v_0\cos\theta}=-\frac{g}{v_0^2\cos^2\theta}=\boxed{-0.0327\,\mathrm{m^{-1}}}
> $$
>
> **Check.** Eliminate $t$: $y=x\tan\theta-\dfrac{gx^2}{2v_0^2\cos^2\theta}$, whose second derivative is $-g/(v_0^2\cos^2\theta)$ ✓ (also checked numerically). Slope $\approx0$ at $t=1.0\,\mathrm{s}$: the top is at $t=v_0\sin\theta/g=1.02\,\mathrm{s}$ ✓. The wrong formula $\ddot y/\ddot x=-g/0$ is meaningless — a clear sign it is wrong.

## 6. Stationary points and small oscillations

### 6.1 The second-derivative test
At a **stationary point** $f'(x_0)=0$: the tangent is flat. Near it, the tangent-line term vanishes and the next term of the Taylor expansion decides:
$$
f(x_0+\delta)\approx f(x_0)+\tfrac12f''(x_0)\,\delta^2
$$
| $f''(x_0)$ | Shape | Type |
|---|---|---|
| $>0$ | bends up | minimum |
| $<0$ | bends down | maximum |
| $=0$ | undecided | check the sign of $f'$ on both sides ($x^3$: neither; $x^4$: minimum) |

### 6.2 Equilibrium and the frequency of small oscillations
A particle with potential energy $U(x)$ feels $F=-dU/dx$ ([[04 Potential and energy]]). Equilibrium: $U'(x_0)=0$. Near it, with $\delta=x-x_0$:
$$
U\approx U(x_0)+\tfrac12U''(x_0)\delta^2\quad\Rightarrow\quad F=-U''(x_0)\,\delta\quad\Rightarrow\quad m\ddot\delta=-U''(x_0)\,\delta
$$
This is the SHM equation of Worked problem 2 with $\omega^2=U''/m$. If $U''>0$ the force pulls back (stable); if $U''<0$ it pushes away (unstable):
$$
\boxed{\omega=\sqrt{\frac{U''(x_0)}{m}}}\qquad\text{(for an angle coordinate: }\omega=\sqrt{U''(\theta_0)/I}\text{)}
$$

![[differentiation-fig3.png]]

> [!tip] What to draw
> A double-well potential $U=U_0[(x/a)^4-2(x/a)^2]$: two minima at $x=\pm a$ (stable), a maximum at $x=0$ (unstable). At the right minimum, draw the parabola $U(a)+\tfrac12U''(a)(x-a)^2$ hugging the curve — near the bottom every smooth well looks like a parabola, which is why small oscillations are always SHM.

> [!example] Worked problem 5: period of a pendulum from its potential
> A pendulum of length $L=1.00\,\mathrm{m}$ has $U(\theta)=mgL(1-\cos\theta)$ and moment of inertia $I=mL^2$ about the pivot. Find the period of small swings.
>
> **Chain.** $U'(\theta)=0$ → $U''$ at the equilibrium → $\omega=\sqrt{U''/I}$ → $T=2\pi/\omega$.
>
> **Solve.** $U'=mgL\sin\theta=0$ at $\theta=0$; $U''=mgL\cos\theta=mgL>0$ there (stable).
> $$
> \omega=\sqrt{\frac{mgL}{mL^2}}=\sqrt{\frac gL}=3.13\,\mathrm{rad/s},\qquad T=\frac{2\pi}{\omega}=\boxed{2.01\,\mathrm{s}}
> $$
>
> **Check.** The mass cancels, as experiment shows ✓. Units: $\sqrt{(\mathrm{m/s^2})/\mathrm{m}}=\mathrm{s^{-1}}$ ✓. Longer $L$ → slower ✓. At $\theta=\pi$, $U''=-mgL<0$: upside-down is an unstable equilibrium ✓.

### 6.3 Minimum time: Fermat's principle
Light goes between two points along the path that takes the least time (more exactly, a stationary time). This gives Snell's law.

![[differentiation-fig4.png]]

> [!tip] What to draw
> A horizontal boundary. Point $A$ at height $a$ above it, point $B$ at depth $b$ below it, horizontal separation $d$. The ray crosses the boundary at distance $x$ from the foot of $A$. Angles $\theta_1$, $\theta_2$ are measured from the normal. Speed $v_1$ above, $v_2$ below.

> [!example] Worked problem 6: Snell's law from minimum time
> Find the crossing point that minimises the travel time, and the resulting law. Numbers: $a=b=1.0\,\mathrm{m}$, $d=2.0\,\mathrm{m}$, $v_1=c$, $v_2=c/1.5$ (glass).
>
> **Chain.** time $t(x)$ → $dt/dx=0$ → read off the angles → numbers.
>
> **Solve.**
> $$
> t(x)=\frac{\sqrt{a^2+x^2}}{v_1}+\frac{\sqrt{b^2+(d-x)^2}}{v_2},\qquad\frac{dt}{dx}=\frac{x}{v_1\sqrt{a^2+x^2}}-\frac{d-x}{v_2\sqrt{b^2+(d-x)^2}}=0
> $$
> The two fractions are $\sin\theta_1$ and $\sin\theta_2$, so
> $$
> \boxed{\frac{\sin\theta_1}{v_1}=\frac{\sin\theta_2}{v_2}}\quad\Longleftrightarrow\quad n_1\sin\theta_1=n_2\sin\theta_2
> $$
> Solving numerically: $x=1.363\,\mathrm{m}$, $\theta_1=53.7^\circ$, $\theta_2=32.5^\circ$, and $\sin\theta_1/\sin\theta_2=1.500$ ✓. Time $11.56\,\mathrm{ns}$, against $11.79\,\mathrm{ns}$ for the straight line.
>
> **Check.** The ray bends towards the normal in the slower medium ✓. With $v_1=v_2$ the condition gives $\theta_1=\theta_2$, a straight line ✓. The bent path is longer but faster: it spends less length in the slow glass ✓.

## 7. Small changes and the tangent line
From the definition, for a small but finite $\Delta x$:
$$
\boxed{\Delta f\approx f'(x)\,\Delta x}
$$
The curve is replaced by its tangent line. This is how measurement errors carry through a formula ([[Probability and uncertainty lesson]]).

> [!example] Worked problem 7: how sensitive is a pendulum clock?
> $T=2\pi\sqrt{L/g}$ with $L=1.00\,\mathrm{m}$. If $L$ grows by $1.0\%$ (thermal expansion), how much does $T$ change?
>
> **Chain.** $dT/dL$ → relative change → numbers.
>
> **Solve.**
> $$
> \frac{dT}{dL}=\frac{2\pi}{\sqrt g}\cdot\frac{1}{2\sqrt L}=\frac{T}{2L}\quad\Rightarrow\quad\frac{\Delta T}{T}=\frac12\,\frac{\Delta L}{L}=0.50\%
> $$
> $$
> \Delta T=0.0050\times2.006\,\mathrm{s}=\boxed{0.010\,\mathrm{s}}
> $$
>
> **Check.** Power rule shortcut: $T\propto L^{1/2}$, so the relative change is $\tfrac12$ of that of $L$ ✓. Over a day ($43\,000$ swings) this is about $7$ minutes slow — why clock pendulums are temperature-compensated.

## 8. Several variables: chain rule and Lagrange multipliers

### 8.1 Partial derivatives and the chain rule
For $f(x,y)$ the partial derivative $\partial f/\partial x$ holds $y$ fixed (full treatment in [[Vector calculus lesson]]). If both variables move, the changes add (total differential): $df=\dfrac{\partial f}{\partial x}dx+\dfrac{\partial f}{\partial y}dy$. Divide by $dt$:
$$
\boxed{\frac{df}{dt}=\frac{\partial f}{\partial x}\dot x+\frac{\partial f}{\partial y}\dot y}
$$
Check: $f=x^2+y^2$ on the circle $x=\cos t$, $y=\sin t$ gives $2\cos t(-\sin t)+2\sin t\cos t=0$ — correct, since $f=1$ stays constant.

### 8.2 Lagrange multipliers: best value under a constraint
**Problem:** make $f(x,y)$ largest or smallest while the point stays on the curve $g(x,y)=c$.

At the best point, a small step $d\vec r$ **along the curve** must not change $f$ to first order: $\nabla f\cdot d\vec r=0$. Steps along the curve also keep $g$ fixed: $\nabla g\cdot d\vec r=0$. Both gradients are perpendicular to the same curve, so they are parallel:
$$
\boxed{\nabla f=\lambda\,\nabla g,\qquad g=c}
$$
$\lambda$ is an extra unknown, the **Lagrange multiplier**. Solve all the equations together.

> [!example] Worked problem 8: the can with the least metal
> A closed cylindrical can must hold $V=1.0\,\mathrm{L}$. Which radius $r$ and height $h$ use the least metal?
>
> **Chain.** area $A(r,h)$, constraint $\pi r^2h=V$ → $\nabla A=\lambda\nabla V$ → solve → numbers.
>
> **Solve.**
> $$
> \begin{aligned}
> \partial_r:&\quad4\pi r+2\pi h=\lambda\,2\pi rh\\
> \partial_h:&\quad2\pi r=\lambda\,\pi r^2\ \Rightarrow\ \lambda=2/r
> \end{aligned}
> $$
> Put $\lambda$ into the first line: $4\pi r+2\pi h=4\pi h$, so $\boxed{h=2r}$ (height = diameter). Then $V=2\pi r^3$:
> $$
> r=\left(\frac{1.0\times10^{-3}}{2\pi}\right)^{1/3}=\boxed{5.4\,\mathrm{cm}},\quad h=10.8\,\mathrm{cm},\quad A=6\pi r^2=554\,\mathrm{cm^2}
> $$
>
> **Check.** Without multipliers: substitute $h=V/(\pi r^2)$, minimise $A(r)=2\pi r^2+2V/r$; $A'(r)=4\pi r-2V/r^2=0$ gives the same $r$ ✓ (also checked numerically). Units of $r$: $(\mathrm{m^3})^{1/3}=\mathrm{m}$ ✓. Limits: very thin or very flat cans have huge area, so a minimum in between must exist ✓.

> [!warning] Traps
> - Chain rule: forgetting the inside derivative. $\dfrac{d}{dx}\sin(3x)=3\cos(3x)$, not $\cos(3x)$.
> - $\dfrac{d}{dx}\cos x=-\sin x$, but $\dfrac{d}{dx}\cosh x=+\sinh x$.
> - Trig derivatives need radians. In degrees an extra factor $\pi/180$ appears.
> - Quotient rule: the top is $u'v-uv'$ in that order; swapping gives the wrong sign.
> - Implicit differentiation: every term containing $y$ needs the factor $dy/dx$.
> - Parametric second derivative is not $\ddot y/\ddot x$.
> - $f'(x_0)=0$ with $f''(x_0)=0$ is not automatically an inflection: $x^4$ has a minimum there.
> - Small oscillations: $\omega^2=U''/m$ uses the second derivative **at the equilibrium**, not $U$ itself.
> - $\Delta f\approx f'\Delta x$ fails when $f'=0$ at that point (then the second-order term dominates).

> [!question] Practice
> 1. Find and classify the stationary points of $f(x)=x^2e^{-x}$.
> 2. Differentiate $y=\ln(\cos x)$.
> 3. A spherical balloon's radius grows at $1.0\,\mathrm{cm/s}$. How fast does its volume grow when $r=10\,\mathrm{cm}$?
> 4. $g=4\pi^2L/T^2$. The relative uncertainty in $L$ is $0.5\%$ and in $T$ is $0.2\%$ (independent). Find the relative uncertainty in $g$.
> 5. A bead of mass $m=0.20\,\mathrm{kg}$ has $U=U_0[(x/a)^4-2(x/a)^2]$ with $U_0=1.0\,\mathrm{J}$, $a=0.10\,\mathrm{m}$. Find the equilibria, their stability, and $\omega$ about a stable one.
> 6. A particle moves on a circle: $x=R\cos\omega t$, $y=R\sin\omega t$. Find $dy/dx$ and show the velocity is perpendicular to the radius.

> [!success]- Solution 1
> $f'=2xe^{-x}-x^2e^{-x}=x(2-x)e^{-x}=0$ at $x=0$ and $x=2$. $f''=(2-4x+x^2)e^{-x}$: $f''(0)=2>0$ → minimum ($f=0$); $f''(2)=-2e^{-2}<0$ → maximum, $f(2)=4e^{-2}=\boxed{0.541}$.

> [!success]- Solution 2
> Chain rule with inside $\cos x$:
> $$
> \frac{dy}{dx}=\frac{1}{\cos x}\cdot(-\sin x)=\boxed{-\tan x}
> $$

> [!success]- Solution 3
> $V=\tfrac43\pi r^3$, so $\dot V=4\pi r^2\dot r=4\pi(0.10)^2(0.010)=\boxed{1.26\times10^{-3}\,\mathrm{m^3/s}}$ (about $1.3$ litres per second). Check: $4\pi r^2$ is the surface area; volume grows by area × outward speed ✓.

> [!success]- Solution 4
> Relative changes: $\dfrac{\Delta g}{g}$ gets $1\times0.5\%$ from $L$ and $2\times0.2\%=0.4\%$ from $T$ (power $-2$). Independent errors add in quadrature:
> $$
> \frac{\Delta g}{g}=\sqrt{0.5^2+0.4^2}\,\%=\boxed{0.64\%}
> $$

> [!success]- Solution 5
> $U'=U_0\left(\dfrac{4x^3}{a^4}-\dfrac{4x}{a^2}\right)=0$ at $x=0,\pm a$. $U''=U_0\left(\dfrac{12x^2}{a^4}-\dfrac{4}{a^2}\right)$: at $0$ it is $-400\,\mathrm{J/m^2}$ (unstable); at $\pm a$ it is $8U_0/a^2=800\,\mathrm{J/m^2}$ (stable).
> $$
> \omega=\sqrt{\frac{800}{0.20}}=\boxed{63\,\mathrm{rad/s}}
> $$

> [!success]- Solution 6
> $\dfrac{dy}{dx}=\dfrac{R\omega\cos\omega t}{-R\omega\sin\omega t}=\boxed{-\cot\omega t}$. The radius has slope $\tan\omega t$; the product is $-1$, so velocity ⊥ radius ✓. Speed $=\sqrt{\dot x^2+\dot y^2}=R\omega$.

Next: [[Integration lesson]], [[Vector calculus lesson]]. Formulas: [[Maths cheat sheet]].
