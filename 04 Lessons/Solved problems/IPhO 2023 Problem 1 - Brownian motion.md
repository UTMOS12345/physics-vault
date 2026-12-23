---
tags: [practice, probability, thermodynamics]
---

Full solution of IPhO 2023 (Tokyo) Theory Problem 1, *Characterization of Soil Colloids*, parts A, B and D (Kevin Zhou assigns A, B and D.3 as Problem 20 of P2). It derives the key features of Brownian motion from Newton's law, impulse and the random walk — the tools of [[Probability lesson - Feynman chapter 6]] and [[Uncertainty and data analysis lesson]], plus basic mechanics from [[Mechanics cheat sheet]]. It is also a real measurement of Avogadro's number by watching a particle jiggle; compare [[Thermodynamics lesson - second law]].

> [!info] The whole problem in one sentence
> Random molecular kicks are forgotten after a time $\tau=M/\gamma$, so the particle's velocity is a fresh random number every interval, its displacement is a random walk, and the mean square displacement grows like $t$ — while any steady motion adds a term growing like $t^2$.

## 0. The setup

A colloidal particle of mass $M$ moves in one dimension in water:

$$
M\dot v=-\gamma v(t)+F(t)+F_{\mathrm{ext}}(t).
$$

| Term | Meaning |
|---|---|
| $M\dot v$ | mass × acceleration ($\dot v=dv/dt$) |
| $-\gamma v$ | drag from the water, opposite to $v$; $\gamma$ = friction coefficient (kg/s) |
| $F(t)$ | random kicks from water molecules |
| $F_{\mathrm{ext}}$ | outside force (zero in Parts A and B) |

## 1. A.1 — one kick (0.8 pt)

A molecule hits at $t_0$ with impulse $I_0$; before, $v=0$; afterwards no more kicks. Given $v=v_0e^{-(t-t_0)/\tau}$ for $t>t_0$. Find $v_0$ and $\tau$.

**The jump.** Impulse = change of momentum. The hit is so short that drag does nothing during it:

$$
Mv_0-0=I_0\quad\Rightarrow\quad v_0=\frac{I_0}{M}.
$$

**The decay.** After the hit only drag acts: $M\dot v=-\gamma v$. Differentiate the given form; the inside $-(t-t_0)/\tau$ has derivative $-1/\tau$ ($t_0$ and $\tau$ are constants), so by the chain rule $\dot v=-v/\tau$. Substitute:

$$
M\left(-\frac v\tau\right)=-\gamma v\quad\Rightarrow\quad \frac M\tau=\gamma .
$$

$$
\boxed{v_0=\frac{I_0}{M},\qquad \tau=\frac{M}{\gamma}}
$$

**Check.** Units: $\mathrm{kg\,m/s}/\mathrm{kg}=\mathrm{m/s}$ and $\mathrm{kg}/(\mathrm{kg/s})=\mathrm{s}$. Heavier particle: slower start, longer coasting. Stickier water: stops sooner. After one $\tau$ the speed is $e^{-1}=37\%$ of $v_0$ — $\tau$ is the particle's **memory time**.

> [!example] Worked problem 1: how long is the memory?
> A sphere of radius $a=5.0\,\mu\mathrm{m}$, density $1000\,\mathrm{kg/m^3}$, in water ($\eta=8.9\times10^{-4}\,\mathrm{Pa\,s}$, Stokes drag $\gamma=6\pi a\eta$). Find $\tau$.
>
> **Chain.** mass from volume → $\gamma$ from Stokes → $\tau=M/\gamma$.
>
> **Solve.**
> $$
> \begin{aligned}
> M&=1000\cdot\tfrac43\pi(5.0\times10^{-6})^3=5.2\times10^{-13}\,\mathrm{kg}\\
> \gamma&=6\pi(5.0\times10^{-6})(8.9\times10^{-4})=8.4\times10^{-8}\,\mathrm{kg/s}\\
> \tau&=\frac{5.2\times10^{-13}}{8.4\times10^{-8}}=\boxed{6\,\mu\mathrm{s}}
> \end{aligned}
> $$
>
> **Check.** Part D samples every 60 s — ten million memory times. Velocities that far apart are completely independent, which is what Part B assumes.

## 2. A.2 — many kicks (0.8 pt)

Kick $i$ gives impulse $I_i$ at time $t_i$; $v(0)=0$. Find $v(t)$ and which $t_i$ count.

The equation is **linear** ($v$ appears only to the first power), so responses to separate causes add (**superposition**). Each kick contributes its own A.1 piece:

$$
\boxed{v(t)=\sum_i\frac{I_i}{M}\,e^{-(t-t_i)/\tau},\qquad 0<t_i<t}
$$

**Why the sum is right.** (1) At $t_i$ only the new term switches on, so $v$ jumps by exactly $I_i/M$. (2) Between kicks every term obeys $\dot v=-v/\tau$, and so does their sum: $\tfrac{d}{dt}(v_a+v_b)=-(v_a+v_b)/\tau$.

**Why $0<t_i<t$.** Future kicks can't act now; kicks before $t=0$ sum to $v(0)=0$, all decay by the same factor, so their sum stays 0.

![[brownian-fig1.png]]

> [!tip] What to draw
> $v(t)$ for three kicks with $\tau=0.5\,\mathrm{s}$: jumps of $+3$, $-2$, $+1\,\mathrm{m/s}$ at $t=0.5,1.0,1.5\,\mathrm{s}$. Dashed: each kick's own decaying piece. Solid: their sum, which jumps at each kick and decays smoothly between.

> [!warning] Traps
> - Marking: writing $Mv_0=I_0$ alone earns 0.2 of 0.8; the sum symbol $\Sigma$ earns 0.2 by itself — always write the key equation.
> - Swapping the answers ($v_0=M/\gamma$, $\tau=I_0/M$) is a classic slip; check units.
> - You may write $\tau$ or $M/\gamma$ — both get full marks.

## 3. B.1 — the random-walk model (1.0 pt)

Because kicks are forgotten after $\tau$, model the velocity as a constant random value $v_n$ in each interval of length $\delta\gg\tau$, a fresh one each interval:

$$
\langle v_n\rangle=0,\qquad \langle v_nv_m\rangle=\begin{cases}C&n=m\\0&n\neq m\end{cases}
$$

$C=\langle v_n^2\rangle$ is the size of the velocity fluctuations; $n\neq m$ gives 0 because different intervals are independent. Find $\langle\Delta x\rangle$ and $\langle\Delta x^2\rangle$ for $t=N\delta$.

**Displacement = sum of steps.** In interval $n$ the particle moves $v_n\delta$:

$$
\Delta x=\sum_{n=1}^{N}v_n\delta .
$$

**Mean.** $\langle\Delta x\rangle=\delta\sum\langle v_n\rangle=0$.

**Mean square.** The square of a sum is every pair multiplied:

$$
\langle\Delta x^2\rangle=\delta^2\sum_{n=1}^{N}\sum_{m=1}^{N}\langle v_nv_m\rangle=\delta^2\cdot N\cdot C=\frac t\delta\,C\delta^2 .
$$

Only the $N$ diagonal terms survive; the $N^2-N$ cross terms are zero.

$$
\boxed{\langle\Delta x(t)\rangle=0,\qquad \langle\Delta x(t)^2\rangle=C\delta\,t}
$$

**Check.** $v_n=\pm2\,\mathrm{m/s}$, $\delta=1\,\mathrm{s}$, $N=3$: listing the 8 cases gives $\langle\Delta x^2\rangle=96/8=12=3\cdot4\cdot1^2$ ✓. This is Feynman's $\langle D^2\rangle=N\langle s^2\rangle$ with step $s=v_n\delta$.

## 4. B.2 — the exponents (0.8 pt)

Show $C\propto\delta^\alpha$ and $\langle\Delta x^2\rangle\propto t^\beta$; real Brownian motion is the limit $\delta\to0$.

$\delta$ is our modelling choice; the measured MSD cannot depend on it, and must not vanish as $\delta\to0$. In $C\delta\,t$ that forces $C\delta=$ const:

$$
\boxed{C\propto\delta^{-1}\ (\alpha=-1),\qquad \langle\Delta x^2\rangle\propto t\ (\beta=1)}
$$

**Physical check.** $v_n$ is the average velocity over a time $\delta$. Averaging over more independent jiggles divides the variance by their number, which is $\propto\delta$, so $C\propto1/\delta$ ✓. MSD $\propto t$ means typical distance $\propto\sqrt t$: **diffusion**.

## 5. Results from Part C (quoted)

Part C (not assigned here) names the constant and connects it to temperature. Take these as given:

| Result | Meaning |
|---|---|
| $D=\tfrac12C\delta$, so $\langle\Delta x^2\rangle=2Dt$ | $D$ = diffusion coefficient |
| $D=\dfrac{kT}{\gamma}$ | Einstein relation |
| $u=\dfrac{QE}{\gamma}$ | steady drift of a charge $Q$ in a field $E$ |

## 6. D.1 — Avogadro's number from a histogram (1.0 pt)

A sphere with $a=5.0\,\mu\mathrm{m}$ in water ($\eta=8.9\times10^{-4}\,\mathrm{Pa\,s}$, $T=25^\circ\mathrm{C}$), displacement recorded every $\Delta t=60\,\mathrm{s}$. Find $N_A$ without using its known value ($R=8.31\,\mathrm{J/(K\,mol)}$).

![[brownian-fig2.png]]

> [!tip] What to draw
> The official histogram: 400 displacements in 1 μm bins, a bell centred at 0. Mark $\pm\sigma=\pm2.5\,\mu\mathrm{m}$.

> [!example] Worked problem 2: $N_A$ from the data
> **Chain.** histogram → $\langle\Delta x^2\rangle=\sum N\,\Delta x^2/\sum N$ → $\langle\Delta x^2\rangle=2D\Delta t$ with $D=kT/\gamma$, $k=R/N_A$, $\gamma=6\pi a\eta$ → solve for $N_A$.
>
> **Solve.** Pair bins at $\pm\Delta x$ (same square):
>
> | $\lvert\Delta x\rvert$ (μm) | counts | $\Delta x^2$ | product |
> |---|---|---|---|
> | 0 | 68 | 0 | 0 |
> | 1 | 117 | 1 | 117 |
> | 2 | 94 | 4 | 376 |
> | 3 | 61 | 9 | 549 |
> | 4 | 30 | 16 | 480 |
> | 5 | 16 | 25 | 400 |
> | 6 | 8 | 36 | 288 |
> | 7 | 5 | 49 | 245 |
> | 9 | 1 | 81 | 81 |
> | total | 400 | | 2536 |
>
> $$
> \begin{aligned}
> \langle\Delta x^2\rangle&=\frac{2536}{400}=6.34\,\mu\mathrm{m^2},\qquad \langle\Delta x\rangle=-0.07\,\mu\mathrm{m}\approx0\\
> \langle\Delta x^2\rangle&=\frac{2RT\,\Delta t}{N_A\cdot6\pi a\eta}\ \Rightarrow\ N_A=\frac{RT\,\Delta t}{3\pi a\eta\langle\Delta x^2\rangle}\\
> N_A&=\frac{8.31\cdot298\cdot60}{3\pi(5.0\times10^{-6})(8.9\times10^{-4})(6.34\times10^{-12})}=\boxed{5.6\times10^{23}\,\mathrm{mol^{-1}}}
> \end{aligned}
> $$
>
> **Check.** Official answer $5.6\times10^{23}$ (range 5.5–5.7 accepted). True value $6.0\times10^{23}$; with only 400 samples the variance itself has a statistical error of about $\sqrt{2/400}\approx7\%$. Quick eye check: 61% of the peak 68 is 41, reached between 2 and 3 μm, so $\sigma\approx2.5$ ✓.

## 7. D.2 — Brownian motion plus drift (0.8 pt)

In a field the velocity becomes $v=u+v_n$. Find the MSD, its small-$t$ and large-$t$ power laws, the crossover $t^*$, and sketch a log-log plot.

$$
\Delta x=ut+R,\quad R=\sum v_n\delta\quad\Rightarrow\quad \Delta x^2=u^2t^2+2utR+R^2 .
$$

Average: $\langle R\rangle=0$ kills the middle term, $\langle R^2\rangle=2Dt$:

$$
\boxed{\langle\Delta x^2\rangle=u^2t^2+2Dt,\qquad t^*=\frac{2D}{u^2}}
$$

Small $t$: $t\gg t^2$, so MSD $\propto t$ (jiggling wins). Large $t$: MSD $\propto t^2$ (drift wins). $t^*$ is where the two terms are equal: $2Dt^*=u^2t^{*2}$.

**Log-log plots.** Taking logs of $y=At^\beta$ gives $\log y=\log A+\beta\log t$: a power law is a **straight line of slope $\beta$**. Read a slope as (decades up) ÷ (decades across).

![[brownian-fig3.png]]

> [!tip] What to draw
> Axes $\log t$ and $\log\langle\Delta x^2\rangle$ (no numbers needed). A gentle straight line of slope 1 on the left, a steeper line of slope 2 on the right, joined by a smooth upward bend; mark $t^*$ at the bend (writing $t^*$ or $\log t^*$ are both accepted).

## 8. D.3 — swimming microbes (0.6 pt)

Microbes of radius $a$ swim at $+u_0$ or $-u_0$, the sign re-chosen randomly every $\delta_0$, plus ordinary Brownian motion. Fig. 5 of the exam shows three power laws. Express each with $D,u_0,\delta_0,t$.

**Step 1: split into independent parts.** $\Delta x=\Delta x_{\mathrm{swim}}+\Delta x_{\mathrm B}$. Both average to zero and are independent, so the cross term vanishes:

$$
\langle\Delta x^2\rangle=\langle\Delta x_{\mathrm{swim}}^2\rangle+2Dt .
$$

**Step 2: swimming, short times ($t\ll\delta_0$).** No turn yet — a straight line, $\Delta x_{\mathrm{swim}}=\pm u_0t$, so $\langle\Delta x_{\mathrm{swim}}^2\rangle=u_0^2t^2$ (ballistic).

**Step 3: swimming, long times ($t\gg\delta_0$).** Part B again with $C=u_0^2$, $\delta=\delta_0$: $N=t/\delta_0$ steps of $\pm u_0\delta_0$, so $\langle\Delta x_{\mathrm{swim}}^2\rangle=u_0^2\delta_0\,t$ (diffusive).

**Step 4: keep the biggest term in each range.**

$$
\boxed{\langle\Delta x^2\rangle\approx\begin{cases}2Dt & t\lesssim2D/u_0^2\\ u_0^2t^2 & 2D/u_0^2\lesssim t\lesssim\delta_0\\ (u_0^2\delta_0)\,t & t\gtrsim\delta_0\end{cases}}
$$

Log-log slopes: **1 → 2 → 1**.

![[brownian-fig4.png]]

> [!tip] What to draw
> Microbe MSD on log-log axes with $D=0.05\,\mu\mathrm{m^2/s}$, $u_0=3\,\mu\mathrm{m/s}$, $\delta_0=1\,\mathrm{s}$ (values read roughly off the exam figure). Dashed asymptotes of slope 1, 2, 1; bends at $2D/u_0^2\approx0.01\,\mathrm{s}$ and $\delta_0=1\,\mathrm{s}$.

> [!example] Worked problem 3: reading the exam figure
> On Fig. 5: MSD $\approx10^{-3}\,\mu\mathrm{m^2}$ at $t=10^{-2}\,\mathrm s$; $\approx10\,\mu\mathrm{m^2}$ at $1\,\mathrm s$; $\approx10^{3}\,\mu\mathrm{m^2}$ at $100\,\mathrm s$. Estimate $D$, $u_0$, $\delta_0$.
>
> **Chain.** each point lies in one regime → one unknown per regime.
>
> **Solve.**
> $$
> \begin{aligned}
> 2D(10^{-2})&=10^{-3}\ \Rightarrow\ D\approx0.05\,\mu\mathrm{m^2/s}\\
> u_0^2(1)^2&=10\ \Rightarrow\ u_0\approx3\,\mu\mathrm{m/s}\\
> u_0^2\delta_0(100)&=10^{3}\ \Rightarrow\ \delta_0\approx1\,\mathrm{s}
> \end{aligned}
> $$
> $\boxed{D\approx0.05\,\mu\mathrm{m^2/s},\ u_0\approx3\,\mu\mathrm{m/s},\ \delta_0\approx1\,\mathrm s}$
>
> **Check.** Predicted bends: $2D/u_0^2=0.1/9\approx0.01\,\mathrm s$ and $\delta_0=1\,\mathrm s$ — exactly where the curve bends. Einstein's $D=kT/\gamma$ for a 5 μm sphere gives $0.049\,\mu\mathrm{m^2/s}$, consistent.

> [!warning] Traps
> - In every regime the total is Brownian **plus** swimming; you choose the dominant term, you don't drop one by definition.
> - Swimming at short times is ballistic ($t^2$), not diffusive.
> - Each D.3 answer is worth 0.2 pt and marked independently.

## 9. Points

| Part | Answer | Points |
|---|---|---|
| A.1 | $v_0=I_0/M$, $\tau=M/\gamma$ | 0.8 |
| A.2 | $v=\sum\frac{I_i}{M}e^{-(t-t_i)/\tau}$, $0<t_i<t$ | 0.8 |
| B.1 | $0$, $C\delta t$ | 1.0 |
| B.2 | $\alpha=-1$, $\beta=1$ | 0.8 |
| D.1 | $N_A\approx5.6\times10^{23}\,\mathrm{mol^{-1}}$ | 1.0 |
| D.2 | $u^2t^2+2Dt$, $t^*=2D/u^2$, sketch | 0.8 |
| D.3 | $2Dt$, $u_0^2t^2$, $u_0^2\delta_0t$ | 0.6 |
| **total** | of 10 (the rest: Part C 2.7, Part E 1.5) | **6.2** |

> [!question] Practice
> 1. Using $D=kT/\gamma$ with $k=1.38\times10^{-23}\,\mathrm{J/K}$, predict $\langle\Delta x^2\rangle$ in 60 s for the D.1 sphere.
> 2. In D.2, $D=0.05\,\mu\mathrm{m^2/s}$ and $u=1\,\mu\mathrm{m/s}$. Find $t^*$. Which term dominates at $t=1\,\mathrm s$?
> 3. Why does $\langle\Delta x\rangle=0$ not mean the particle stays near its start?

> [!success]- Solution 1
> $\gamma=8.39\times10^{-8}\,\mathrm{kg/s}$, $D=\dfrac{1.38\times10^{-23}\cdot298}{8.39\times10^{-8}}=4.9\times10^{-14}\,\mathrm{m^2/s}$, so $2D\cdot60=\boxed{5.9\,\mu\mathrm{m^2}}$ — the measured 6.34 is about 8% higher, which is why the measured $N_A$ came out about 7% low.

> [!success]- Solution 2
> $t^*=2(0.05)/1^2=\boxed{0.1\,\mathrm s}$. At $t=1\,\mathrm s$: $2Dt=0.1$ vs $u^2t^2=1$, so drift dominates.

> [!success]- Solution 3
> Displacements to the left and right cancel in the average. The typical distance is $\sqrt{\langle\Delta x^2\rangle}=\sqrt{2Dt}$, which grows without limit.

Sources: official question and marking scheme of IPhO 2023 Theory Problem 1 (Tokyo). Theory: [[Uncertainty and data analysis lesson]]. Formulas: [[Probability and uncertainty cheat sheet]].
