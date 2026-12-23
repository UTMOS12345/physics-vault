---
tags: [g-2, research-paper]
---

## Why protons

Measuring a field in tesla to a part per billion is impossible directly. But a proton in a field precesses too (NMR). Its spin-$\frac12$ has two energy levels separated by $2\mu'_pB$, so 
$$
\hbar\,\omega_p=2\mu'_pB\qquad\Rightarrow\qquad f_p=42.576\,\mathrm{MHz/T}\times B\ \ (\text{shielded protons in water}).
$$
 Frequencies can be counted to ppb. The prime means "shielded": the protons sit in water molecules whose electrons screen them slightly. The paper uses a spherical water sample at $T_r=25\,^\circ$C.

**Check with the paper:** Table II, noRF: $\tilde\omega'_p/2\pi=61\,790\,900+20.0=61\,790\,920\,\mathrm{Hz}$, so $B=61\,790\,920/42.576\times10^6=1.4513\,\mathrm{T}$, the same field we got from $p=eBR$.

## The measurement chain (page 3 and page 6)

![[g2-fig4.png]]

**Fig. 2** shows step 5: white contour lines of the field (in ppm) laid over the measured muon distribution. The field varies by about $\pm1$ ppm across the 45 mm storage region, so the field "seen by the muons" must be weighted by where they are. A tilde in $\tilde\omega'_p$ means exactly this muon weighting.

**Kicker transients.** The fast kicker pulse induces eddy currents (Faraday/Lenz) in nearby conductors. They were measured with two magnetometers based on Faraday rotation of laser light in terbium gallium garnet crystals: the light's polarization turns by an angle proportional to $B$.

---
[[05 Seeing the spin - parity violation and the wiggle|← previous]]  ·  [[Muon g-2 paper from zero|Index]]  ·  [[07 Putting it together - Eqs. (1) and (2) and the corrections|next →]]
