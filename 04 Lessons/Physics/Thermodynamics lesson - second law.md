---
tags: [lesson, thermodynamics]
---

The first law says energy is conserved. The **second law** says which way things go: heat flows from hot to cold, gases spread out, engines cannot turn all their heat into work. Entropy is the quantity that measures this.

> [!info] Two equivalent statements
> - **Clausius:** heat never flows by itself from a colder body to a hotter one.
> - **Kelvin:** no engine working in a cycle can turn heat from one reservoir completely into work.
>
> If you could break one, you could build a machine that breaks the other, so they are the same law.

## 1. Entropy

For heat $\delta Q$ added *reversibly* (slowly, through tiny temperature differences) at temperature $T$:

$$
\boxed{dS = \frac{\delta Q_{\text{rev}}}{T}}
$$

The second law in one line: for any isolated system,

$$
\boxed{\Delta S_{\text{total}} \ge 0}
$$

Equal sign only for reversible processes. Entropy is a **state function**: $\Delta S$ depends only on the start and end states, so you may compute it along any reversible path you like, even if the real process was violent.

## 2. Entropy of an ideal gas

Use the first law $\delta Q = dU + p\,dV$ with $dU = nC_V\,dT$ and $p = nRT/V$:

$$
dS = nC_V\frac{dT}{T} + nR\frac{dV}{V}
\quad\Rightarrow\quad
\boxed{\Delta S = nC_V\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1}}
$$

**Free expansion** into vacuum, volume doubles: no work, no heat, $T$ stays the same. But $\Delta S = nR\ln2 > 0$ (for 1 mol: $5.76\,\mathrm{J/K}$). The process is irreversible: the gas never goes back into half the box by itself.

**A solid or liquid** heated from $T_1$ to $T_2$: $\Delta S = mc\ln(T_2/T_1)$.

## 3. Worked: mixing hot and cold water

$1\,\mathrm{kg}$ at $80^\circ\mathrm C$ and $1\,\mathrm{kg}$ at $20^\circ\mathrm C$ end at $50^\circ\mathrm C$. Use kelvins:

$$
\Delta S = mc\Big(\ln\frac{323.15}{353.15} + \ln\frac{323.15}{293.15}\Big) = 4186\,(-0.0888 + 0.0974) = +36\,\mathrm{J/K}
$$

The hot water loses entropy, the cold water gains more, so the total goes up. That is why the mixing never undoes itself.

## 4. Heat engines and the Carnot limit (derived)

![[lesson_thermo-fig1.png]]

An engine takes $Q_h$ from a hot reservoir at $T_h$, does work $W$, and dumps $Q_c$ into a cold reservoir at $T_c$. After a full cycle the engine itself is back where it started ($\Delta S_{\text{engine}} = 0$), so only the reservoirs change:

$$
\Delta S_{\text{total}} = -\frac{Q_h}{T_h} + \frac{Q_c}{T_c} \ge 0 \quad\Rightarrow\quad \frac{Q_c}{Q_h} \ge \frac{T_c}{T_h}
$$

With $W = Q_h - Q_c$:

$$
\boxed{\eta = \frac{W}{Q_h} = 1 - \frac{Q_c}{Q_h} \le 1 - \frac{T_c}{T_h}}
$$

The best possible engine (Carnot, fully reversible) reaches the equal sign. Between $500\,\mathrm K$ and $300\,\mathrm K$, no engine can beat $40\%$. The engine **must** dump some heat: $Q_c = 0$ would make the total entropy fall.

**Refrigerator and heat pump** (the engine run backwards, work $W$ in):

$$
\text{COP}_{\text{fridge}} = \frac{Q_c}{W} \le \frac{T_c}{T_h - T_c},\qquad
\text{COP}_{\text{heat pump}} = \frac{Q_h}{W} \le \frac{T_h}{T_h - T_c}
$$

## 5. What entropy *is*: counting

Boltzmann:

$$
\boxed{S = k_B\ln\Omega}
$$

$\Omega$ is the number of microscopic arrangements that look the same from outside. Check with the free expansion: doubling the volume gives each of the $N$ molecules twice as many places to be, so $\Omega$ grows by $2^N$:

$$
\Delta S = k_B\ln2^N = Nk_B\ln2 = nR\ln2\ ✓
$$

Same answer as the heat formula. The second law is statistics: there are overwhelmingly more mixed-up arrangements than ordered ones, so systems drift toward them and essentially never come back.

> [!warning] Traps
> - Always use kelvins in $\ln(T_2/T_1)$ and in $1 - T_c/T_h$.
> - For irreversible processes, invent a reversible path between the same end states to compute $\Delta S$.
> - A local entropy drop (a fridge, a living cell) is fine if the surroundings gain more.
> - $\eta_{\text{Carnot}}$ is an upper limit, not the efficiency of a real engine.
