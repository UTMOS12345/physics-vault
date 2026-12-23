---
tags: [project, optics, spectroscopy]
status: planned
---

Build a spectrometer from a DVD, a cardboard box and a phone camera, calibrate it, and measure real wavelengths. Physics: [[Optics lesson]] (gratings) and [[Quantum lesson]] (where spectral lines come from).

## How it works

![[lesson_projects-fig1.png]]

1. A narrow slit lets in a thin line of light.
2. The DVD's track is a spiral with spacing $d = 0.74\,\mu\mathrm m$ (CD: $1.6\,\mu\mathrm m$). That makes it a **diffraction grating**.
3. Each colour leaves at its own angle:

$$
\boxed{d\sin\theta = m\lambda}
$$

4. The camera records the spread-out colours: the **spectrum**.

For a DVD, first order ($m = 1$):

| Light | $\lambda$ (nm) | $\theta$ |
|:--|:--|:--|
| violet laser | 405 | $33.2^\circ$ |
| mercury blue (fluorescent lamp) | 436 | $36.1^\circ$ |
| green laser | 532 | $46.0^\circ$ |
| mercury green (fluorescent lamp) | 546 | $47.6^\circ$ |
| red laser | 650 | $61.4^\circ$ |
| hydrogen H-alpha | 656 | $62.4^\circ$ |

Second order would need $\sin\theta = 2\lambda/d > 1$ for visible light, so a DVD shows only one order. That keeps the picture clean. A CD shows several overlapping orders but spreads the colours less per order.

## Build

- Peel the reflective layer off a piece of DVD with tape (it splits into two layers; use the clear one). Or use it as a reflection grating without peeling.
- Box with a slit (two razor blades or pieces of foil, gap about $0.2$–$0.5\,\mathrm{mm}$) at one end, the DVD piece at the other, tilted so the first order goes into the phone camera.
- Fix everything with tape so nothing moves after calibration.

## Calibrate, then measure

1. **Calibrate:** photograph a fluorescent lamp. It contains mercury, which gives sharp lines at $436$ and $546\,\mathrm{nm}$ (and europium phosphor near $611\,\mathrm{nm}$). Read their pixel positions in the photo.
2. Fit a line: pixel position → wavelength (a straight line is good enough over a small range; with three lines you can check it).
3. **Measure:** sunlight (dark Fraunhofer lines, e.g. sodium near $589\,\mathrm{nm}$), LEDs (wide bands, not lines), laser pointers (check the label), a candle or gas flame, a sodium street lamp.
4. Use free software: plot the brightness along the spectrum from the photo (Python with an image library, or an app such as Theremino Spectrometer or Spectral Workbench).

## Resolution

A grating with $N$ illuminated lines resolves $\Delta\lambda = \lambda/(mN)$. A $1\,\mathrm{mm}$ wide beam on a DVD covers $N \approx 1350$ tracks, so in principle $\Delta\lambda \approx 0.4\,\mathrm{nm}$. In practice the slit width and the camera blur limit you to about $1$–$3\,\mathrm{nm}$. So the sodium doublet ($589.0$ and $589.6\,\mathrm{nm}$) will look like one line, but every line in the table above is easy to measure.

## What to write up

- The spectrum of every source, labelled with measured wavelengths and uncertainties.
- A calibration plot.
- Comparison of measured vs known wavelengths: how far off, and why.
- One "real" result: e.g. measure the laser wavelength and compare with the label, or identify the gas in an unknown lamp.
