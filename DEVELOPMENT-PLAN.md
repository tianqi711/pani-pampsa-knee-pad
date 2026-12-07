# PANI–PAMPSA Knee Pad: 20-Step Development and Testing Plan

## Purpose and scope

Develop the existing original/Beta knee-pad demonstration into an accessible strip-layout editor that lets people explore and explain a design. The first editor is a visualization tool, not a diagnostic tool or a validated treatment recommendation system. It must preserve the existing models, research content and assembly controls.

Each step below has a user-facing goal, a concrete implementation deliverable, a user test and a completion gate. These are planned milestones, not claims of completed work. Recruit 3–5 consenting testers for formative usability sessions where practical; include at least one older adult for readability/input feedback and a technically experienced reviewer for data validation. A clinician or biomechanics reviewer is needed for injury-related content, not to certify protection through software testing. Do not collect identifiable health histories or ask testers to play through pain or wear an unvalidated device. Use fictional scenarios.

Record build/commit, browser/device, task outcome, observed difficulty, errors and changes after each session. Publish only de-identified findings with permission. Repeat a failed task after fixing its cause. Suggested commit messages identify real work as it happens; do not pre-create commits, backdate them or fabricate test results.

## 1. Establish the source-of-truth version

- **User goal:** Open a version that reflects the intended content rather than an outdated export.
- **Deliverable:** Compare the repository website with the AS Computer Science and College Application standalone versions. Ask the project owner which deletions and edits to retain. Document the chosen baseline and archive the alternatives without overwriting them.
- **User test:** The project owner checks a checklist of model controls, content sections, retained text and requested deletions in the selected build.
- **Pass criteria:** Every checklist item is explicitly accepted or recorded as unresolved; no unresolved content choice is silently merged. Baseline commit and run instructions are recorded.
- **Suggested commit:** `Document the approved project baseline`

## 2. Define one primary user and core task

- **User goal:** Understand what the editor is for and whether it meets their needs.
- **Deliverable:** Add a proposal defining the primary audience, a fictional use scenario, the core task (create and save a six-strip layout), exclusions and success measures. Keep expansion to other body parts outside the first release.
- **User test:** Three testers read the introduction and explain the tool's purpose in their own words.
- **Pass criteria:** All three identify it as design visualization and can name the core task; revise wording if anyone interprets it as diagnosis or guaranteed protection.
- **Suggested commit:** `Define editor users scope and acceptance criteria`

## 3. Set up a repeatable local run and test record

- **User goal:** Open the same working prototype on another computer.
- **Deliverable:** Provide local-server instructions, list required files, and add a test-report template with build, environment, task, expected result, observed result and evidence fields.
- **User test:** A tester who did not prepare the folder follows the README in Chrome and opens original and Beta views.
- **Pass criteria:** The tester launches the site within five minutes using the instructions alone, both models appear, and missing assets or console failures are documented and resolved.
- **Suggested commit:** `Add reproducible setup and test report template`

## 4. Introduce a structured layout data model

- **User goal:** Retain predictable strip settings across editing and saving.
- **Deliverable:** Define a versioned layout schema with strip IDs, model variant, surface coordinates, angle, length, width and units. Separate layout state from rendering. Define valid ranges based on model geometry, not claimed clinical efficacy.
- **User test:** A technical tester changes one strip's values, reloads the layout and compares the displayed values with the saved data.
- **Pass criteria:** All fields round-trip within documented numerical tolerance; duplicate IDs, missing fields and out-of-range values are rejected with understandable errors.
- **Suggested commit:** `Define versioned strip layout state`

## 5. Add a clear Customize entry and editing workspace

- **User goal:** Find the editor without searching through research sections.
- **Deliverable:** Add a visible Customize action beside the model, an editing panel and a clear return action. Show which model variant is active.
- **User test:** Three first-time testers receive only: “Find where you can change the polymer layout.”
- **Pass criteria:** Each reaches the editor within 30 seconds without coaching and can return to the main presentation without losing the selected model.
- **Suggested commit:** `Add the strip customization workspace`

## 6. Render the default spaced hexagonal layout

- **User goal:** Start with a recognizable, editable arrangement.
- **Deliverable:** Generate six separate strips following a hexagonal outline, with visible corner gaps, inside the pad boundary. Explain that this is the default design arrangement; do not claim proven maximum mobility or all-direction protection.
- **User test:** Testers rotate front and side views and describe whether the arrangement contains separate strips or one solid tile.
- **Pass criteria:** All testers identify six separate strips; geometry checks confirm no strip exceeds the permitted pad surface in either model.
- **Suggested commit:** `Generate the spaced hexagonal default layout`

## 7. Implement strip selection and inspection

- **User goal:** Know exactly which strip they are editing.
- **Deliverable:** Add hit testing, a selection outline, a unique strip label and a property panel. Distinguish selecting a strip from rotating the camera.
- **User test:** Three testers select a named strip, rotate the model and select a different strip.
- **Pass criteria:** Each completes five selections with no unintended strip edits; the outline and property panel always refer to the same strip.
- **Suggested commit:** `Add strip selection and property inspection`

## 8. Implement surface-constrained dragging

- **User goal:** Move a strip to a chosen location without leaving it floating in space.
- **Deliverable:** Map pointer movement to the permitted pad surface, with an explicit drag mode and camera-control separation. Keep a valid position when the pointer leaves the model.
- **User test:** Testers move a strip toward three fictional target markers, including one near the pad edge, and then rotate to inspect it.
- **Pass criteria:** All target tasks complete without camera/drag confusion after the initial instruction; automated geometry checks confirm the strip remains attached and within bounds.
- **Suggested commit:** `Constrain strip dragging to the pad surface`

## 9. Add angle controls

- **User goal:** Adjust strip direction precisely and predictably.
- **Deliverable:** Add an angle slider, numeric input and small increment controls with units. Reproject the entire strip to the surface after rotation.
- **User test:** Testers set a selected strip to 30 degrees, then 60 degrees, and inspect the result from the side.
- **Pass criteria:** Displayed and saved angles match the entered values within 0.1 degree; the strip remains contained and fitted after every tested rotation.
- **Suggested commit:** `Add strip angle editing`

## 10. Add strip size and count controls

- **User goal:** Explore different strip dimensions and arrangements.
- **Deliverable:** Add length/width controls, Add strip, Duplicate and Delete. Display millimetres consistently; document the visualization's physical scale and permitted geometric limits.
- **User test:** Testers duplicate a strip, change its dimensions, delete the duplicate and explain the units shown.
- **Pass criteria:** All complete the task without modifying the original unintentionally; invalid dimensions cannot be saved and no zero-area or duplicate-ID strips are created.
- **Suggested commit:** `Add strip dimensions and count controls`

## 11. Add fit and overlap feedback

- **User goal:** Understand why a layout cannot be placed where requested.
- **Deliverable:** Detect pad-boundary violations, strip overlap and layer intersections. Explain whether each is blocked or merely flagged. Use text/icons as well as color. Label these as geometric checks rather than protection scores.
- **User test:** Testers deliberately try one out-of-bounds position and one overlapping arrangement, then correct each using the feedback.
- **Pass criteria:** Every seeded violation is detected; all testers understand the correction and none interpret the feedback as clinical approval.
- **Suggested commit:** `Explain layout boundary and overlap checks`

## 12. Add undo, redo and reset

- **User goal:** Experiment without losing a usable layout.
- **Deliverable:** Track discrete editing actions, add undo/redo, and provide a clearly labelled reset-to-default action. Confirm reset only when it would discard unsaved changes.
- **User test:** Testers move, rotate and delete strips, undo all three actions, redo them, then reset.
- **Pass criteria:** Serialized layouts exactly match the expected states at every checkpoint; reset returns the correct active variant's default without affecting the other variant.
- **Suggested commit:** `Add layout undo redo and reset`

## 13. Save, reload and export layouts

- **User goal:** Continue work later and share the same arrangement.
- **Deliverable:** Add local saving and a downloadable versioned JSON layout. Support file import with validation. Explain that local saves stay in that browser and may be cleared.
- **User test:** Testers create a layout, reload the page, restore it, export it and import it in a second browser session. A technical tester supplies malformed and unsupported-version files.
- **Pass criteria:** Valid layouts preserve every strip property within declared tolerance; invalid imports leave the existing layout unchanged and show an actionable error.
- **Suggested commit:** `Add layout persistence and JSON exchange`

## 14. Apply the editor consistently to original and Beta

- **User goal:** Compare the two assemblies using intentional layouts.
- **Deliverable:** Keep original/Beta layout state separate, provide explicit copy-layout behavior if supported, and ensure strips remain between the intended layers. Preserve Beta's inner pad, polymer, outer pad, patellar wrap and seven horizontal bands.
- **User test:** Testers edit original, switch to Beta, edit Beta and return. They toggle each pad/wrap layer and inspect front, back and side views.
- **Pass criteria:** No edit leaks between variants; layer order and selected visibility settings behave as documented; no visible floating or clipping remains in the predefined camera test set.
- **Suggested commit:** `Integrate customization with original and Beta models`

## 15. Update assembly animation for edited layouts

- **User goal:** See how their own design fits into the assembly sequence.
- **Deliverable:** Make assembly/exploded states use current layout data. Show a wrapping progression rather than simply translating fully formed bands sideways. Handle interruption and repeated playback.
- **User test:** Testers play, interrupt, restart and finish assembly after changing strip positions. They compare the final arrangement with the editor view.
- **Pass criteria:** All final strip positions match saved layout state; repeated playback does not duplicate meshes, change layout data or leave controls unusable.
- **Suggested commit:** `Animate assembly from the current strip layout`

## 16. Separate scientific evidence from illustration

- **User goal:** Understand what the animation demonstrates and what has actually been measured.
- **Deliverable:** Link mechanism statements to exact paper sections/figures. Distinguish molecular simulation, prototype observations and proposed device benefits. Explain that 0.1 ns can follow from 100% strain at 10^10 s^-1, not a measured full-pad response time; do not equate animation duration with physical timing.
- **User test:** Three testers answer: “Does this animation measure how quickly the complete knee pad protects a knee?” and identify the source for the molecular mechanism.
- **Pass criteria:** All answer no and locate the supporting source. Each quantitative claim is either traceable to evidence or explicitly labelled as an unverified estimate/proposal.
- **Suggested commit:** `Clarify simulation evidence and animation timing`

## 17. Review injury-specific guidance and custom presets

- **User goal:** Explore examples without mistaking a preset for treatment advice.
- **Deliverable:** Label existing injury-related layouts as illustrative examples; document the evidence supporting conventional taping separately from evidence for this polymer arrangement. Ask a qualified clinician/biomechanics reviewer to review the scope and wording when available.
- **User test:** Use fictional pain-location and diagnosed-condition scenarios. Testers explain what the site can and cannot recommend and how to return to free editing.
- **Pass criteria:** No tester interprets a pain marker as a diagnosis or a preset as guaranteed protection. Record reviewer comments and unresolved evidence gaps; do not claim reviewer approval if no review occurred.
- **Suggested commit:** `Review and label injury-specific layout examples`

## 18. Improve accessibility and smaller-screen interaction

- **User goal:** Edit a layout using readable controls and more than one input method.
- **Deliverable:** Add keyboard-accessible selection and property controls, visible focus, descriptive labels, reduced-motion behavior, touch-sized targets and responsive panels. Provide numeric controls as an alternative to dragging.
- **User test:** Include an older adult in a readability session, a keyboard-only walkthrough and a phone/tablet task to select, move through controls, rotate and save a strip.
- **Pass criteria:** Core tasks can be completed without pointer dragging or horizontal page scrolling; no focus trap exists, focus is visible, controls remain legible at 200% zoom, and reduced-motion mode avoids nonessential animation.
- **Suggested commit:** `Improve editor keyboard touch and readable layouts`

## 19. Run end-to-end regression and performance tests

- **User goal:** Complete the full workflow reliably on supported devices.
- **Deliverable:** Create a regression checklist covering entry/skip, original/Beta switching, customization, undo/redo, saving/import, layer visibility, assembly, material playback and research links. Record an actual Chrome and one other-browser run, plus a smaller-screen run. Measure load and interaction performance on named hardware.
- **User test:** Three new testers independently create a six-strip design, correct a placement error, save it and reopen it. Record completion time, assistance and defects.
- **Pass criteria:** All complete the core task within five minutes with no blocking error or lost layout. On the documented reference device, property changes visibly respond within 200 ms and interaction targets at least 30 FPS during editing; if these targets fail, optimize and rerun rather than conceal the result. Resolve blocking regressions and document remaining limitations.
- **Suggested commit:** `Add end-to-end regression and usability results`

## 20. Deliver the checkpoint and establish the next research phase

- **User goal:** Evaluate a reproducible working feature and its development progress.
- **Deliverable:** Update the proposal, README, progress log, test results, known issues and screenshots; tag the tested commit and provide a matching downloadable source snapshot. Demonstrate default layout → edit → validation feedback → save/reload → Beta comparison. Propose a separate instrumented physical-testing protocol for assembled-pad response; software tests do not replace that study.
- **User test:** The instructor follows the README from a fresh download, repeats the demonstration and checks one saved JSON layout against the visible model and recorded test evidence.
- **Pass criteria:** The instructor can reproduce the core workflow without undocumented setup, see which requirements passed/failed, and inspect genuine feature/fix commits made as the work progressed. Historical archive files remain distinguishable from new coursework development.
- **Suggested commit:** `Document and tag the tested customization checkpoint`

## Development and GitHub routine

For each step, implement a coherent change, run its checks, record real user-test observations where required, fix defects and commit the actual result. Use a short descriptive message and push regularly. When working through local Git, inspect `git status`, stage only intended project files, commit and push to the verified project repository. Do not commit credentials, identifiable test-participant data or unrelated files. The suggested messages above are examples, not a mandate to create exactly twenty commits; a step may require multiple genuine commits.

The project already exists at https://github.com/tianqi711/pani-pampsa-knee-pad . This plan does not change website hosting, publish a new medical claim or assert that any planned feature has been implemented.
