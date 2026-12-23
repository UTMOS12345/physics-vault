---
tags: [project, particle-physics, relativity]
status: planned
---

**CosmicWatch** is an open-source desktop muon detector designed at MIT and Poland's National Centre for Nuclear Research (Spencer Axani and collaborators). The name means "watching cosmic rays": it is a detector, not a clock or an atomic watch. The parts cost about \$100 and it fits in your hand. Physics: [[Relativity lesson]] (why the muons reach you at all) and the muon itself from [[Muon g-2 - the basics explained]].

## Where the muons come from

1. **Cosmic rays** (mostly protons from the Sun, supernovae and beyond) hit the top of the atmosphere at very high energy.
2. Collisions with nitrogen and oxygen nuclei, about $15\,\mathrm{km}$ up, make showers of **pions**.
3. Charged pions decay in about $26\,\mathrm{ns}$: $\pi^+ \to \mu^+ + \nu_\mu$ and $\pi^- \to \mu^- + \bar\nu_\mu$.
4. The muons fly down at $v \approx 0.998c$. Without time dilation almost none would survive the trip (lifetime $2.2\,\mu\mathrm s$, only about $660\,\mathrm m$ of travel). With $\gamma \approx 16$ about a quarter arrive (worked in the [[Relativity lesson]]).

At sea level about **one muon passes through each square centimetre every minute** (for a horizontal surface). Most other cosmic particles are absorbed in the air; muons get through because they are heavy (no big radiation losses) and do not feel the strong force.

## How the detector sees one

1. **Plastic scintillator** (a $5\times5\times1\,\mathrm{cm}$ block). A muon passing through ionizes the plastic and loses about $2\,\mathrm{MeV}$ per cm. The plastic turns part of that energy into a flash of blue light (thousands of photons).
2. **SiPM** (silicon photomultiplier): an array of tiny photodiodes biased just above breakdown. Each photon can trigger an avalanche, so a flash of light becomes a measurable current pulse.
3. **Electronics:** an amplifier and peak detector stretch the pulse, and a microcontroller (an Arduino Nano in v2, a Raspberry Pi Pico in the newer v3X) measures its height and records the time.
4. Output: a list of events with time stamps and pulse sizes, over USB or to an SD card.

**Coincidence mode:** stack two detectors and count only events that hit both within a few microseconds. Random background (radioactivity in the room, noise in the SiPM) rarely hits both at once, so the coincidence rate is almost pure muons.

## Experiments you can actually do

| Experiment | What you expect | Physics |
|:--|:--|:--|
| Rate vs angle (tilt the stacked pair) | rate $\propto\cos^2\theta$ from vertical | muons from the side travel through more air |
| Rate vs altitude (plane, mountain) | rate grows strongly with height | fewer muons decayed or absorbed |
| Rate underground (metro, basement) | rate drops | rock absorbs them; estimate the depth in "metres of water equivalent" |
| Rate vs time and air pressure | small drops when pressure rises | more air above = more absorption |
| Pulse-height spectrum | a peak (Landau distribution) | energy loss of minimum-ionizing particles |
| Poisson statistics | counts per minute follow a Poisson distribution | randomness of independent events |

Each counting experiment has a statistical error of $\sqrt N$ counts, so you need long runs: $N = 10\,000$ counts gives $1\%$ precision.

## Plan

1. Get the design files, parts list and build manual from the CosmicWatch GitHub (the v2 repository is `spenceraxani/CosmicWatch-Desktop-Muon-Detector-v2`; the 2025 v3X version has its own repository, linked from its paper, arXiv:2508.12111). The SiPM and the scintillator usually have to be ordered from abroad.
2. Order the PCBs, SiPM and scintillator. The manual is step-by-step soldering; the v2 paper says a beginner needs about four hours.
3. Run it for a day on your desk, then start one experiment from the table.
4. Write it up like a paper: setup, method, data with error bars, comparison with expectation.
