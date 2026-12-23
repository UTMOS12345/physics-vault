---
tags: [mock, solutions]
---

PDF version: [[Mock_Semifinal_Solutions.pdf]]

**Solutions and Marking Scheme**

Green brackets **\[0.5 pt\]** = points for that step. Award a step only if it is written.

## Problem 1 A ball in a loop \[4\]

**(a) Bead.** At the top the track can only push inward, so $N\ge0$: 
$$
mg+N=\frac{mv_{\text{top}}^2}{R}\ \Rightarrow\ v_{\text{top}}^2\ge gR \qquad\textbf{[0.5 pt]}
$$
 Energy (no friction): $mgH=mg\,2R+\tfrac12mv_{\text{top}}^2=2mgR+\tfrac12mgR$: 
$$
H_{\min}=\tfrac52R=\boxed{1.25\,\mathrm{m}}\qquad\textbf{[0.5 pt]}
$$

**(b) Rolling solid ball.** Rolling without slipping: $v=\omega r$, so 
$$
K=\tfrac12mv^2+\tfrac12\Big(\tfrac25mr^2\Big)\frac{v^2}{r^2}=\tfrac{7}{10}mv^2\qquad\textbf{[0.5 pt]}
$$
 Static friction acts at a point that is momentarily at rest, so it does no work: mechanical energy is conserved. **\[0.5 pt\]**
The condition at the top is unchanged, $v_{\text{top}}^2\ge gR$. **\[0.5 pt\]** 
$$
mgH=2mgR+\tfrac{7}{10}mgR\ \Rightarrow\ H_{\min}=2.7R=\boxed{1.35\,\mathrm{m}}\qquad\textbf{[0.5 pt]}
$$

**(c) Normal force at the bottom.** From $\tfrac{7}{10}mv^2=mgH$: $v^2=\tfrac{10}{7}g(2.7R)=\tfrac{27}{7}gR$. **\[0.5 pt\]** 
$$
N-mg=\frac{mv^2}{R}\ \Rightarrow\ N=mg\Big(1+\frac{27}{7}\Big)=\frac{34}{7}mg=\boxed{9.53\,\mathrm{N}}\qquad\textbf{[0.5 pt]}
$$

> [!warning] Where points are lost
>
> **Where points are lost:** forgetting the rotational energy in (b) (gives 2.5$R$ again); saying "friction wastes energy"; using $v=0$ at the top.
>

## Problem 2 Capacitor-powered rail launcher \[6\]

**(a)** At $t=0$ the rod is at rest, so there is no back-EMF: $I_0=U_0/R=\boxed{100\,\mathrm{A}}$. **\[0.5 pt\]**
$F_0=BI_0L=0.50\cdot100\cdot0.20=10\,\mathrm{N}$, so $a_0=F_0/m=\boxed{100\,\mathrm{m/s^2}}$. **\[0.5 pt\]**

**(b)** The moving rod produces an EMF $BLv$ that opposes the capacitor voltage: 
$$
I=\frac{Q/C-BLv}{R}.
$$
 The current stops when $BLv_f=Q_f/C$: the rod's EMF exactly balances the (partly discharged) capacitor. **\[0.5 pt\]**
Impulse: $m\,dv=BLI\,dt=-BL\,dQ$, so integrating from start to end 
$$
mv_f=BL(Q_0-Q_f)=BL\,(CU_0-CBLv_f)\qquad\textbf{[1 pt]}
$$
 
$$
v_f=\frac{BLCU_0}{m+B^2L^2C}\qquad\textbf{[0.5 pt]}\qquad =\frac{0.10\cdot10\cdot5.0}{0.10+0.10}=\boxed{25\,\mathrm{m/s}}\qquad\textbf{[0.5 pt]}
$$
 $R$ does not appear: resistance only sets how fast the rod gets there, not where it ends.

**(c)** With $k\equiv B^2L^2C$: 
$$
\eta=\frac{\tfrac12mv_f^2}{\tfrac12CU_0^2}=\frac{mk}{(m+k)^2}\qquad\textbf{[0.5 pt]}
$$
 Since $(m+k)^2-4mk=(m-k)^2\ge0$, we get $\eta\le\tfrac14$. **\[0.5 pt\]**
Maximum when $m=B^2L^2C$. **\[0.25 pt\]** Here $B^2L^2C=0.25\cdot0.04\cdot10=0.10\,\mathrm{kg}=m$, so $\eta=25\%$: $31.25\,\mathrm{J}$ of $125\,\mathrm{J}$. **\[0.25 pt\]**
Check: the capacitor keeps $\tfrac12C(BLv_f)^2=31.25\,\mathrm{J}$ ($U_f=2.5\,\mathrm{V}$), and $62.5\,\mathrm{J}$ becomes heat.

**(d)** Let $u=Q/C-BLv$ be the net EMF. Then 
$$
\frac{du}{dt}=-\frac{I}{C}-BL\frac{BLI}{m}=-\frac{u}{R}\Big(\frac1C+\frac{B^2L^2}{m}\Big)\qquad\textbf{[0.5 pt]}
$$
 so $u$ (and the current) decays exponentially with 
$$
\tau=\frac{RmC}{m+B^2L^2C}=\frac{0.050\cdot0.10\cdot10}{0.20}=\boxed{0.25\,\mathrm{s}},\qquad v(t)=v_f\big(1-e^{-t/\tau}\big)\qquad\textbf{[0.5 pt]}
$$

> [!warning] Where points are lost
>
> **Where points are lost:** using energy conservation for $v_f$ (wrong: heat is lost; momentum/impulse is the tool); forgetting that the capacitor does not fully discharge; no proof of the 25% limit.
>

## Problem 3 Research paper: Muon $g-2$ \[8\]

**(a) Magic momentum.** $a_\mu=\dfrac{1}{\gamma^2-1}\Rightarrow\gamma=\sqrt{1+1/a_\mu}=\boxed{29.30}$ **\[0.5 pt\]** 
$$
p=mc\sqrt{\gamma^2-1}=\frac{mc}{\sqrt{a_\mu}}=\frac{105.66\,\mathrm{MeV}}{\sqrt{1.16592\times10^{-3}}}\,\frac1c=\boxed{3.094\,\mathrm{GeV}/c}\qquad\textbf{[0.5 pt]}
$$
 Paper: $R_0=7.112\,\mathrm{m}$. From $p=eBR$: 
$$
B=\frac{p}{eR}=\frac{3.094\times10^{9}\,\mathrm{eV}/c}{c\cdot7.112\,\mathrm{m}}=\boxed{1.451\,\mathrm{T}}\quad\text{(paper: 1.45 T)}\qquad\textbf{[0.5 pt]}
$$
 At $5.0\,\mathrm{T}$ the magic momentum is unchanged (it depends only on $a_\mu$): $R=p/(eB)=\boxed{2.06\,\mathrm{m}}$, and $f_a\propto B$: $f_a=229.1\,\mathrm{kHz}\times\frac{5.0}{1.451}=\boxed{789\,\mathrm{kHz}}$. **\[0.5 pt\]**

**(b) Counting time.** $\gamma\tau=29.30\times2.197\,\mathrm{\mu s}=64.4\,\mathrm{\mu s}$ (paper Eq. 3). **\[0.25 pt\]**
Alive at $30\,\mathrm{\mu s}$: $e^{-30/64.4}=\boxed{63\%}$. **\[0.25 pt\]**
$f_a=a_\mu eB/(2\pi m_\mu)=229.1\,\mathrm{kHz}$ (Table II: 229 077 Hz), $T_a=4.365\,\mathrm{\mu s}$. **\[0.25 pt\]**
$(300-30)/4.365=61.9$, so $\boxed{61}$ complete oscillations. **\[0.25 pt\]**

**(c) Why protons.** 
$$
\frac{\omega_a}{\omega_p}=\frac{a_\mu eB/m_\mu}{2\mu'_pB/\hbar}=a_\mu\,\frac{e\hbar}{2m_e}\cdot\frac{m_e}{m_\mu}\cdot\frac{1}{\mu'_p}=a_\mu\,\frac{\mu_B}{\mu'_p}\,\frac{m_e}{m_\mu}\qquad\textbf{[0.5 pt]}
$$
 
$$
\Rightarrow\ a_\mu=\frac{\omega_a}{\omega_p}\cdot\frac{\mu'_p}{\mu_B}\cdot\frac{m_\mu}{m_e}\quad\text{(Eq. 2)}\qquad\textbf{[0.25 pt]}
$$
 $B$ cancels: both frequencies are measured in the same field, and a ratio of frequencies can be measured to ppb while tesla cannot. **\[0.25 pt\]**
Table II, noRF: $\mathcal R'_\mu=(370\,730\,000+43)\times10^{-11}=0.003\,707\,300\,43$. **\[0.25 pt\]**
Ref. \[33\]: $\mu'_p/\mu_B=1.520\,993\,1551\times10^{-3}$, $m_\mu/m_e=206.768\,2827$. **\[0.25 pt\]** 
$$
a_\mu=0.003\,707\,300\,43\times1.520\,993\,1551\times10^{-3}\times206.768\,2827=\boxed{1.165\,920\,56\times10^{-3}}\qquad\textbf{[0.25 pt]}
$$
 Table III, noRF: $1\,165\,920\,563\times10^{-12}$. Agrees. **\[0.25 pt\]**

**(d) Statistics.** Statistical error $\propto1/\sqrt N$. **\[0.25 pt\]** Table IV: noRF $86.0\times10^9$, xyRF6 $39.1\times10^9$ positrons; Table III noRF stat $=212\times10^{-12}$: 
$$
\sigma_{\text{xyRF6}}=212\sqrt{\frac{86.0}{39.1}}=\boxed{314\times10^{-12}}\quad\text{vs. 324 in Table III (within 3\%)}\qquad\textbf{[0.5 pt]}
$$
 Run-4/5/6: $114\,\mathrm{ppb}$ with $222.2\times10^9$ positrons. For $50\,\mathrm{ppb}$: 
$$
N=222.2\times10^{9}\Big(\frac{114}{50}\Big)^2=\boxed{1.16\times10^{12}}\ \text{positrons}\ (\approx5.2\times\text{Run-4/5/6})\qquad\textbf{[0.5+0.25 pt]}
$$

**(e) Electric-field correction.** Table I: $C_e=347\,\mathrm{ppb}$; Table IV: $n=0.108$; $\beta\approx1$. 
$$
\langle x^2\rangle=\frac{C_eR_0^2}{2n(1-n)\beta^2}=\frac{347\times10^{-9}\cdot(7.112)^2}{2\cdot0.108\cdot0.892}=9.1\times10^{-5}\,\mathrm{m^2}\qquad\textbf{[0.25 pt]}
$$
 
$$
x_{\text{rms}}=\boxed{9.5\,\mathrm{mm}},\qquad \frac{\sigma_p}{p}=\frac{(1-n)\,x_{\text{rms}}}{R_0}=\boxed{0.12\%}\qquad\textbf{[0.5+0.25 pt]}
$$
 The paper says "about a 0.1% relative width": consistent. **\[0.25 pt\]**
Why $(\Delta p)^2$: at the magic momentum the coefficient $\big(a_\mu-\frac1{\gamma^2-1}\big)$ is zero and grows in proportion to $\Delta p$; the radial electric field felt by the muon grows in proportion to $x\propto\Delta p$. The product is $\propto(\Delta p)^2$, so the first-order effect vanishes. That is the whole point of choosing the magic momentum. **\[0.25 pt\]**

> [!warning] Where points are lost
>
> **Where points are lost:** reading Table II offsets without adding them back; mixing ppb with $10^{-12}$ (they differ by the factor $a_\mu$); quoting an answer without saying where in the paper the number came from.
>

## Score sheet

| Problem         | Max | Yours | Points lost to (careless / didn't know / time) |
|:----------------|:----|:------|:-----------------------------------------------|
| 1 Loop          | 4   |       |                                                |
| 2 Rail launcher | 6   |       |                                                |
| 3 Muon $g-2$    | 8   |       |                                                |
| Total           | 18  |       |                                                |

> [!tip] How to use the result
>
> **How to use the result.** Every point marked "careless" is a habit to fix before the real round: units, a missing law, an unboxed answer. Every point marked "didn't know" is one topic to reread tonight, and nothing more. Points lost to "time" mean the order or pacing needs changing: take Problem 2's hardest part last.
>
