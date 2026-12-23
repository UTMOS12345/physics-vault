---
tags: [lesson, math, probability]
---

Every measurement has an uncertainty, and many physical processes are random: radioactive decay, muons arriving at a detector, molecules in a gas, a random walk of a pollen grain. This note builds the few tools that handle both: the mean, the standard deviation, why independent errors add "in quadrature", why counting $N$ events gives an uncertainty $\sqrt N$, the bell curve, how errors pass through a formula, and how to turn data into a straight line. It uses integrals from [[Integration lesson]] and the tangent-line idea from [[Differentiation lesson]], and it is what you need for the experimental parts of [[Mock 1 - semi-final|mock exams]] and for [[Project - CosmicWatch muon detector]] and [[Project - DVD spectrometer]].

> [!info] The whole topic in one sentence
> Describe a random quantity by its mean $\mu$ and standard deviation $\sigma$; for independent pieces means add and **variances** ($\sigma^2$) add, which is why random effects grow like $\sqrt N$, why averaging $N$ measurements shrinks the error by $\sqrt N$, and why independent errors combine in quadrature.

## 1. Probability and the mean

### 1.1 Discrete outcomes
If an experiment has equally likely outcomes, the probability of an event is (number of favourable outcomes) ÷ (total number). All probabilities add to $1$. A **random variable** $X$ takes values $x$ with probabilities $P(x)$. Its **mean** (expectation value) is the probability-weighted average:
$$
\boxed{\langle X\rangle=\mu=\sum_xx\,P(x)},\qquad\langle f(X)\rangle=\sum_xf(x)\,P(x)
$$
The angle brackets $\langle\ \rangle$ mean "average over many repetitions".

### 1.2 Continuous outcomes: probability density
A waiting time or a position can take any value, so the probability of one exact value is zero. Instead we use a **probability density** $p(x)$: the probability of landing between $x$ and $x+dx$ is $p(x)\,dx$. So probability is **area** under $p$:
$$
P(a<X<b)=\int_a^bp(x)\,dx,\qquad\int p\,dx=1,\qquad\boxed{\langle X\rangle=\int x\,p(x)\,dx}
$$
Sums become integrals. $p$ has units of $1/(\text{units of }x)$, so $p\,dx$ is a pure number.

![[probability-fig1.png]]

> [!tip] What to draw
> Left: a fair die, six bars of height $1/6$ at $x=1,\dots,6$, the mean $3.5$ marked. Right: a uniform density for a waiting time between $0$ and $10\,\mathrm{min}$, height $0.1\,\mathrm{min^{-1}}$; the shaded area between $2$ and $5\,\mathrm{min}$ is the probability $0.3$.

## 2. Spread: variance and standard deviation

### 2.1 Definition
The deviation $X-\mu$ averages to zero (positive and negative cancel), so it cannot measure spread. Square it first:
$$
\boxed{\sigma^2=\big\langle(X-\mu)^2\big\rangle},\qquad\sigma=\text{standard deviation}
$$
$\sigma^2$ is the **variance**. In this note "uncertainty", "error" and "spread" all mean $\sigma$.

### 2.2 The shortcut, step by step
Expand the square:
$$
(X-\mu)^2=X^2-2\mu X+\mu^2
$$
Average each term ($\mu$ is a fixed number, so $\langle\mu X\rangle=\mu\langle X\rangle=\mu^2$):
$$
\sigma^2=\langle X^2\rangle-2\mu^2+\mu^2\quad\Rightarrow\quad\boxed{\sigma^2=\langle X^2\rangle-\langle X\rangle^2}
$$
Note $\langle X^2\rangle$ (average of the squares) is not $\langle X\rangle^2$ (square of the average); the difference is exactly the variance.

> [!example] Worked problem 1: a die and a bus stop
> (a) A fair die. (b) A bus comes every $10\,\mathrm{min}$ and you arrive at a random moment, so your waiting time is uniform on $0$–$10\,\mathrm{min}$. Find $\mu$ and $\sigma$ for each.
>
> **Chain.** $\mu=\sum xP$ (or $\int xp\,dx$) → $\langle X^2\rangle$ → $\sigma^2=\langle X^2\rangle-\mu^2$.
>
> **Solve.** (a)
> $$
> \mu=\frac{1+2+\dots+6}{6}=3.5,\qquad\langle X^2\rangle=\frac{1+4+\dots+36}{6}=\frac{91}{6},\qquad\sigma^2=\frac{91}{6}-\frac{49}{4}=\frac{35}{12}
> $$
> $$
> \boxed{\mu=3.5,\quad\sigma=1.71}
> $$
> (b) $p=1/T$ with $T=10\,\mathrm{min}$:
> $$
> \mu=\int_0^T\frac{t}{T}dt=\frac T2,\qquad\langle t^2\rangle=\int_0^T\frac{t^2}{T}dt=\frac{T^2}{3},\qquad\sigma^2=\frac{T^2}{3}-\frac{T^2}{4}=\frac{T^2}{12}
> $$
> $$
> \boxed{\mu=5.0\,\mathrm{min},\quad\sigma=\frac{T}{\sqrt{12}}=2.89\,\mathrm{min}}
> $$
>
> **Check.** $\sigma$ is smaller than half the range in both cases (most values are not at the extremes) ✓. Units of $\sigma$ equal units of $x$ ✓. The $T/\sqrt{12}$ rule is the standard uncertainty of reading a scale with resolution $T$.

## 3. Sums of independent quantities

### 3.1 Means add; variances add
For any $X$ and $Y$: $\langle X+Y\rangle=\langle X\rangle+\langle Y\rangle$. For the spread, write $\delta X=X-\mu_X$, $\delta Y=Y-\mu_Y$:
$$
\sigma_{X+Y}^2=\big\langle(\delta X+\delta Y)^2\big\rangle=\langle\delta X^2\rangle+\langle\delta Y^2\rangle+2\langle\delta X\,\delta Y\rangle
$$
If $X$ and $Y$ are **independent**, the average of the product is the product of the averages, $\langle\delta X\,\delta Y\rangle=\langle\delta X\rangle\langle\delta Y\rangle=0\cdot0$. So
$$
\boxed{\sigma_{X+Y}^2=\sigma_X^2+\sigma_Y^2}\qquad\text{(independent)}
$$
Standard deviations do **not** add; their squares do. The same holds for $X-Y$ (the minus sign is squared away). Scaling: $\sigma_{aX}=\lvert a\rvert\sigma_X$.

### 3.2 Random walk and averaging
**Random walk.** $N$ independent steps of $\pm1$, each with mean $0$ and variance $1$. The displacement $D$ is their sum:
$$
\langle D\rangle=0,\qquad\langle D^2\rangle=N,\qquad\boxed{D_{\text{rms}}=\sqrt{\langle D^2\rangle}=\sqrt N}
$$
The walker goes nowhere on average, but typically ends $\sqrt N$ steps from the start. This is diffusion.

![[probability-fig2.png]]

> [!tip] What to draw
> Several random walks of $100$ steps each (displacement against step number), wandering up and down, with the curves $\pm\sqrt N$ drawn dashed. Most paths stay roughly inside the dashed envelope, which grows like $\sqrt N$, not like $N$.

**Average of $N$ measurements.** Each has spread $\sigma$. Their sum has variance $N\sigma^2$; dividing by $N$ divides the variance by $N^2$:
$$
\boxed{\sigma_{\text{mean}}=\frac{\sigma}{\sqrt N}}
$$
Four times as many measurements halve the error.

> [!example] Worked problem 2: is the coin fair?
> A coin is tossed $1000$ times. Find the mean and standard deviation of the number of heads. Is $550$ heads suspicious?
>
> **Chain.** each toss = indicator ($1$ for heads, $0$ for tails) → mean and variance of one toss → sum of $1000$ independent tosses.
>
> **Solve.** One toss: $\langle X\rangle=p=\tfrac12$, $\langle X^2\rangle=p$, so $\sigma^2=p-p^2=pq=\tfrac14$. For $N=1000$:
> $$
> \mu=Np=500,\qquad\sigma=\sqrt{Npq}=\sqrt{250}=\boxed{15.8}
> $$
> $550$ is $(550-500)/15.8=\boxed{3.2\,\sigma}$ above the mean.
>
> **Check.** The exact binomial probability of $485$–$515$ heads is $67\%$, close to the $68\%$ of a bell curve ✓. A $3.2\sigma$ deviation happens by chance only about once in a thousand tries, so $550$ heads is strong evidence of an unfair coin. Relative spread $15.8/500=3\%$ shrinks as $1/\sqrt N$ ✓.

## 4. Counting: binomial and Poisson

### 4.1 Binomial
$n$ independent trials, each succeeding with probability $p$ ($q=1-p$). The probability of exactly $k$ successes is (number of orders) × (probability of one order):
$$
P(k)=\binom nkp^kq^{n-k},\qquad\binom nk=\frac{n!}{k!\,(n-k)!}
$$
From the indicator argument of Worked problem 2: $\mu=np$, $\sigma^2=npq$.

### 4.2 Poisson: rare events
Many chances, each very unlikely ($n\to\infty$, $p\to0$), with a fixed average $\lambda=np$. For $k\ll n$: $\binom nk p^k\approx\dfrac{n^k}{k!}\cdot\dfrac{\lambda^k}{n^k}=\dfrac{\lambda^k}{k!}$, and $q^{n-k}\approx(1-\lambda/n)^n\to e^{-\lambda}$. So
$$
\boxed{P(k)=\frac{\lambda^ke^{-\lambda}}{k!}},\qquad\mu=\lambda,\qquad\sigma^2=\lambda
$$
(The variance is $npq\to np=\lambda$ since $q\to1$.) Radioactive decays, cosmic-ray counts and photons arriving at a detector all follow this.

**Counting rule.** If you count $N$ events, the uncertainty is $\sqrt N$ and the relative uncertainty is $1/\sqrt N$.

> [!example] Worked problem 3: muon counting
> A muon detector records $400$ counts in $10.0\,\mathrm{min}$. Give the rate with its uncertainty. How long must you count for a $1\%$ measurement?
>
> **Chain.** Poisson: $\sigma=\sqrt N$ → divide by the time → relative error $1/\sqrt N$.
>
> **Solve.**
> $$
> N=400\pm20\quad\Rightarrow\quad\boxed{\text{rate}=40.0\pm2.0\ \text{per minute}\ (5\%)}
> $$
> $1\%$ needs $1/\sqrt N=0.01$, i.e. $N=10^4$ counts: at $40$ per minute that is $\boxed{250\,\mathrm{min}\approx4\,\mathrm{h}}$.
>
> **Check.** The time is known exactly, so all the error comes from counting ✓. Five times better precision needs $25$ times more counts ✓. Real CosmicWatch rates depend on the detector size; see [[Project - CosmicWatch muon detector]].

## 5. The Gaussian (normal) distribution
$$
\boxed{p(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)}
$$
The prefactor makes the total area $1$: substitute $u=(x-\mu)/(\sigma\sqrt2)$ and use $\int e^{-u^2}du=\sqrt\pi$ from [[Integration lesson]].

| Interval | Probability inside |
|---|---|
| $\mu\pm1\sigma$ | $68.3\%$ |
| $\mu\pm2\sigma$ | $95.4\%$ |
| $\mu\pm3\sigma$ | $99.7\%$ |

**Why it is everywhere.** A sum of many independent small pieces is close to Gaussian, whatever the pieces look like (the central limit theorem — stated here, not proved; the proof is beyond this note). That is why random walks, total measurement errors and large-$\lambda$ Poisson counts look like bell curves. Not everything is Gaussian: a single decay time is exponential, and Poisson with small $\lambda$ is lopsided.

![[probability-fig3.png]]

> [!tip] What to draw
> A bell curve centred at $\mu$ with the region from $\mu-\sigma$ to $\mu+\sigma$ shaded and labelled $68\%$. The height at the peak is $1/(\sigma\sqrt{2\pi})$; doubling $\sigma$ makes the curve twice as wide and half as tall (the area stays $1$).

## 6. Propagating uncertainties

### 6.1 One variable: the tangent line
If $x$ has a small uncertainty $\Delta x$, then $f(x)$ changes by $\Delta f\approx f'(x)\,\Delta x$ ([[Differentiation lesson]]):
$$
\boxed{\Delta f=\lvert f'(x)\rvert\,\Delta x}
$$

### 6.2 Several independent variables: quadrature
Each variable gives its own small, independent change $\frac{\partial f}{\partial x}\Delta x$, $\frac{\partial f}{\partial y}\Delta y$. Independent changes add like the variances of Section 3:
$$
\boxed{\Delta f=\sqrt{\left(\frac{\partial f}{\partial x}\Delta x\right)^2+\left(\frac{\partial f}{\partial y}\Delta y\right)^2+\cdots}}
$$
Two special cases, used constantly:
| Formula | Rule |
|---|---|
| $f=x\pm y$ | absolute errors in quadrature: $\Delta f=\sqrt{\Delta x^2+\Delta y^2}$ |
| $f=x^ay^b$ | relative errors in quadrature: $\dfrac{\Delta f}{f}=\sqrt{\left(a\dfrac{\Delta x}{x}\right)^2+\left(b\dfrac{\Delta y}{y}\right)^2}$ |

> [!example] Worked problem 4: measuring $g$ with a pendulum
> $L=1.000\pm0.005\,\mathrm{m}$ and $T=2.006\pm0.004\,\mathrm{s}$ (from timing $20$ swings). Find $g=4\pi^2L/T^2$ with its uncertainty.
>
> **Chain.** value → relative errors with powers $1$ and $-2$ → quadrature → absolute error.
>
> **Solve.**
> $$
> g=\frac{4\pi^2(1.000)}{(2.006)^2}=9.811\,\mathrm{m/s^2}
> $$
> $$
> \frac{\Delta g}{g}=\sqrt{(0.50\%)^2+(2\times0.20\%)^2}=0.64\%,\qquad\boxed{g=9.81\pm0.06\,\mathrm{m/s^2}}
> $$
>
> **Check.** The $L$ term dominates, so a better ruler helps more than a better stopwatch ✓. Timing $20$ swings divides the reaction-time error by $20$ ✓. The answer agrees with $9.81$ ✓. Quote the error to one or two significant figures and the value to the same decimal place.

### 6.3 When the rules fail
- **Subtracting close numbers.** $x=10.0\pm0.3$, $y=9.0\pm0.4$: $x-y=1.0\pm0.5$, a $50\%$ error from two $3$–$4\%$ measurements. Design experiments to avoid this.
- **Where $f'=0$.** $f=x^2$ with $x=0\pm\sigma$: the tangent rule says $\Delta f=0$, but $\langle x^2\rangle=\sigma^2$. Near a flat point the second-order term dominates.
- **Large errors.** The tangent line only works when $\Delta x$ is small compared with the scale on which $f$ curves.

## 7. Turning data into straight lines
A straight line is easy to judge by eye and to fit. Rearrange the law into
$$
\boxed{Y=mX+c}
$$
with **only measured quantities in $X$ and $Y$** and **only unknown constants in the slope $m$ and intercept $c$**.

| Law | Plot | Slope | Intercept |
|---|---|---|---|
| $N=N_0e^{-t/\tau}$ | $\ln N$ vs $t$ | $-1/\tau$ | $\ln N_0$ |
| $y=Ax^n$ | $\log y$ vs $\log x$ | $n$ | $\log A$ |
| $T=2\pi\sqrt{L/g}$ | $T^2$ vs $L$ | $4\pi^2/g$ | $0$ |

A log-log plot reveals an unknown power: the slope is the exponent. Taking the log of a quantity with units only shifts the intercept.

![[probability-fig4.png]]

> [!tip] What to draw
> Logarithmic axes, $T$ against $L$ for four pendulums ($L=0.25$, $0.50$, $1.00$, $2.00\,\mathrm{m}$). The points fall on a straight line of slope $\tfrac12$; reading the line at $L=1\,\mathrm{m}$ gives $T=2.006\,\mathrm{s}$.

> [!example] Worked problem 5: finding the power law from data
> Measured periods: $L=0.25,\ 0.50,\ 1.00,\ 2.00\,\mathrm{m}$ give $T=1.003,\ 1.419,\ 2.006,\ 2.837\,\mathrm{s}$. Find the exponent $n$ in $T=AL^n$ and the value of $g$.
>
> **Chain.** $\log T=n\log L+\log A$ → slope from the data → $A$ at $L=1\,\mathrm{m}$ → $A=2\pi/\sqrt g$.
>
> **Solve.** Slope between the end points:
> $$
> n=\frac{\log(2.837/1.003)}{\log(2.00/0.25)}=\frac{0.4516}{0.9031}=\boxed{0.500}
> $$
> At $L=1\,\mathrm{m}$, $T=A=2.006\,\mathrm{s}$, so
> $$
> g=\left(\frac{2\pi}{A}\right)^2=\boxed{9.81\,\mathrm{m/s^2}}
> $$
>
> **Check.** A least-squares fit through all four points also gives slope $0.500$ ✓. $n=\tfrac12$ matches $T\propto\sqrt L$ from dimensional analysis ✓.

## 8. Estimation
Olympiads often ask for an order of magnitude. Method: split the quantity into factors you know; round each to one significant figure; keep track of powers of ten; check with a second route if you can.

> [!example] Worked problem 6: the air in your room
> Estimate the mass of air and the number of molecules in a room of $5\times4\times3\,\mathrm{m}$.
>
> **Chain.** volume × density → mass; ideal gas $n=P/(k_BT)$ → number; second route via moles.
>
> **Solve.** $V=60\,\mathrm{m^3}$, $\rho\approx1.2\,\mathrm{kg/m^3}$:
> $$
> m\approx\boxed{70\,\mathrm{kg}}
> $$
> $$
> n=\frac{P}{k_BT}=\frac{1.0\times10^{5}}{(1.38\times10^{-23})(293)}=2.5\times10^{25}\,\mathrm{m^{-3}},\qquad N=nV\approx\boxed{1.5\times10^{27}}
> $$
>
> **Check.** Second route: $72\,\mathrm{kg}$ of air with molar mass $29\,\mathrm{g/mol}$ is $2.5\times10^{3}\,\mathrm{mol}$, times $6.0\times10^{23}$ gives $1.5\times10^{27}$ ✓. The air weighs about as much as a person — surprising but right.

> [!warning] Traps
> - $\langle X\rangle$ is $\sum xP$, not $\sum P$ (which is always $1$).
> - $\langle X^2\rangle\neq\langle X\rangle^2$; their difference is $\sigma^2$.
> - Add **variances**, not standard deviations — and only for independent quantities. Two errors from the same source (same ruler, same clock) are not independent.
> - $\langle D^2\rangle=N$ but $D_{\text{rms}}=\sqrt N$: do not forget the square root, and do not apply it twice.
> - Use one name for one thing: here $\sigma$ (standard deviation) = uncertainty = error = spread.
> - Not every distribution is a bell curve; only sums of many independent pieces are.
> - The tangent-line rule fails near $f'=0$ and for large errors.
> - In $Y=mX+c$, an unknown constant must never appear inside $X$ or $Y$.
> - Quote uncertainties to 1–2 significant figures; $9.8106\pm0.0627$ is wrong style, $9.81\pm0.06$ is right.

> [!question] Practice
> 1. A density is $p(x)=2x$ for $0\le x\le1$ (and $0$ elsewhere). Check it is normalised; find $\mu$ and $\sigma$.
> 2. One timing has $\sigma=0.10\,\mathrm{s}$. What is the uncertainty of the mean of $25$ timings?
> 3. $x=10.0\pm0.3$ and $y=9.0\pm0.4$ (independent). Find $x-y$ with its uncertainty.
> 4. A rectangle has sides $a=2.00\pm0.02\,\mathrm{m}$ and $b=3.00\pm0.03\,\mathrm{m}$. Find its area with uncertainty.
> 5. A detector averages $2.0$ counts per second. What is the probability of $0$ counts in a given second? Of exactly $2$?
> 6. A capacitor charges as $V=V_0(1-e^{-t/RC})$ with $V_0$ known. What should you plot against $t$ to get a straight line, and what is the slope?

> [!success]- Solution 1
> $$
> \int_0^12x\,dx=1\ \checkmark,\qquad\mu=\int_0^12x^2dx=\frac23,\qquad\langle x^2\rangle=\int_0^12x^3dx=\frac12
> $$
> $$
> \sigma=\sqrt{\frac12-\frac49}=\sqrt{\frac1{18}}=\boxed{0.236}
> $$

> [!success]- Solution 2
> $$
> \sigma_{\text{mean}}=\frac{0.10}{\sqrt{25}}=\boxed{0.020\,\mathrm{s}}
> $$

> [!success]- Solution 3
> $$
> x-y=1.0,\qquad\Delta=\sqrt{0.3^2+0.4^2}=0.5\quad\Rightarrow\quad\boxed{1.0\pm0.5}
> $$
> A $50\%$ error: subtracting close numbers is dangerous.

> [!success]- Solution 4
> Both relative errors are $1.0\%$:
> $$
> \frac{\Delta A}{A}=\sqrt{1.0^2+1.0^2}\,\%=1.4\%\quad\Rightarrow\quad\boxed{A=6.00\pm0.08\,\mathrm{m^2}}
> $$

> [!success]- Solution 5
> Poisson with $\lambda=2.0$:
> $$
> P(0)=e^{-2}=\boxed{0.135},\qquad P(2)=\frac{2^2e^{-2}}{2!}=\boxed{0.271}
> $$

> [!success]- Solution 6
> $1-V/V_0=e^{-t/RC}$, so
> $$
> \ln\!\left(1-\frac{V}{V_0}\right)=-\frac{t}{RC}
> $$
> Plot $\boxed{\ln(1-V/V_0)\text{ against }t}$: a straight line through the origin with slope $\boxed{-1/RC}$.

Next: [[Differentiation lesson]], [[Integration lesson]]. Formulas: [[Maths cheat sheet]].
