---
tags: [lesson, probability, practice]
---

The olympiad toolkit for uncertainties and data, following Kevin Zhou's handout *P2: Data and Uncertainty*. It starts where [[Probability lesson - Feynman chapter 6]] ends: densities, means, variance, $\sqrt N$. Here we use them to answer the questions every experimental problem asks — how big is the error, which error matters, what line should I plot. The full worked IPhO problem is [[IPhO 2023 Problem 1 - Brownian motion]]; all formulas are in [[Probability and uncertainty cheat sheet]]. You will use this in every project: [[Project - DVD spectrometer]] (fitting lines), [[Project - CosmicWatch muon detector]] and [[Project - cloud chamber]] (counting statistics).

> [!info] The whole topic in one sentence
> An uncertainty is a standard deviation; independent uncertainties add in quadrature (their squares add), a function stretches an uncertainty by its slope, and data is analysed by turning the formula into a straight line.

## 1. Mean, variance and standard deviation

### Discrete and continuous
| | Discrete (a list of values) | Continuous (any value in a range) |
|---|---|---|
| probability | $P(x)$ for each value | $p(x)\,dx$ for a thin slice |
| total | $\sum P(x)=1$ | $\int p(x)\,dx=1$ (normalisation) |
| mean | $\langle X\rangle=\sum x\,P(x)$ | $\langle X\rangle=\int x\,p(x)\,dx$ |
| mean of anything | $\langle f(X)\rangle=\sum f(x)\,P(x)$ | $\langle f(X)\rangle=\int f(x)\,p(x)\,dx$ |

$\langle\cdot\rangle$ means "average of". The integral is the sum with infinitely thin slices. Don't mix the two sums: $\sum P(x)$ is always 1; $\sum x\,P(x)$ is the mean.

### Variance: why squares, and where the shortcut comes from
The spread should measure distance from the mean. But the plain average distance is always zero:

$$
\langle X-\langle X\rangle\rangle=\langle X\rangle-\langle X\rangle=0 ,
$$

because values above the mean cancel values below. Squares can't cancel, so the **variance** is the average squared distance from the mean. Call $\mu=\langle X\rangle$ (a fixed number) and expand:

$$
\begin{aligned}
\operatorname{var}X&=\langle(X-\mu)^2\rangle=\langle X^2\rangle-2\mu\langle X\rangle+\mu^2\\
&=\langle X^2\rangle-2\mu^2+\mu^2=\langle X^2\rangle-\langle X\rangle^2 .
\end{aligned}
$$

Constants come out of an average ($\langle2\mu X\rangle=2\mu\langle X\rangle$) and the average of a constant is itself. The **standard deviation** undoes the squared units:

$$
\boxed{\operatorname{var}X=\langle X^2\rangle-\langle X\rangle^2,\qquad \sigma_X=\sqrt{\operatorname{var}X}}
$$

$\sigma$ = typical distance from the mean = the "width" of the distribution = the uncertainty $\Delta x$ (§3). Compare the **rms** $\sqrt{\langle X^2\rangle}$, the typical distance from **zero**: $\text{rms}^2=\sigma^2+\langle X\rangle^2$, so they agree only when the mean is 0.

![[uncertainty-fig1.png]]

> [!tip] What to draw
> The train-wait density: flat at height $0.1$ per minute from 0 to 10 min. Shade the area from 2 to 5 (chance 0.3). Mark the mean at 5 and the band $\pm\sigma=\pm2.9$ min.

> [!example] Worked problem 1: waiting for a train
> Trains every 10 min, you arrive at a random time. Find the mean wait and $\sigma$.
>
> **Chain.** all waits equally likely → flat $p(x)=k$ on $[0,10]$ → normalise → mean and $\langle X^2\rangle$ integrals → var → $\sigma$.
>
> **Solve.**
> $$
> \begin{aligned}
> \int_0^{10}k\,dx&=10k=1\ \Rightarrow\ k=\tfrac{1}{10}\,\mathrm{min^{-1}}\\
> \langle X\rangle&=\int_0^{10}\frac{x}{10}\,dx=\frac{1}{10}\cdot\frac{x^2}{2}\Big|_0^{10}=5\,\mathrm{min}\\
> \langle X^2\rangle&=\int_0^{10}\frac{x^2}{10}\,dx=\frac{1}{10}\cdot\frac{x^3}{3}\Big|_0^{10}=\frac{100}{3}\,\mathrm{min^2}\\
> \sigma&=\sqrt{\tfrac{100}{3}-25}=\frac{5}{\sqrt3}=\boxed{2.9\,\mathrm{min}}
> \end{aligned}
> $$
>
> **Check.** Distances from the mean run from 0 to 5 min, so a typical one near 3 is sensible. Units: $p$ in $\mathrm{min^{-1}}$, so $p\,dx$ is a pure number ✓. General uniform $[a,b]$: $\sigma=(b-a)/\sqrt{12}$.

> [!example] Worked problem 2: average energy is not the energy of the average
> A $2\,\mathrm{kg}$ ball has speed uniform on $[0,10]\,\mathrm{m/s}$. Find $\langle KE\rangle$.
>
> **Chain.** $f(v)=\tfrac12mv^2=v^2$ (in J) → $\langle f\rangle=\int f\,p\,dv$.
>
> **Solve.**
> $$
> \langle KE\rangle=\int_0^{10}v^2\cdot\frac{1}{10}\,dv=\frac{1}{10}\cdot\frac{1000}{3}=\boxed{33.3\,\mathrm{J}}
> $$
>
> **Check.** Plugging in the mean speed gives $\tfrac12\cdot2\cdot5^2=25\,\mathrm{J}$ — wrong. The gap $33.3-25=8.3$ is exactly $\tfrac12m\operatorname{var}v$: the energy of the random part of the motion. In a gas this random part is what temperature measures.

> [!warning] Traps
> - $\langle X^2\rangle\neq\langle X\rangle^2$. The gap is the variance.
> - $\langle f(X)\rangle\neq f(\langle X\rangle)$ unless $f$ is a straight line.
> - $p(x)$ alone is not a probability and can exceed 1 (a width-0.1 distribution has height 10). Only $p(x)\,dx$ is a probability.

## 2. The normal distribution (Problem 4)

Take $p(x)=k\,e^{-ax^2}$ with $a>0$, and the known integral $\int_{-\infty}^{\infty}e^{-u^2}du=\sqrt\pi$. Big $a$ = narrow bell.

**Normalise.** Substitute $u=\sqrt a\,x$, so $dx=du/\sqrt a$ and the limits stay $\pm\infty$:

$$
\int_{-\infty}^{\infty}k\,e^{-ax^2}dx=\frac{k}{\sqrt a}\sqrt\pi=1\quad\Rightarrow\quad k=\sqrt{\frac a\pi}.
$$

**Mean.** $x\,e^{-ax^2}$ is odd (the value at $-x$ is minus the value at $x$), so $\langle X\rangle=0$.

**Variance.** Same substitution, $x^2=u^2/a$:

$$
\langle X^2\rangle=\frac{1}{a\sqrt\pi}\int_{-\infty}^{\infty}u^2e^{-u^2}du .
$$

Integrate by parts with $f=u$, $g'=u\,e^{-u^2}$, so $f'=1$, $g=-\tfrac12e^{-u^2}$ (check: $g'=u\,e^{-u^2}$). The boundary term $\big[-\tfrac12ue^{-u^2}\big]_{-\infty}^{\infty}=0$ because the exponential dies faster than $u$ grows:

$$
\int_{-\infty}^{\infty}u^2e^{-u^2}du=0+\frac12\int_{-\infty}^{\infty}e^{-u^2}du=\frac{\sqrt\pi}{2}
\quad\Rightarrow\quad
\boxed{\sigma=\frac{1}{\sqrt{2a}}}
$$

Writing $a=1/(2\sigma^2)$ gives the standard form $p(x)=\dfrac{1}{\sigma\sqrt{2\pi}}e^{-x^2/2\sigma^2}$, peak height $\approx\dfrac{1}{2.5\sigma}$. Shifting by $b$ ($e^{-a(x-b)^2}$) moves the mean to $b$ and leaves $\sigma$ alone.

## 3. Uncertainty = standard deviation; adding errors

A measurement $x\pm\Delta x$ means: the true value has a distribution whose $\sigma$ is $\Delta x$ (Idea 2). So $\operatorname{var}x=(\Delta x)^2$.

### Why independent variances add (Problem 5)
With $\mu_X$, $\mu_Y$ the means,

$$
\operatorname{var}(X+Y)=\operatorname{var}X+\operatorname{var}Y+2\big(\langle XY\rangle-\mu_X\mu_Y\big).
$$

For independent quantities $\langle XY\rangle=\langle X\rangle\langle Y\rangle$, so the last term is zero. This is the random-walk cancellation again. Therefore

$$
\boxed{\Delta(x\pm y)=\sqrt{(\Delta x)^2+(\Delta y)^2}}\qquad\text{(addition in quadrature)}
$$

| Combination | Uncertainty | Why |
|---|---|---|
| $x+y$, $x-y$ (independent) | $\sqrt{(\Delta x)^2+(\Delta y)^2}$ | errors partly cancel; a minus sign changes nothing |
| $x+x$ | $2\Delta x$ | the same error twice never cancels |
| $cx$ | $\lvert c\rvert\Delta x$ | every deviation is scaled |
| sum of $N$ independent copies | $\sqrt N\,\Delta x$ | random walk |
| **average** of $N$ independent copies | $\Delta x/\sqrt N$ | repeating helps (Problem 7) |

**See it.** $x=10\pm3$, $y=20\pm4$. The four sign combinations give total errors $+7,+1,-1,-7$; their rms is $\sqrt{(49+1+1+49)/4}=5=\sqrt{3^2+4^2}$, not $7$.

> [!example] Worked problem 3: three ways to measure (F=ma 2016, Example 2)
> Alice measures a length once ($\pm2$ mm). Bob adds two pieces, each $\pm2$ mm. Christina adds two pieces, each $\pm1$ mm. Rank them.
>
> **Chain.** sums of independent measurements → quadrature.
>
> **Solve.**
> $$
> \begin{aligned}
> \text{Alice: }&2\,\mathrm{mm}\\
> \text{Bob: }&\sqrt{2^2+2^2}=2.8\,\mathrm{mm}\\
> \text{Christina: }&\sqrt{1^2+1^2}=1.4\,\mathrm{mm}
> \end{aligned}
> $$
> $\boxed{\text{Christina}<\text{Alice}<\text{Bob}}$
>
> **Check.** Quadrature always lies between the largest single error and the straight sum: $2\le2.8\le4$.

> [!warning] Traps
> - Uncertainties never subtract: $\Delta(x-y)$ is the same as $\Delta(x+y)$.
> - Quadrature needs independence. The same measurement used twice adds directly.
> - Adding $\sigma$'s instead of variances overestimates the error.

## 4. Functions of a measurement: the tangent line (Idea 3)

Near the measured value, any smooth function looks like its tangent line (the first two Taylor terms):

$$
f(x')\approx f(x)+(x'-x)\,f'(x).
$$

Every deviation of $x$ is multiplied by the slope, so the distribution of $f$ is the distribution of $x$ shifted to $f(x)$ and stretched by $\lvert f'(x)\rvert$:

$$
\boxed{\Delta f=\lvert f'(x)\rvert\,\Delta x}
$$

![[uncertainty-fig2.png]]

> [!tip] What to draw
> The curve $x^2$ near $x=3$ with its dashed tangent of slope 6. A vertical band $3.0\pm0.1$ on the $x$-axis maps through the tangent to a horizontal band $9.0\pm0.6$ on the $f$-axis.

| $f(x)$ | $\Delta f$ | relative form |
|---|---|---|
| $x^n$ | $\lvert n\rvert x^{n-1}\Delta x$ | $\Delta f/f=\lvert n\rvert\,\Delta x/x$ |
| $\sqrt x$ | $\Delta x/(2\sqrt x)$ | half the % error |
| $1/x$ | $\Delta x/x^2$ | same % error |
| $\ln x$ | $\Delta x/x$ | |
| $e^x$ | $e^x\Delta x$ | |
| $\sin\theta$ | $\lvert\cos\theta\rvert\Delta\theta$ | $\theta$ in **radians** |

> [!example] Worked problem 4: uncertainty of $1/x$
> $x=2.0\pm0.1$. Find $1/x$ with its uncertainty.
>
> **Chain.** $f=1/x$ → $f'=-1/x^2$ → $\Delta f=\lvert f'\rvert\Delta x$.
>
> **Solve.**
> $$
> \Delta f=\frac{0.1}{2.0^2}=0.025\quad\Rightarrow\quad \boxed{0.500\pm0.025}
> $$
>
> **Check.** Brute force: $1/2.1=0.476$, $1/1.9=0.526$, about $\pm0.025$ ✓. The absolute value is needed because the slope is negative.

## 5. When the tangent line fails (Problem 9)

The tangent line needs $\Delta x\ll\lvert x\rvert$. At $x=0\pm\Delta x$:

- $x^2$: slope $2x=0$, so the formula claims **zero** error — but $x^2$ clearly varies up to about $(\Delta x)^2$.
- $\sqrt x$: slope $1/(2\sqrt x)=\infty$, so the formula claims **infinite** error.

The only scale left is $\Delta x$, so dimensional analysis gives the sensible answers:

$$
\Delta(x^2)\sim(\Delta x)^2,\qquad \Delta(\sqrt x)\sim\sqrt{\Delta x}.
$$

(Exact for a Gaussian $x$: $\sigma_{x^2}=\sqrt2(\Delta x)^2$ — the guess is off only by 1.4.)

![[uncertainty-fig3.png]]

> [!tip] What to draw
> A histogram of $x^2$ when $x$ is a bell curve $0\pm0.1$: half of all values pile up in the first bin next to 0, then a long tail to the right, nothing below 0. Both halves of the bell fold onto the same side.

Here "value ± error" is a poor description, because the distribution is folded and one-sided, not a shifted, stretched bell. Professionals use **Monte Carlo**: draw many random inputs, compute the output for each, look at the spread. In an olympiad, just give the dimensional estimate.

## 6. Products and quotients (Problem 10)

Write $xy=\exp(\ln x+\ln y)$. Each log has $\Delta(\ln x)=\Delta x/x$; the logs are independent, so they add in quadrature; $\exp$ has slope $e^S=xy$. So

$$
\boxed{\frac{\Delta(xy)}{xy}=\frac{\Delta(x/y)}{x/y}=\sqrt{\left(\frac{\Delta x}{x}\right)^2+\left(\frac{\Delta y}{y}\right)^2}}
$$

**For sums, absolute errors add in quadrature; for products and quotients, relative (%) errors add in quadrature.**

**Trap (Problem 10b).** Putting $y=x$ gives $\Delta(x^2)=\sqrt2\,x\Delta x$ — **wrong**. $x\cdot x$ is the same measurement twice, not independent. The tangent line gives the correct $2x\Delta x$. Check: $x=10\pm1$ gives $x^2$ from 81 to 121, i.e. $\pm20=2x\Delta x$.

> [!example] Worked problem 5: area and perimeter (F=ma 2022 B21, Example 3)
> Width $w=1\,\mathrm{cm}\pm1\%$ (calipers), length $L=100\,\mathrm{cm}\pm0.1\%$ (tape). Relative uncertainty of the area and of the perimeter?
>
> **Chain.** area = product → compare %; perimeter = sum → compare cm.
>
> **Solve.**
> $$
> \begin{aligned}
> \frac{\Delta A}{A}&=\sqrt{(1\%)^2+(0.1\%)^2}\approx\boxed{1\%}\\
> \Delta P&=\sqrt{(2\cdot0.01)^2+(2\cdot0.1)^2}\,\mathrm{cm}=0.20\,\mathrm{cm},\qquad \frac{\Delta P}{P}=\frac{0.20}{202}\approx\boxed{0.1\%}
> \end{aligned}
> $$
>
> **Check.** The "worse" measurement flips: in % Alice is worse, in cm Bob is worse. In quadrature the biggest term dominates — if one term is 3 times another, the smaller one changes the answer by only 5%.

## 7. Unknown trapped inside a function (Problem 11)

Projectile: $v=5\pm0.1\,\mathrm{m/s}$, $g=9.81\pm0.01\,\mathrm{m/s^2}$, range $d=1.5\pm0.02\,\mathrm{m}$, $\theta<45^\circ$. Find $\theta$.

**Method.** Write (function of the unknown) = (measured stuff). Both sides are the same number, so they have the same uncertainty. Find the uncertainty of the measured side, apply the tangent line to the other side, set them equal.

> [!example] Worked problem 6: launch angle with uncertainty
> **Chain.** $d=v^2\sin2\theta/g$ → $\sin2\theta=gd/v^2$ → $\Delta(\text{RHS})$ by % in quadrature → $\Delta(\text{LHS})=2\cos2\theta\,\Delta\theta$.
>
> **Solve.**
> $$
> \begin{aligned}
> \sin2\theta&=\frac{9.81\cdot1.5}{25}=0.5886\ \Rightarrow\ \theta=\tfrac12\arcsin(0.5886)=18.03^\circ\\
> \frac{\Delta(\text{RHS})}{\text{RHS}}&=\sqrt{(1.33\%)^2+(0.10\%)^2+(2\cdot2\%)^2}=4.22\%\ \Rightarrow\ \Delta(\text{RHS})=0.0248\\
> 2\cos(36.06^\circ)\,\Delta\theta&=0.0248\ \Rightarrow\ \Delta\theta=\frac{0.0248}{1.617}=0.0153\,\mathrm{rad}=0.88^\circ
> \end{aligned}
> $$
> $$
> \boxed{\theta=18.0^\circ\pm0.9^\circ}
> $$
>
> **Check.** Nudge only $v$ (it dominates): $v=4.9$ gives $\theta=18.90^\circ$, a shift of $0.87^\circ$ ✓. $v^2$ counts $v$'s 2% twice (same measurement), giving 4%. $g$ is negligible.

> [!warning] Traps
> - Derivatives of $\sin$ and $\cos$ need radians. Convert $\Delta\theta$ to degrees at the end ($1\,\mathrm{rad}=57.3^\circ$).
> - $\arcsin$ has a second solution $180^\circ-\phi$; read the conditions ($\theta<45^\circ$).
> - Round the value to the decimal place of the uncertainty: $18.0\pm0.9$, not $18.03\pm0.9$.

## 8. Counting statistics (Example 4, Problem 18)

### Coin counts (Example 4)
1000 fair tosses: $X=\sum X_i$ with $X_i\in\{0,1\}$, $\operatorname{var}X_i=\tfrac12-\tfrac14=\tfrac14$. Variances add:

$$
\langle X\rangle=500,\qquad \sigma=\sqrt{1000/4}=16 .
$$

520 heads ($1.3\sigma$) is ordinary; 550 ($3.2\sigma$) is suspicious. General $p$: $\sigma=\sqrt{1000\,p(1-p)}$.

### Geiger counter (Problem 18a)
Chance of a click in a tiny interval $dt$ is $\alpha\,dt$; total time $T$. Split $T$ into $T/dt$ slices; each is a very unfair coin with $p=\alpha\,dt$ (two clicks in one slice: negligible). Here the sum is over **pieces of time**, not over values — and as $dt\to0$ it is the integral $\int_0^T\alpha\,dt$.

$$
\langle X\rangle=\sum\alpha\,dt=\alpha T,\qquad \operatorname{var}X_i=\alpha\,dt-(\alpha\,dt)^2\simeq\alpha\,dt
$$

($p^2\ll p$ for tiny $p$). Variances add:

$$
\boxed{\langle X\rangle=\alpha T,\qquad \sigma_X=\sqrt{\alpha T},\qquad \frac{\sigma_X}{\langle X\rangle}=\frac{1}{\sqrt{\alpha T}}}
$$

**Square-root-of-count rule:** a count of $N$ events has uncertainty $\sqrt N$.

> [!example] Worked problem 7: activity from 197 clicks (Problem 18b)
> 197 clicks in $T=5\,\mathrm{min}=300\,\mathrm{s}$. Find $\alpha$ with uncertainty.
>
> **Chain.** best guess $\alpha T\approx197$ → count error $\sqrt{197}$ → divide by the exact $T$.
>
> **Solve.**
> $$
> \alpha=\frac{197}{300}=0.66\,\mathrm{s^{-1}},\qquad \Delta\alpha=\frac{\sqrt{197}}{300}=\frac{14}{300}=\sqrt{\frac{\alpha}{T}}=0.047\,\mathrm{s^{-1}}
> $$
> $$
> \boxed{\alpha=0.66\pm0.05\,\mathrm{s^{-1}}}
> $$
>
> **Check.** $\Delta\alpha=\sqrt{\alpha/T}\propto1/\sqrt T$: listen 4 times longer and the error halves. The *count's* error $\sqrt{\alpha T}$ grows, but the count grows faster, so the *rate* gets more precise — each moment of listening is another trial.

## 9. Zero counts (Problem 18c)

0 clicks in 5 min. The formulas give $\alpha=0\pm0$ — "perfectly sure", which is absurd (a nanosecond of silence would "prove" the same). The $\sqrt N$ rule breaks at $N=0$, exactly like the tangent line at $x=0$ (§5). Go back to the meaning: **the uncertainty is the range of parameter values compatible with the data.**

**Stage 1: chance of the data for a given $\alpha$.** No click in one slice: $1-\alpha\,dt$. No click in all $n=T/dt$ independent slices — multiply:

$$
P(0\mid\alpha)=\lim_{n\to\infty}\left(1-\frac{\alpha T}{n}\right)^n=e^{-\alpha T},
$$

using $e^x=\lim_{n\to\infty}(1+x/n)^n$ (compound interest; or take $\ln$ and use $\ln(1-u)\approx-u$, the $u^2$ terms vanish as $n\to\infty$).

**Stage 2: decide.** Keep $\alpha$ if the observed silence is not too unlikely: $P(0\mid\alpha)\ge\varepsilon$ for a chosen threshold $\varepsilon$.

**Stage 3: solve.** $\ln$ is increasing; multiplying by $-1$ flips the inequality:

$$
e^{-\alpha T}\ge\varepsilon\ \Rightarrow\ \alpha T\le\ln\frac1\varepsilon\ \Rightarrow\ \boxed{\alpha\in\left[0,\ \frac{c}{T}\right],\quad c=\ln\frac1\varepsilon\sim1}
$$

| $\varepsilon$ | $c$ |
|---|---|
| $0.37$ | 1 |
| $0.05$ | 3.0 |
| $0.01$ | 4.6 |

The bound falls like $1/T$ — faster than the $1/\sqrt T$ of §8.

## 10. The Poisson distribution and its bell limit (Problem 19)

### Exactly $k$ clicks
With $\lambda=\alpha T$ expected clicks and $N=T/dt$ slices, this is binomial with $p=\lambda/N$:

$$
p(X=k)=\binom Nk\left(\frac\lambda N\right)^k\left(1-\frac\lambda N\right)^{N-k}.
$$

As $N\to\infty$ with $k$ fixed: $\binom Nk\to N^k/k!$ (each factor $1-j/N\to1$); $(1-\lambda/N)^{-k}\to1$ (base → 1, **fixed** power); $(1-\lambda/N)^N\to e^{-\lambda}$ (base → 1, **growing** power — must be computed). So

$$
\boxed{p(X=k)=\frac{\lambda^k}{k!}e^{-\lambda}}\qquad\text{(Poisson)}
$$

Checks: $k=0$ gives $e^{-\lambda}$ (§9). $\sum_k\lambda^k/k!=e^\lambda$, so the total is 1. Mean $=\lambda$, variance $=\lambda$ (Problem 18).

### Large $\lambda$: it becomes a bell
Use Stirling $k!\approx\sqrt{2\pi k}\,k^ke^{-k}$ and write $k=\lambda(1+\delta)$, where typical $\delta\sim\sigma/\lambda=1/\sqrt\lambda\ll1$. Dropping $\sqrt{1+\delta}\approx1$ (not raised to a big power):

$$
p\approx\frac{1}{\sqrt{2\pi\lambda}}\,e^{\lambda\delta}\,(1+\delta)^{-\lambda(1+\delta)} .
$$

The last factor has a huge power, so take its log and expand $\ln(1+\delta)=\delta-\tfrac{\delta^2}{2}+O(\delta^3)$:

$$
\lambda(1+\delta)\ln(1+\delta)=\lambda\delta+\frac{\lambda\delta^2}{2}+O(\lambda\delta^3).
$$

Sizes: $\lambda\delta\sim\sqrt\lambda$ (cancels with $e^{\lambda\delta}$), $\lambda\delta^2\sim1$ (**keep** — it is the bell), $\lambda\delta^3\sim1/\sqrt\lambda\to0$ (drop). With $\lambda\delta^2=(k-\lambda)^2/\lambda$:

$$
\boxed{p(X=k)\approx\frac{1}{\sqrt{2\pi\lambda}}\,e^{-(k-\lambda)^2/2\lambda}}
$$

— a normal distribution with mean $\lambda$ and $\sigma^2=\lambda$: the central limit theorem at work.

![[uncertainty-fig5.png]]

> [!tip] What to draw
> Left: Poisson bars for $\lambda=2$ with the bell of the same mean and $\sigma$ — lopsided, wall at 0, long right tail; the bell wrongly puts probability at $k=-1$. Right: $\lambda=25$, bars and bell almost identical.

**Check ($\lambda=100$, $k=110$):** exact Poisson $0.02342$, bell $0.02420$ — about 3% off, shrinking as $\lambda$ grows.

## 11. Straight-line plots (Idea 5, Examples 5–6, Problems 21–22)

Rearrange the law into

$$
Y=m\,X+c ,
$$

where $X$ and $Y$ contain **only measured quantities** and the slope $m$ and intercept $c$ contain **only unknowns**. A ruler line through all points averages the noise; a point off the line or a systematic curve shows up at once.

| Law | Plot $Y$ against $X$ | slope | intercept |
|---|---|---|---|
| $A=A_0e^{-t/\tau}$ | $\ln A$ vs $t$ | $-1/\tau$ | $\ln A_0$ |
| $y=\alpha x^n$ | $\ln y$ vs $\ln x$ | $n$ | $\ln\alpha$ |
| $T=2\pi\sqrt{L/g}$ | $T^2$ vs $L$ | $4\pi^2/g$ | 0 |
| $y=bx+ax^2$ | $y/x$ vs $x$ | $a$ | $b$ |
| $R=\beta e^{-E_0/E}$ | $\ln R$ vs $1/E$ | $-E_0$ | $\ln\beta$ |

![[uncertainty-fig4.png]]

> [!tip] What to draw
> Left: decay data $A$ against $t$, a curve. Right: $\ln A$ against $t$, a straight line with slope $-0.2\,\mathrm{s^{-1}}$ and intercept $4.61$.

> [!example] Worked problem 8: decay constants from a line (Example 5)
> Data: $t=0,5,10,15,20\,\mathrm{s}$; $A=100,36.8,13.5,4.98,1.83$. Find $A_0$ and $\tau$.
>
> **Chain.** $\ln A=\ln A_0-t/\tau$ → plot $\ln A$ vs $t$ → read slope and intercept.
>
> **Solve.**
> $$
> \text{slope}=\frac{0.61-4.61}{20-0}=-0.2\,\mathrm{s^{-1}}\Rightarrow\tau=\boxed{5\,\mathrm{s}},\qquad A_0=e^{4.61}=\boxed{100}
> $$
>
> **Check.** Equal time steps give a constant ratio $36.8/100=13.5/36.8=0.368=e^{-1}$, the signature of an exponential. Take the slope from two far-apart points **on your drawn line**, not two data points.

**Logs of units.** You can only take the log of a pure number. Plotting $\ln A$ really means $\ln(A/1\,\mathrm{Bq})$. Changing units of $A$ shifts the intercept, never the slope; $A_0=e^{\text{intercept}}$ comes out in the units you plotted. Label axes like $\ln(R/\mathrm{Hz})$ and put units on every answer — missing units cost marks, the log technicality does not.

> [!example] Worked problem 9: which error dominates? (Problem 22b)
> $R=\beta e^{-E_0/E}$, with $\beta$ and $E_0$ each $\pm1\%$. Which matters at small and large $E$?
>
> **Chain.** $\ln R=\ln\beta-E_0/E$ → $\Delta R/R=\Delta(\ln R)$ → contribution of each.
>
> **Solve.**
> $$
> \begin{aligned}
> \text{from }\beta:&\quad \frac{\Delta\beta}{\beta}=1\%\ \text{(always)}\\
> \text{from }E_0:&\quad \frac{\Delta E_0}{E}=\frac{E_0}{E}\times1\%
> \end{aligned}
> $$
> $\boxed{E\ll E_0:\ E_0\text{ dominates};\quad E\gg E_0:\ \beta\text{ dominates};\quad \text{crossover }E\sim E_0}$
>
> **Check.** Numbers ($E_0=1$, raise it by 1%): at $E=0.1$, $R$ changes by 9.5%; at $E=10$, by 0.1%. At large $E$, $e^{-E_0/E}\approx1-E_0/E$, so $E_0$ only enters a small correction.

> [!warning] Traps
> - The handout's printed solution to Problem 22(b) has the two cases **swapped** and writes $(1-E/E_0)$; the correct expansion is $e^{-E_0/E}\approx1-E_0/E$, valid for $E\gg E_0$.
> - A measured quantity left inside the "intercept" (e.g. plotting $y$ vs $x^2$ for $y=bx+ax^2$) breaks the line. Rearrange until slope and intercept are pure constants.
> - Symbols: $\ll$ means smaller by a big factor (10 or more), $\sim$ means "same size, ignoring factors like 2 or $\pi$".

## 12. Estimation (Example 7)

Get the answer within a factor of 10: split into known pieces, round hard ($g=10$, $\pi=3$), track powers of 10, check by a second route. Don't add fudge factors to hit an answer you already know.

> [!example] Worked problem 10: circumference of the Earth
> **Chain.** three independent routes → compare.
>
> **Solve.**
> $$
> \begin{aligned}
> \text{time zones: }&\ \text{USA }3000\,\text{miles}=3\,\mathrm{h}=\tfrac18\text{ turn}\ \Rightarrow\ 24\,000\,\text{miles}\approx38\,000\,\mathrm{km}\\
> \text{light: }&\ \text{about 7.5 trips per second}\ \Rightarrow\ \frac{3\times10^8\,\mathrm{m}}{7.5}=4\times10^{7}\,\mathrm{m}\\
> \text{metre: }&\ \text{pole to equator}=10\,000\,\mathrm{km}\ \Rightarrow\ 4\times10\,000\,\mathrm{km}
> \end{aligned}
> $$
> $\boxed{\approx4\times10^{4}\,\mathrm{km}}$
>
> **Check.** True value 40 075 km; all routes agree within 5%.

| Worth knowing | Value |
|---|---|
| Earth radius | $6.4\times10^{6}\,\mathrm{m}$ |
| one year | $\approx\pi\times10^{7}\,\mathrm{s}$ |
| atmospheric pressure | $10^{5}\,\mathrm{Pa}$ |
| density of water, of air | $10^{3}$, $\approx1\,\mathrm{kg/m^3}$ |
| room temperature | $300\,\mathrm{K}$ |
| atom size | $10^{-10}\,\mathrm{m}$ |

> [!question] Practice
> 1. $X=1,2,3$ equally likely. Find $\langle X\rangle$ and $\sigma$.
> 2. $X$ uniform on $[0,2]$. Find $p(x)$, $\langle X\rangle$, $\sigma$.
> 3. You time a swing 5 times, each $\pm0.2\,\mathrm{s}$, and average. Uncertainty of the average?
> 4. $x=5\pm0.3$, $y=2\pm0.4$, independent. Find $x-y$.
> 5. $x=4.0\pm0.2$. Find $\sqrt x$ with uncertainty.
> 6. Sphere radius $r=2.00\pm0.02\,\mathrm{cm}$. Volume with uncertainty?
> 7. $x$ has 5% error, $y$ has 12%. Error of $x/y$?
> 8. A detector hears no clicks in 10 min. Upper bound on $\alpha$ with $\varepsilon=0.05$?
> 9. For $y=\alpha x^n$, what do you plot to find $n$ and $\alpha$?

> [!success]- Solution 1
> $\langle X\rangle=2$, $\langle X^2\rangle=14/3$, $\operatorname{var}=14/3-4=2/3$, $\sigma=\boxed{0.82}$.

> [!success]- Solution 2
> $p=\tfrac12$ on $[0,2]$; $\langle X\rangle=1$; $\langle X^2\rangle=\int_0^2\tfrac{x^2}{2}dx=\tfrac43$; $\sigma=\sqrt{1/3}=\boxed{0.58}$ (check: $(b-a)/\sqrt{12}=2/\sqrt{12}$ ✓).

> [!success]- Solution 3
> $0.2/\sqrt5=\boxed{0.09\,\mathrm{s}}$.

> [!success]- Solution 4
> $\sqrt{0.3^2+0.4^2}=0.5$: $\boxed{3.0\pm0.5}$.

> [!success]- Solution 5
> $\Delta=\dfrac{0.2}{2\sqrt4}=0.05$: $\boxed{2.00\pm0.05}$. Check: $\sqrt{3.8}=1.95$, $\sqrt{4.2}=2.05$ ✓.

> [!success]- Solution 6
> $V=\tfrac43\pi(2.00)^3=33.5\,\mathrm{cm^3}$; 1% in $r$ is 3% in $r^3$: $\boxed{33.5\pm1.0\,\mathrm{cm^3}}$.

> [!success]- Solution 7
> $\sqrt{5^2+12^2}\%=\boxed{13\%}$.

> [!success]- Solution 8
> $\alpha\le\dfrac{\ln20}{600\,\mathrm{s}}=\dfrac{3.0}{600}=\boxed{5\times10^{-3}\,\mathrm{s^{-1}}}$.

> [!success]- Solution 9
> $\ln y=n\ln x+\ln\alpha$: plot $\ln y$ against $\ln x$; slope $=n$, intercept $=\ln\alpha$, so $\boxed{\alpha=e^{\text{intercept}}}$.

Practice: [[IPhO 2023 Problem 1 - Brownian motion]]. Foundations: [[Probability lesson - Feynman chapter 6]]. Formulas: [[Probability and uncertainty cheat sheet]].
