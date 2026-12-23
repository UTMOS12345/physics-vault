---
tags: [lesson, probability]
---

Probability from zero, following Feynman's *Lectures* Vol. I, Chapter 6. It is the base for every uncertainty calculation in experiments, for the $\sqrt{N}$ counting error of a Geiger counter or the [[Project - CosmicWatch muon detector|muon detector]], for Brownian motion, and later for the [[Thermodynamics lesson - second law|second law]] (counting arrangements) and the [[Quantum lesson|quantum lesson]] (probability clouds). The olympiad tools built on it are in [[Uncertainty and data analysis lesson]]; all formulas are in [[Probability and uncertainty cheat sheet]].

> [!info] The whole topic in one sentence
> When many independent random pieces add up, the average adds up like $N$, but the spread only grows like $\sqrt{N}$ — because the squares of the errors add, not the errors.

## 1. Probability as a fraction

### Definition
Imagine repeating the same observation $N$ times, from the same starting situation. Let $N_A$ be your best estimate of how many of those repetitions give the result $A$. Then the probability of $A$ is

$$
P(A)=\frac{N_A}{N}.
$$

- $N$ = number of imagined repetitions.
- $N_A$ = the most likely number of times $A$ happens. It is an estimate, not a count: in 30 coin tosses you rarely get exactly 15 heads, but 15 is more likely than any other single number.
- Probability depends on what you know. If you peek at an opponent's cards, your probability of winning changes, although the cards did not.

### Equally likely outcomes
Coin: every toss is heads or tails, so $N_H+N_T=N$. A fair coin has no preference, so $N_H=N_T$. Together: $N_H=N/2$, so $P(H)=\tfrac12$.

In general, if there are $m$ outcomes and no reason to prefer any of them,

$$
\boxed{P=\frac{1}{m}}
$$

| Situation | $m$ | $P$ |
|---|---|---|
| One of 7 coloured balls | 7 | $1/7$ |
| The ten of hearts from a deck | 52 | $1/52$ |
| Double one with two dice | $6\times6=36$ | $1/36$ |

> [!example] Worked problem 1: hitting a nucleus (cross-section)
> A slab of area $A=1\,\mathrm{m^2}$ is covered by $n=100$ "targets", each of area $\sigma=1\,\mathrm{cm^2}$. You fire blindly. What is the chance of a hit?
>
> **Chain.** blind shot → every point of the slab equally likely → chance = blocked area ÷ total area.
>
> **Solve.**
> $$
> P_C=\frac{n\sigma}{A}=\frac{100\times10^{-4}\,\mathrm{m^2}}{1\,\mathrm{m^2}}=\boxed{0.01=1\%}
> $$
>
> **Check.** Units: $\mathrm{m^2/m^2}$, a pure number. Limits: $n\to0$ gives $P\to0$; $n\sigma\to A$ gives $P\to1$. This is how the size of a nucleus is measured: count the fraction of hits, solve for $\sigma$.

## 2. Counting: the binomial distribution

### Vocabulary

| Symbol | General meaning | Coin example |
|---|---|---|
| trial | one repetition of an experiment with two outcomes | one toss |
| $n$ | total number of trials | 30 tosses |
| $k$ | number of successes, $0\le k\le n$ | 15 heads |
| $p$ | chance of success in one trial | $\tfrac12$ |
| $q=1-p$ | chance of failure in one trial | $\tfrac12$ |
| $\binom{n}{k}$ | number of ways to choose which $k$ trials succeed | |
| $P(k,n)$ | chance of exactly $k$ successes in $n$ trials | |

Assumption: the trials are **independent** — one result does not affect another.

### Step 1: count the sequences for small $n$
Two tosses: HH, HT, TH, TT. One head happens in 2 ways, zero or two heads in 1 way each. Three tosses ($2^3=8$ sequences): 0, 1, 2, 3 heads happen in 1, 3, 3, 1 ways. Middle results are more likely because there are more ways to get them.

### Step 2: Pascal's triangle
To have $k$ heads after $n$ tosses, the last toss was either tails (you had $k$ heads before) or heads (you had $k-1$). So every entry is the sum of the two above it:

$$
\begin{gathered}
1\\
1\quad1\\
1\quad2\quad1\\
1\quad3\quad3\quad1\\
1\quad4\quad6\quad4\quad1\\
1\quad5\quad10\quad10\quad5\quad1\\
1\quad6\quad15\quad20\quad15\quad6\quad1
\end{gathered}
$$

Each row adds up to $2^n$ (row 6: $64$).

### Step 3: a formula for the number of ways
Pretend the $n$ objects are all different: there are $n!=n(n-1)\cdots2\cdot1$ orderings. But the $k$ heads are identical, so shuffling them gives the same sequence — divide by $k!$. Same for the $n-k$ tails — divide by $(n-k)!$:

$$
\boxed{\binom{n}{k}=\frac{n!}{k!\,(n-k)!}}
$$

Check: $\binom{6}{3}=\dfrac{720}{6\cdot6}=20$, matching row 6.

### Step 4: the probability
One particular sequence with $k$ successes and $n-k$ failures: independent events multiply, so its chance is $p^k q^{\,n-k}$. There are $\binom{n}{k}$ such sequences, all with the same chance:

$$
\boxed{P(k,n)=\binom{n}{k}p^k q^{\,n-k}}
$$

This is the **binomial (Bernoulli) distribution**. For a fair coin, $p^kq^{n-k}=1/2^n$, so $P(k,n)=\binom{n}{k}/2^n$.

**Check that it adds to 1.** The binomial theorem says $(p+q)^n=\sum_{k=0}^{n}\binom{n}{k}p^kq^{n-k}$. The left side is $1^n=1$.

> [!example] Worked problem 2: Feynman's 100 games of 30 tosses
> How many of 100 games should give exactly 15 heads? Exactly 16?
>
> **Chain.** binomial with $n=30$, $p=q=\tfrac12$ → $P(k,30)$ → multiply by 100 games.
>
> **Solve.**
> $$
> \begin{aligned}
> P(15,30)&=\frac{\binom{30}{15}}{2^{30}}=\frac{155\,117\,520}{1\,073\,741\,824}=0.144\\
> P(16,30)&=\frac{145\,422\,675}{1\,073\,741\,824}=0.135
> \end{aligned}
> $$
> Expected: $\boxed{14.4}$ games with 15 heads and $\boxed{13.5}$ with 16. Feynman observed 13 and 15.
>
> **Check.** The difference of 1–2 games is ordinary scatter (a *fluctuation*), not a biased coin: over all 3000 tosses he got 1493 heads, a fraction of 0.498.

> [!example] Worked problem 3: two sixes in three rolls
> **Chain.** binomial, $n=3$, $k=2$, $p=\tfrac16$, $q=\tfrac56$.
>
> **Solve.**
> $$
> P(2,3)=\binom{3}{2}\left(\tfrac16\right)^2\left(\tfrac56\right)=3\cdot\frac{5}{216}=\boxed{\frac{15}{216}\approx6.9\%}
> $$
>
> **Check.** The 3 orders are 66X, 6X6, X66 — matches $\binom32=3$.

## 3. Mean and spread of a count

Write the count as a sum of 0/1 pieces. Let $X_i=1$ if trial $i$ succeeds and $0$ if not. Then the number of successes is

$$
X=X_1+X_2+\dots+X_n .
$$

**One trial.** Average $\langle X_i\rangle=1\cdot p+0\cdot q=p$. Since $1^2=1$ and $0^2=0$, also $\langle X_i^2\rangle=p$. Variance (defined in [[Uncertainty and data analysis lesson]]):

$$
\operatorname{var}X_i=\langle X_i^2\rangle-\langle X_i\rangle^2=p-p^2=pq .
$$

**All $n$ trials.** Averages always add. Variances add for independent trials (proved in §4). So

$$
\boxed{\langle X\rangle=np,\qquad \sigma_X=\sqrt{npq}}
$$

The relative spread $\sigma_X/\langle X\rangle=\sqrt{q/(np)}\propto1/\sqrt n$: more trials make the *fraction* more reliable.

> [!example] Worked problem 4: how wide is the 30-toss histogram?
> **Chain.** count of heads = sum of 30 independent 0/1 pieces → $\sigma=\sqrt{npq}$.
>
> **Solve.**
> $$
> \langle X\rangle=30\cdot\tfrac12=15,\qquad \sigma=\sqrt{30\cdot\tfrac12\cdot\tfrac12}=\sqrt{7.5}=\boxed{2.7}
> $$
>
> **Check.** Feynman's games mostly gave 12–18 heads, i.e. $15\pm3$. Limits: $p=0$ or $p=1$ gives $\sigma=0$ — no randomness, no spread.

## 4. The random walk

A walker starts at $0$. Before each step a coin decides: $+1$ or $-1$.

| Symbol | Meaning |
|---|---|
| $N$ | number of steps taken (you choose it; not random) |
| $D_N$ | position after $N$ steps (random, can be negative) |
| $\langle\cdot\rangle$ | average over many repetitions of the whole walk |

![[feynman6-fig1.png]]

> [!tip] What to draw
> Position $D_N$ against step number $N$ for three walks of 10 steps. Each walk is a zigzag; the dashed curves $\pm\sqrt N$ show where walks typically end up.

### Why we average the square
$\langle D_N\rangle=0$, because left and right are equally likely — the $+$ and $-$ results cancel. That says nothing about how far the walker goes. Squaring removes the sign, so nothing cancels. So we track the **mean square** $\langle D_N^2\rangle$ and take the root at the end.

### Derivation
New position = old position ± 1, so

$$
D_N^2=(D_{N-1}\pm1)^2=D_{N-1}^2\pm2D_{N-1}+1 .
$$

Each sign happens half the time, whatever $D_{N-1}$ is, so the $\pm2D_{N-1}$ terms cancel on average:

$$
\langle D_N^2\rangle=\langle D_{N-1}^2\rangle+1 .
$$

Start: $\langle D_1^2\rangle=1$ (one step always puts you at $\pm1$). Each step adds exactly 1:

$$
\boxed{\langle D_N^2\rangle=N,\qquad D_{\mathrm{rms}}=\sqrt{\langle D_N^2\rangle}=\sqrt N}
$$

"rms" = root-mean-square: square, average, then root. $\langle D^2\rangle=N$ is a *squared* distance; the distance is $\sqrt N$. With step length $L$: $\langle D^2\rangle=NL^2$, $D_{\mathrm{rms}}=\sqrt N\,L$.

**Check by listing (4 steps).** The 16 walks end at $4,2,0,-2,-4$ in $1,4,6,4,1$ ways (row 4 of Pascal). Sum of $D^2$: $16+16+0+16+16=64$, average $64/16=4=N$ ✓.

### Coins as a walk
Heads = step right, tails = step left. Then $D=N_H-N_T=2N_H-N$, so

$$
N_H-\frac N2=\frac D2\qquad\Rightarrow\qquad \sigma_{N_H}=\frac{\sqrt N}{2},
$$

the same as $\sqrt{npq}$ with $p=q=\tfrac12$. The **fraction** of heads is off from $\tfrac12$ by about $\dfrac{1}{2\sqrt N}$.

> [!example] Worked problem 5: is the coin honest?
> 3000 tosses gave 1493 heads. Suspicious?
>
> **Chain.** expected scatter of the fraction $=1/(2\sqrt N)$ → compare with the observed deviation.
>
> **Solve.**
> $$
> \frac{1}{2\sqrt{3000}}=0.009,\qquad \left\lvert\frac{1493}{3000}-0.5\right\rvert=0.002
> $$
> The deviation is a quarter of one $\sigma$: $\boxed{\text{no reason to suspect the coin}}$.
>
> **Check.** Rule of thumb: within 2–3 $\sigma$ is normal; much more is suspicious but never a proof.

> [!warning] Traps
> - $\langle D^2\rangle=N$ is not the distance. The typical distance is $\sqrt N$.
> - $\langle D\rangle=0$ does **not** mean the walker stays near 0.
> - Errors (and steps) add like a random walk only if they are **independent**.

> [!question] Practice
> 1. What is the chance of exactly 2 heads in 4 tosses?
> 2. A die is rolled 600 times. Find the mean and $\sigma$ of the number of sixes.
> 3. Each step is $+2$ or $-2$ with equal chance. Find $D_{\mathrm{rms}}$ after 25 steps.

> [!success]- Solution 1
> $\binom42/2^4=6/16=\boxed{3/8}$. The 6 sequences: HHTT, HTHT, HTTH, THHT, THTH, TTHH.

> [!success]- Solution 2
> $n=600$, $p=\tfrac16$: $\langle X\rangle=100$, $\sigma=\sqrt{600\cdot\tfrac16\cdot\tfrac56}=\sqrt{83.3}=\boxed{9.1}$. So $100\pm9$.

> [!success]- Solution 3
> $\langle s^2\rangle=4$, so $\langle D^2\rangle=25\cdot4=100$ and $D_{\mathrm{rms}}=\boxed{10}$.

## 5. Any step size, and drift

Let the step $s$ be random with any distribution (Feynman: "steps of varying length"). Square $D_N=D_{N-1}+s$:

$$
D_N^2=D_{N-1}^2+2D_{N-1}s+s^2 .
$$

If $\langle s\rangle=0$ and the step does not depend on the position, the middle term averages to zero, and each step adds $\langle s^2\rangle$:

$$
\langle D_N^2\rangle=N\langle s^2\rangle .
$$

If the steps have a preferred direction ($\langle s\rangle\neq0$, **drift**), use the two adding rules: averages add, independent variances add. With $\sigma_s^2=\langle s^2\rangle-\langle s\rangle^2$:

$$
\boxed{D=N\langle s\rangle\pm\sqrt N\,\sigma_s}
$$

> [!example] Worked problem 6: a walk that drifts
> Step $+1$ with chance $\tfrac34$, $-1$ with chance $\tfrac14$. Where is the walker after 100 steps?
>
> **Chain.** one step: mean and variance → multiply by $N$ → root.
>
> **Solve.**
> $$
> \begin{aligned}
> \langle s\rangle&=\tfrac34-\tfrac14=\tfrac12,\qquad \langle s^2\rangle=1,\qquad \sigma_s^2=1-\tfrac14=\tfrac34\\
> D&=100\cdot\tfrac12\pm\sqrt{100\cdot\tfrac34}=\boxed{50\pm8.7}
> \end{aligned}
> $$
>
> **Check.** Total typical distance: $D_{\mathrm{rms}}^2=\langle D\rangle^2+\sigma_D^2=2500+75$, so $D_{\mathrm{rms}}=50.7$ — almost all of it is drift. With $p=\tfrac12$ the drift vanishes and we get back $0\pm10$.

## 6. Probability density and the bell curve

### Why a density
If step lengths vary continuously, the chance that $D$ is *exactly* $0$ (or any exact number) is zero. Instead ask for the chance of landing in a thin slice from $x$ to $x+\Delta x$. For a thin slice, doubling its width doubles the chance, so

$$
P(x,\Delta x)=p(x)\,\Delta x .
$$

$p(x)$ is the **probability density**: chance per unit length, like the mass per metre $\lambda$ of a rod. Chance over a range = area under the curve; total area = 1:

$$
P(x_1<D<x_2)=\int_{x_1}^{x_2}p(x)\,dx,\qquad \int_{-\infty}^{\infty}p(x)\,dx=1 .
$$

### Width and height
For a long walk, $p(x)$ is a bell curve whose width is $\sigma=\sqrt N$. The area must stay 1, so a wider curve must be lower: height $\propto1/\sqrt N$.

![[feynman6-fig2.png]]

> [!tip] What to draw
> Two bell curves of the walker's final position: $N=100$ (narrow, $\sigma=10$, peak $0.040$) and $N=400$ (twice as wide, $\sigma=20$, half as tall, peak $0.020$). Same area under both.

### The normal (Gaussian) distribution
For large $N$ the shape no longer depends on how single steps are distributed:

$$
\boxed{p(x)=\frac{1}{\sigma\sqrt{2\pi}}\,e^{-x^2/2\sigma^2},\qquad \sigma=\sqrt N\,s_{\mathrm{rms}}}
$$

The front factor makes the area 1 (derived in [[Uncertainty and data analysis lesson]], §2). That any sum of many independent pieces becomes this shape is the **central limit theorem**. Not every distribution is a bell curve — only sums of many independent pieces become one.

| Distance from centre | Height compared to the peak | Chance of landing within |
|---|---|---|
| $1\sigma$ | $e^{-1/2}=61\%$ | $68\%$ |
| $2\sigma$ | $e^{-2}=14\%$ | $95\%$ |
| $3\sigma$ | $e^{-9/2}=1\%$ | $99.7\%$ |

### Diffusion
A perfume molecule random-walks by colliding with air. The number of steps grows like time, $N\propto t$, so the spread grows like $\sqrt t$: ten times further takes a hundred times longer.

### Maxwell's speed distribution
A gas molecule has speed between $v$ and $v+\Delta v$ with chance $p(v)\Delta v$, where $p(v)=Cv^2e^{-av^2}$ ($a$ depends on temperature, $C$ normalises). With $N\approx10^{22}$ molecules, the expected number in that range is $N p(v)\Delta v$, and its relative fluctuation is about $1/\sqrt N\approx10^{-11}$ — so we just say "the number". More in [[Thermodynamics lesson - second law]].

> [!example] Worked problem 7: perfume across a room
> Perfume spreads 1 cm in 1 s. How long to spread 10 cm?
>
> **Chain.** random walk → spread $\propto\sqrt t$ → $t\propto(\text{spread})^2$.
>
> **Solve.**
> $$
> t=1\,\mathrm{s}\times\left(\frac{10\,\mathrm{cm}}{1\,\mathrm{cm}}\right)^2=\boxed{100\,\mathrm{s}}
> $$
>
> **Check.** In still air, diffusion over metres would take hours; rooms smell fast because of air currents, not diffusion.

## 7. The uncertainty principle

In quantum mechanics probability is not a convenience but fundamental. A particle has a density $p_1(x)$ for position and $p_2(v)$ for velocity, with widths $[\Delta x]$ and $[\Delta v]$. They cannot both be narrow:

$$
\boxed{[\Delta x]\,[\Delta v]\ge\frac{\hbar}{2m}},\qquad \hbar=1.05\times10^{-34}\,\mathrm{J\,s}.
$$

| Object | $\Delta x$ | smallest $\Delta v$ |
|---|---|---|
| electron ($9.11\times10^{-31}\,\mathrm{kg}$) in an atom | $10^{-10}\,\mathrm{m}$ | $5.8\times10^{5}\,\mathrm{m/s}$ — huge |
| 1 g ball | $10^{-6}\,\mathrm{m}$ | $5\times10^{-26}\,\mathrm{m/s}$ — irrelevant |

The electron in hydrogen has no orbit; the chance of finding it in a small volume $\Delta V$ at distance $r$ is $p(r)\Delta V$ with $p(r)=Ae^{-2r/a}$, $a\approx10^{-10}\,\mathrm{m}$ — the "electron cloud". See [[Quantum lesson]].

> [!question] Practice
> 1. Perfume spreads 2 cm in 5 s. How far in 80 s?
> 2. Confine an electron to $\Delta x=10^{-9}\,\mathrm{m}$. Smallest $\Delta v$?

> [!success]- Solution 1
> Time grew $\times16$, so the spread grows $\times\sqrt{16}=4$: $\boxed{8\,\mathrm{cm}}$.

> [!success]- Solution 2
> $\Delta v\ge\dfrac{1.05\times10^{-34}}{2\cdot9.11\times10^{-31}\cdot10^{-9}}=\boxed{5.8\times10^{4}\,\mathrm{m/s}}$ — ten times smaller than for $10^{-10}\,\mathrm{m}$, as $\Delta v\propto1/\Delta x$.

Practice: [[Uncertainty and data analysis lesson]], [[IPhO 2023 Problem 1 - Brownian motion]]. Formulas: [[Probability and uncertainty cheat sheet]].
