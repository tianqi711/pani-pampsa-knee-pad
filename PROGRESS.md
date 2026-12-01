# Project progress and design decisions

This record summarizes the knee-pad discussion and available local artifacts. It distinguishes proposed design choices, visualization work and unresolved validation. It is not a laboratory notebook or a verbatim conversation export.

## 1. Material concept

- Explored a PANI–PAMPSA polymer strip concept informed by the user's papers and discussion of shear-rate-dependent stiffening.
- Discussed aqueous PAMPSA, oxidative aniline polymerization with APS, complex formation, film casting/conditioning and strip cutting.
- Added a fabrication explanation to the website. Exact formulation and conditions must be taken from the relevant paper and Supporting Information; the chat summary is not a complete synthesis protocol.

## 2. Original knee-wrap concept

- Built a layered arrangement of polymer strips, gauze/pad, curved patellar tape, diagonal X-shaped tape and horizontal wraps.
- Developed early procedural mesh generation in Python, GLB exports and Blender working files.
- Progressed from a simplified leg proxy to a cropped/aligned scanned leg, textures, color-coded tape types, rotation, layer visibility, close-up views and exploded assembly.
- Distinguished horizontal, X-shaped and patellar taping with separate colors and English labels.

## 3. Interactive website

- Added visible design-note imagery next to the model.
- Added assembly controls and revised tape animations to suggest wrapping rather than simple lateral translation.
- Added football impact demonstrations, material-response illustrations for PANI–PAMPSA and foam, and comparison content.
- Reordered impact, material-structure animation and comparison content so the demonstrations can be viewed together more clearly.
- Added joint and individual playback controls for the material illustrations.
- Organized the right side into expandable sections: 1.1 Impact & comparison, 1.2 Strip placement & sizing, 1.3 Research & fabrication, and 1.4 Beta design comparison.

## 4. Beta design

- Removed the X-shaped outer wrapping from Beta while retaining the curved patellar wrap.
- Put the polymer between an inner and outer pad.
- Increased overlapping horizontal bands to seven to cover the main knee region.
- Added a compact Beta entry that expands into the main model area and can return to the original model.
- Made the Beta window show its dedicated comparison content on the right; removed the unnecessary collapsible navigation header in the expanded Beta reading view.
- Discussed retention, slippage, coverage, bending comfort, layer stability and assembly trade-offs. Any claimed benefit still needs physical testing.

## 5. Strip layout and fit revisions

- Clarified that the default is **six separate strips arranged around a hexagonal outline**, with gaps at the corners; the strips are not solid hexagonal tiles and do not join end-to-end.
- Applied the spaced hexagonal arrangement to original and Beta visualizations.
- Iterated on strip/pad containment and leg conformity, pad-to-skin intersections, tape-to-pad clipping and horizontal-band fit.
- Addressed background model visibility behind the expanded Beta window.
- Added a default-layout explanation beside the model and a Customize link for injury-specific placement.
- The conversation contains repeated fit complaints and visual fixes; this record does not treat those iterations as proof that every view or animation is free of intersection artifacts.

## 6. Customization and comparisons

- Added proposed strip positioning for different knee regions/injury scenarios, including MCL/LCL and patellar-tendon examples.
- Discussed reference male/female knee measurements and strip sizing. These are prototype planning inputs, not tested protection prescriptions.
- Compared the concept with conventional foam/cushioned knee pads and discussed comfort, mass, adjustability and targeted placement.
- The draft 250 g to 150 g comparison corresponds to a 40% mass difference, but is not documented here as a verified prototype measurement.
- The geometry and animations illustrate a design hypothesis; they do not establish prevention of ligament injury or equivalence to a certified knee protector.

## 7. Interactive cover

- First implemented a cartoon football player and clickable ball.
- Clicking the ball starts an impact sequence and “Ahh, my knee!” reaction; “Save him” opens a door and enters the existing website.
- Replaced the flat cartoon art with photographic-style generated artwork of an older football player on a grass pitch.
- Added ball shading, rotation, travel and rebound, a two-pose reaction transition and a revised door animation. This is image-based browser animation, not continuous photorealistic 3D character simulation.

## 8. Source and export milestones

- Early model/presentation files have local timestamps beginning in early November 2026.
- The preserved local website Git history spans November 5–12, 2026, with the available head `ecaca3d0ab0b0aab6cf1e240ebad089f6dc9f9bf`.
- Standalone website exports and user-edited AS Computer Science / College Application variants are preserved separately.
- On December 1, 2026, the available local source, model assets, earlier versions and Git-history bundle were collected with a hash inventory.
- This GitHub consolidation preserves those artifacts and adds this progress record. It does not pretend that today's upload commits were made on the original development dates.

## 9. Remaining work

- Identify which recent user deletions should define the final website and reconcile the preserved variants.
- Inspect original and Beta models from front, back, side and assembly states for remaining clipping.
- Validate strip geometry, film thickness, retention, sweat/heat durability, repeated impact response and comfort with material and assembled-prototype tests.
- Keep molecular/mechanical evidence separate from clinical protection claims; verify references and quantitative claims before external presentation.
- A complete design log would require the original papers, experimental records and an explicit conversation export; those are not included by this source upload.
