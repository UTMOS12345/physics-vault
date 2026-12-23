---
tags: [lesson, optics]
---

Optics in two layers. **Ray optics** works when everything is much bigger than the wavelength (lenses, mirrors, prisms). **Wave optics** takes over when slits and gaps are close to the wavelength (interference, diffraction, gratings).

## 1. Light slows down in matter

$$
n = \frac{c}{v}\qquad(\text{air } 1.00,\ \text{water } 1.33,\ \text{glass } \approx1.5)
$$

The frequency stays the same when light enters glass; the speed and the wavelength drop: $\lambda_{\text{glass}} = \lambda_0/n$.

## 2. Snell's law, derived

**Fermat's principle:** light takes the path of least time.

Light goes from $A$ (in medium 1, height $a$ above the boundary) to $B$ (in medium 2, depth $b$ below), crossing the boundary at position $x$. The horizontal distance between $A$ and $B$ is $d$. Time:

$$
t(x) = \frac{\sqrt{a^2+x^2}}{v_1} + \frac{\sqrt{b^2+(d-x)^2}}{v_2}
$$

Set $dt/dx = 0$:

$$
\frac{x}{v_1\sqrt{a^2+x^2}} = \frac{d-x}{v_2\sqrt{b^2+(d-x)^2}}
\quad\Rightarrow\quad \frac{\sin\theta_1}{v_1} = \frac{\sin\theta_2}{v_2}
$$

Multiply both sides by $c$:

$$
\boxed{n_1\sin\theta_1 = n_2\sin\theta_2}
$$

**Total internal reflection.** Going from dense to less dense ($n_1 > n_2$), the refracted ray bends away from the normal. At the critical angle it skims the surface ($\theta_2 = 90^\circ$):

$$
\sin\theta_c = \frac{n_2}{n_1}\qquad(\text{glass to air: } \theta_c = 41.8^\circ)
$$

Beyond $\theta_c$ all the light reflects. Optical fibres use this.

## 3. Thin lenses and mirrors

![[lesson_optics-fig1.png]]

Three easy rays from the top of the object:

1. Parallel to the axis → through the far focus $F'$.
2. Through the centre of the lens → straight on.
3. Through the near focus $F$ → parallel to the axis.

Where they meet is the image. The equations (real distances positive):

$$
\boxed{\frac{1}{d_o} + \frac{1}{d_i} = \frac1f,\qquad m = -\frac{d_i}{d_o}}
$$

- Converging lens: $f > 0$. Diverging lens: $f < 0$.
- $d_i > 0$: real image on the far side (you can put it on a screen). $d_i < 0$: virtual image on the object's side (you look through the lens).
- $m < 0$: the image is upside down.
- Mirror: $f = R/2$, concave $f > 0$.
- Lensmaker: $\dfrac1f = (n-1)\Big(\dfrac1{R_1} - \dfrac1{R_2}\Big)$.
- Power in dioptres: $D = 1/f$ with $f$ in metres. Two thin lenses in contact: $D = D_1 + D_2$.

**Worked:** object $30\,\mathrm{cm}$ from a lens with $f = 10\,\mathrm{cm}$:

$$
\frac1{d_i} = \frac1{10} - \frac1{30} = \frac{2}{30}\ \Rightarrow\ d_i = 15\,\mathrm{cm},\qquad m = -\frac{15}{30} = -0.5
$$

Real, upside down, half size. Object inside $f$ (say $d_o = 5\,\mathrm{cm}$): $1/d_i = 1/10 - 1/5 = -1/10$, so $d_i = -10\,\mathrm{cm}$, $m = +2$: a magnifying glass.

## 4. Wave optics: interference

Two waves meet. Same phase → they add (bright). Half a wavelength out of step → they cancel (dark). Everything comes from the **path difference** $\Delta$:

$$
\Delta = m\lambda\ \ (\text{bright}),\qquad \Delta = \big(m+\tfrac12\big)\lambda\ \ (\text{dark})
$$

**Double slit** (slits $d$ apart, screen at distance $L$). For a far screen the two rays are almost parallel, and the path difference is $d\sin\theta$:

$$
d\sin\theta = m\lambda,\qquad \text{fringe spacing } \Delta y = \frac{\lambda L}{d}
$$

Worked: $\lambda = 600\,\mathrm{nm}$, $d = 0.20\,\mathrm{mm}$, $L = 1.5\,\mathrm m$: $\Delta y = 4.5\,\mathrm{mm}$.

**Diffraction grating** (many slits, spacing $d$): the same formula, but the bright lines become very sharp. A CD ($d = 1.6\,\mu\mathrm m$) or DVD ($d = 0.74\,\mu\mathrm m$) works as one. This is your [[Project - DVD spectrometer|spectrometer project]].

**Single slit** of width $a$: dark at $a\sin\theta = m\lambda$ ($m = 1, 2, \dots$). The central bright band is twice as wide as the others.

**Resolution limit** of a lens or telescope of diameter $D$: $\theta_{\min} \approx 1.22\,\lambda/D$.

**Thin films** (soap, oil): reflection off a denser medium flips the phase by half a wavelength. For a soap film in air (one flip): bright reflection when $2nt = \big(m+\tfrac12\big)\lambda$.

> [!warning] Traps
> - Use the wavelength *in the medium* ($\lambda_0/n$) for path differences inside glass or water.
> - Count the phase flips on reflection before using any thin-film formula.
> - $\sin\theta \approx \tan\theta \approx \theta$ only for small angles. A DVD grating gives angles near $45^\circ$: use the exact formula.
