---
tags: [cheatsheet, math]
---

All the maths results from [[Differentiation lesson]], [[Integration lesson]], [[Vector calculus lesson]] and [[Probability and uncertainty lesson]] on one page. Each line is derived in its lesson; this page is for quick lookup before a problem or an exam.

## 1. Differentiation

$$
f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}
$$

| $f(x)$ | $f'(x)$ | $f(x)$ | $f'(x)$ |
|---|---|---|---|
| $x^n$ | $nx^{n-1}$ | $\sinh x$ | $\cosh x$ |
| $\sin x$ | $\cos x$ | $\cosh x$ | $\sinh x$ |
| $\cos x$ | $-\sin x$ | $\tanh x$ | $1/\cosh^2x$ |
| $\tan x$ | $1/\cos^2x$ | $\arcsin x$ | $1/\sqrt{1-x^2}$ |
| $e^{ax}$ | $ae^{ax}$ | $\arccos x$ | $-1/\sqrt{1-x^2}$ |
| $a^x$ | $a^x\ln a$ | $\arctan x$ | $1/(1+x^2)$ |
| $\ln x$ | $1/x$ | $\operatorname{arsinh}x$ | $1/\sqrt{x^2+1}$ |

| Rule | Formula |
|---|---|
| product | $(uv)'=u'v+uv'$ |
| quotient | $(u/v)'=(u'v-uv')/v^2$ |
| chain | $\dfrac{dy}{dx}=\dfrac{dy}{du}\dfrac{du}{dx}$ |
| inverse | $\dfrac{dy}{dx}=1\big/\dfrac{dx}{dy}$ |
| implicit | differentiate both sides; each $y$-term gets $dy/dx$ |
| parametric | $\dfrac{dy}{dx}=\dfrac{\dot y}{\dot x}$, $\ \dfrac{d^2y}{dx^2}=\dfrac{\frac{d}{dt}(dy/dx)}{\dot x}$ (not $\ddot y/\ddot x$) |
| small change | $\Delta f\approx f'(x)\,\Delta x$ |

| Stationary point $f'(x_0)=0$ | Result |
|---|---|
| $f''(x_0)>0$ | minimum |
| $f''(x_0)<0$ | maximum |
| $f''(x_0)=0$ | check sign of $f'$ on both sides |

Equilibrium and small oscillations: $U'(x_0)=0$, stable if $U''(x_0)>0$, and
$$
\omega=\sqrt{U''(x_0)/m}\qquad(\text{angle: }\omega=\sqrt{U''(\theta_0)/I})
$$
Lagrange multipliers (extremum of $f$ on $g=c$): $\nabla f=\lambda\nabla g$.

## 2. Integration

$$
\int_a^bf\,dx=F(b)-F(a),\qquad F'=f
$$

| $f(x)$ | $\int f\,dx$ | $f(x)$ | $\int f\,dx$ |
|---|---|---|---|
| $x^n$ ($n\neq-1$) | $\dfrac{x^{n+1}}{n+1}$ | $\sinh x$ | $\cosh x$ |
| $1/x$ | $\ln\lvert x\rvert$ | $\cosh x$ | $\sinh x$ |
| $e^{ax}$ | $e^{ax}/a$ | $1/(1+x^2)$ | $\arctan x$ |
| $\sin ax$ | $-\cos(ax)/a$ | $1/\sqrt{1-x^2}$ | $\arcsin x$ |
| $\cos ax$ | $\sin(ax)/a$ | $1/\sqrt{x^2+1}$ | $\operatorname{arsinh}x$ |
| $1/\cos^2x$ | $\tan x$ | $1/(1-x^2)$ | $\operatorname{artanh}x$ |

| Technique | Use when | Key step |
|---|---|---|
| symmetry | limits $-a$ to $a$ | odd → $0$; even → $2\int_0^a$ |
| identities | $\sin^2$, $\cos^2$ | $\sin^2x=\tfrac12(1-\cos2x)$; average over a period $=\tfrac12$ |
| substitution | inside function × its derivative | $u=g(x)$, $du=g'dx$, **change the limits** |
| trig substitution | $\sqrt{a^2-x^2}$, $a^2+x^2$, $\sqrt{x^2-a^2}$ | $x=a\sin\theta$, $a\tan\theta$, $a\cosh t$ |
| by parts | product of two kinds | $\int u\,dv=uv-\int v\,du$; $u$ by LIATE |
| partial fractions | polynomial ÷ polynomial | factor bottom; identity holds for all $x$ |

Useful definite integrals:
$$
\int_0^\infty x^ne^{-ax}dx=\frac{n!}{a^{n+1}},\qquad\int_{-\infty}^{\infty}e^{-x^2}dx=\sqrt\pi,\qquad\int_0^a\sqrt{a^2-x^2}\,dx=\frac{\pi a^2}{4}
$$

Slicing: $M=\int dm$, $x_{\text{cm}}=\frac1M\int x\,dm$, $I=\int r^2dm$, $W=\int F\,dx$.

| Body | Moment of inertia |
|---|---|
| rod about end | $ML^2/3$ |
| rod about centre | $ML^2/12$ |
| ring about axis | $MR^2$ |
| disk about axis | $MR^2/2$ |

Revolution about the $x$-axis:
$$
V=\pi\int y^2dx,\qquad s=\int\sqrt{1+y'^2}\,dx,\qquad S=2\pi\int y\sqrt{1+y'^2}\,dx
$$

## 3. Vector calculus

| Operation | Acts on → gives | Formula |
|---|---|---|
| gradient $\nabla f$ | scalar → vector | $(\partial_xf,\ \partial_yf,\ \partial_zf)$ |
| divergence $\nabla\cdot\vec F$ | vector → scalar | $\partial_xF_x+\partial_yF_y+\partial_zF_z$ |
| curl $\nabla\times\vec F$ | vector → vector | $(\partial_yF_z-\partial_zF_y,\ \partial_zF_x-\partial_xF_z,\ \partial_xF_y-\partial_yF_x)$ |
| Laplacian $\nabla^2f$ | scalar → scalar | $\partial_x^2f+\partial_y^2f+\partial_z^2f$ |

$$
\begin{gathered}
df=\nabla f\cdot d\vec r,\qquad\vec F=-\nabla U,\qquad\vec E=-\nabla V\\
\oint_S\vec F\cdot d\vec A=\int_V\nabla\cdot\vec F\,dV,\qquad\oint_C\vec F\cdot d\vec l=\int_S(\nabla\times\vec F)\cdot d\vec A\\
\nabla\times\nabla f=\vec0,\qquad\nabla\cdot(\nabla\times\vec F)=0,\qquad\nabla\times(\nabla\times\vec F)=\nabla(\nabla\cdot\vec F)-\nabla^2\vec F
\end{gathered}
$$
Radial shortcuts (for $f(r)$ and $F(r)\hat r$ only):
$$
\nabla f=f'(r)\hat r,\qquad\nabla\cdot(F\hat r)=\frac{1}{r^2}\frac{d}{dr}(r^2F),\qquad\nabla^2f=\frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{df}{dr}\right)
$$
Maxwell at a point: $\nabla\cdot\vec E=\rho/\varepsilon_0$, $\nabla\cdot\vec B=0$, $\nabla\times\vec E=-\partial_t\vec B$, $\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\partial_t\vec E$ (see [[11 Maxwell's equations]]).

## 4. Probability and uncertainty

$$
\begin{gathered}
\langle X\rangle=\sum xP(x)=\int x\,p(x)\,dx,\qquad\sigma^2=\langle X^2\rangle-\langle X\rangle^2\\
\sigma_{X\pm Y}^2=\sigma_X^2+\sigma_Y^2\ \text{(independent)},\qquad\sigma_{\text{mean}}=\frac{\sigma}{\sqrt N},\qquad D_{\text{rms}}=\sqrt N
\end{gathered}
$$

| Distribution | $P$ or $p$ | Mean | Variance |
|---|---|---|---|
| binomial | $\binom nkp^kq^{n-k}$ | $np$ | $npq$ |
| Poisson | $\lambda^ke^{-\lambda}/k!$ | $\lambda$ | $\lambda$ |
| uniform on $[0,T]$ | $1/T$ | $T/2$ | $T^2/12$ |
| exponential | $e^{-t/\tau}/\tau$ | $\tau$ | $\tau^2$ |
| Gaussian | $\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}$ | $\mu$ | $\sigma^2$ |

Gaussian: $68.3\%$ within $1\sigma$, $95.4\%$ within $2\sigma$, $99.7\%$ within $3\sigma$. Counting $N$ events: $\pm\sqrt N$.

| Propagation | Rule |
|---|---|
| one variable | $\Delta f=\lvert f'\rvert\Delta x$ |
| general | $\Delta f=\sqrt{\sum_i(\partial f/\partial x_i\,\Delta x_i)^2}$ |
| sum, difference | absolute errors in quadrature |
| $x^ay^b$ | $\Delta f/f=\sqrt{(a\,\Delta x/x)^2+(b\,\Delta y/y)^2}$ |

| Law | Straight-line plot | Slope |
|---|---|---|
| $N=N_0e^{-t/\tau}$ | $\ln N$ vs $t$ | $-1/\tau$ |
| $y=Ax^n$ | $\log y$ vs $\log x$ | $n$ |

Other sheets: [[Mechanics cheat sheet]], [[Electricity cheat sheet]], [[Kepler laws cheat sheet]].
