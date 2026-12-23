---
tags: [project, particle-physics]
status: idea
---

A cloud chamber makes the paths of charged particles visible as thin lines of mist. You can see cosmic muons, electrons and alpha particles with your own eyes. It pairs well with the [[Project - CosmicWatch muon detector|CosmicWatch]]: one counts muons, the other shows them.

## The physics

1. **Supersaturated vapour.** Felt soaked in isopropyl alcohol (90%+) sits at the warm top of a closed tank. The alcohol evaporates and sinks toward the cold bottom, which sits on dry ice ($-78.5^\circ\mathrm C$). Just above the bottom there is a layer where the air holds more vapour than it "should" at that temperature: it is **supersaturated** and ready to condense, but needs something to start the droplets.
2. **Ionization.** A fast charged particle knocks electrons off the air molecules along its path, leaving a trail of ions.
3. **Condensation.** Ions attract the polar alcohol molecules, so droplets grow on them. The trail of ions becomes a trail of tiny droplets you can see when lit from the side.

The track is like the contrail of a plane: you do not see the particle, you see what it left behind.

## Reading the tracks

| Track | Particle | Why it looks like that |
|:--|:--|:--|
| Long, thin, straight, crossing the whole chamber | muon (cosmic) | fast, heavy, loses little energy per cm, hardly deflected |
| Thin, wiggly, curly | electron (beta, or knocked out by a gamma) | light, so it gets knocked around by every collision |
| Short (a few cm), thick, straight | alpha particle (radon in the air, or a source) | heavy and doubly charged: ionizes densely and stops fast |
| A sharp kink in a track | a scattering or a decay | |

With a strong magnet under the chamber, tracks curve: $r = p/(qB)$. The direction of the curve gives the sign of the charge.

## Build

- A clear plastic or glass box (a fish tank or a large food container), upside down.
- Black felt glued inside the top (now the bottom is open), soaked with isopropyl alcohol.
- A black metal plate on a slab of dry ice (black so the white tracks stand out).
- A bright torch or LED strip shining in from the side, low, just above the plate.
- Wait 5–10 minutes for the supersaturated layer to form, then watch in a dark room.

> [!warning] Safety
> Dry ice burns skin: handle it with gloves or tongs. Use it in a ventilated room (it turns into CO$_2$ gas). Isopropyl alcohol is flammable: no flames nearby. If you get a radioactive source, follow its handling rules.

## A real measurement

Count the long straight tracks through a fixed area for 10 minutes and compare with the expected sea-level muon flux, about $1$ per $\mathrm{cm^2}$ per minute. The visible layer is thin and some tracks are missed, so you will see fewer: estimating that efficiency is part of the project.
