---
tags: [cheatsheet, probability]
---

Every formula from [[Probability lesson - Feynman chapter 6]] and [[Uncertainty and data analysis lesson]] on one page, with the worked IPhO problem in [[IPhO 2023 Problem 1 - Brownian motion]]. Derivations live in the lessons; this page is for lookup.

> [!info] Three rules that solve most problems
> 1. Independent variances add, so errors add in quadrature.
> 2. A function stretches an uncertainty by its slope: $\Delta f=\lvert f'\rvert\Delta x$.
> 3. A count of $N$ independent events has uncertainty $\sqrt N$.

## 1. Probability

| Quantity | Formula |
|---|---|
| definition | $P(A)=N_A/N$ |
| $m$ equally likely outcomes | $P=1/m$ |
| independent events | $P(A\text{ and }B)=P(A)\,P(B)$ |
| cross-section | $P_C=n\sigma/A$ |
| ways to choose $k$ of $n$ | $\binom nk=\dfrac{n!}{k!\,(n-k)!}$ |
| binomial | $P(k,n)=\binom nk p^kq^{n-k}$, $q=1-p$ |
| Poisson ($\lambda$ expected events) | $p(k)=\dfrac{\lambda^k}{k!}e^{-\lambda}$ |
| zero events in time $T$ | $P(0)=e^{-\alpha T}$ |
| normal | $p(x)=\dfrac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}$ |
| uniform on $[a,b]$ | $p=1/(b-a)$, mean $(a+b)/2$, $\sigma=(b-a)/\sqrt{12}$ |
| exponential $ae^{-ax}$ | mean $1/a$, $\sigma=1/a$ |

## 2. Averages and spread

| Quantity | Discrete | Continuous |
|---|---|---|
| normalisation | $\sum P(x)=1$ | $\int p(x)\,dx=1$ |
| chance in a range | $\sum_{\text{range}}P(x)$ | $\int_a^b p(x)\,dx$ |
| mean | $\langle X\rangle=\sum xP(x)$ | $\int x\,p(x)\,dx$ |
| mean of $f$ | $\sum f(x)P(x)$ | $\int f(x)\,p(x)\,dx$ |

$$
\begin{gathered}
\operatorname{var}X=\langle(X-\langle X\rangle)^2\rangle=\langle X^2\rangle-\langle X\rangle^2,\qquad \sigma=\sqrt{\operatorname{var}X}\\
X_{\mathrm{rms}}=\sqrt{\langle X^2\rangle},\qquad X_{\mathrm{rms}}^2=\sigma^2+\langle X\rangle^2
\end{gathered}
$$

| Rule | Formula |
|---|---|
| linearity (always) | $\langle aX+bY+c\rangle=a\langle X\rangle+b\langle Y\rangle+c$ |
| independent | $\langle XY\rangle=\langle X\rangle\langle Y\rangle$ |
| general sum | $\operatorname{var}(X\pm Y)=\operatorname{var}X+\operatorname{var}Y\pm2\,\mathrm{cov}(X,Y)$ |
| shift, scale | $\operatorname{var}(X+c)=\operatorname{var}X$, $\ \sigma_{cX}=\lvert c\rvert\sigma_X$ |
| energy split | $\langle KE\rangle=\tfrac12m\langle v\rangle^2+\tfrac12m\operatorname{var}v$ |

## 3. Counting and random walks

| Situation | Mean | $\sigma$ |
|---|---|---|
| $n$ trials, chance $p$ (indicator trick) | $np$ | $\sqrt{np(1-p)}$ |
| fair coin, $N$ tosses | $N/2$ | $\sqrt N/2$ |
| fraction of heads | $1/2$ | $1/(2\sqrt N)$ |
| Poisson count | $\lambda$ | $\sqrt\lambda$ |
| clicks in $T$ at rate $\alpha$ | $\alpha T$ | $\sqrt{\alpha T}$ |
| walk, steps $\pm1$ | $0$ | $\sqrt N$ |
| walk, any steps | $N\langle s\rangle$ | $\sqrt N\,\sigma_s$ |
| Brownian motion | $0$ | $\sqrt{2Dt}$ |
| Brownian + drift $u$ | $ut$ | MSD $=u^2t^2+2Dt$ |

Rate from a count: $\alpha=N/T$, $\Delta\alpha=\sqrt N/T=\sqrt{\alpha/T}$. Zero counts: $\alpha\in[0,c/T]$, $c=\ln(1/\varepsilon)\approx1$–$3$.

## 4. The bell curve

![[probability-cheatsheet-fig1.png]]

| Distance from mean | height vs peak | chance inside |
|---|---|---|
| $1\sigma$ | $61\%$ | $68\%$ |
| $2\sigma$ | $14\%$ | $95\%$ |
| $3\sigma$ | $1\%$ | $99.7\%$ |

Peak $=1/(\sigma\sqrt{2\pi})\approx1/(2.5\sigma)$. Full width at half height $=2.355\,\sigma$. Sum of many independent pieces → bell (central limit theorem); large-$\lambda$ Poisson → bell with $\sigma^2=\lambda$.

## 5. Uncertainty propagation

| Situation | Uncertainty |
|---|---|
| $x\pm y$ (independent) | $\sqrt{(\Delta x)^2+(\Delta y)^2}$ |
| $xy$, $x/y$ (independent) | $\dfrac{\Delta f}{f}=\sqrt{(\Delta x/x)^2+(\Delta y/y)^2}$ |
| $x+x$ | $2\Delta x$ |
| $x^n$ | $\dfrac{\Delta f}{f}=\lvert n\rvert\dfrac{\Delta x}{x}$ |
| $f(x)$ | $\lvert f'(x)\rvert\Delta x$ |
| $f(x,y)$ | $\sqrt{(\partial_xf\,\Delta x)^2+(\partial_yf\,\Delta y)^2}$ |
| sum of $N$ copies | $\sqrt N\,\Delta x$ |
| average of $N$ copies | $\Delta x/\sqrt N$ |
| unknown inside $g(\theta)=h$ | $\lvert g'(\theta)\rvert\Delta\theta=\Delta h$ |
| $x=0\pm\Delta x$ | $\Delta(x^2)\sim(\Delta x)^2$, $\ \Delta\sqrt x\sim\sqrt{\Delta x}$ |

| $f$ | $f'$ | | $f$ | $f'$ |
|---|---|---|---|---|
| $\sqrt x$ | $\dfrac{1}{2\sqrt x}$ | | $\ln x$ | $\dfrac1x$ |
| $1/x$ | $-\dfrac1{x^2}$ | | $e^{ax}$ | $ae^{ax}$ |
| $\sin x$ | $\cos x$ (radians) | | $\cos x$ | $-\sin x$ |

## 6. Straight-line plots: $Y=mX+c$

Measured quantities only in $X$, $Y$; unknowns only in $m$, $c$.

| Law | Plot | slope | intercept |
|---|---|---|---|
| $A_0e^{-t/\tau}$ | $\ln A$ vs $t$ | $-1/\tau$ | $\ln A_0$ |
| $\alpha x^n$ | $\ln y$ vs $\ln x$ | $n$ | $\ln\alpha$ |
| $2\pi\sqrt{L/g}$ | $T^2$ vs $L$ | $4\pi^2/g$ | $0$ |
| $bx+ax^2$ | $y/x$ vs $x$ | $a$ | $b$ |
| $\beta e^{-E_0/E}$ | $\ln R$ vs $1/E$ | $-E_0$ | $\ln\beta$ |

Log-log plot: a power law $t^\beta$ is a line of slope $\beta$ (decades up ÷ decades across). Units inside a log only shift the intercept.

## 7. Math used

$$
\begin{gathered}
\int_{-\infty}^{\infty}e^{-ax^2}dx=\sqrt{\frac\pi a},\qquad \int_{-\infty}^{\infty}x^2e^{-ax^2}dx=\frac{\sqrt\pi}{2a^{3/2}}\\
e^x=\lim_{n\to\infty}\left(1+\frac xn\right)^n,\qquad e^x\approx1+x,\qquad \ln(1+x)=x-\frac{x^2}{2}+O(x^3)\\
n!\approx\sqrt{2\pi n}\left(\frac ne\right)^n,\qquad \sum_{k=0}^{\infty}\frac{\lambda^k}{k!}=e^\lambda
\end{gathered}
$$

Odd integrand over symmetric limits → 0. $(\text{base}\to1)^{\text{fixed power}}\to1$, but $(\text{base}\to1)^{\text{growing power}}$ must be computed.

> [!warning] Traps
> - $\langle X^2\rangle\neq\langle X\rangle^2$; $\langle f(X)\rangle\neq f(\langle X\rangle)$.
> - Quadrature needs independence; never subtract uncertainties.
> - Sums: compare errors in absolute units. Products: compare in %.
> - $\sin$/$\cos$ derivatives need radians.
> - Tangent line needs $\Delta x\ll\lvert x\rvert$; at zero counts or $x=0$, think from the definition.
> - Round the value to the decimal place of its uncertainty; put units on every answer and axis.
> - P2 Problem 22(b) solution in the handout has its two cases swapped: for $E\ll E_0$ the error in $E_0$ dominates.

Lessons: [[Probability lesson - Feynman chapter 6]], [[Uncertainty and data analysis lesson]]. Practice: [[IPhO 2023 Problem 1 - Brownian motion]].
