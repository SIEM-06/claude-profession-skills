# Critique and Handoff

Reference for Mode C, and for the closing step of Modes A and B.

## 1. Before critiquing

State three things up front:

1. **What you reviewed** (screens, a flow description, a transcript, an image) and what you did not see.
2. **The goal you are judging against.** If the user did not give one, infer it and say so.
3. **The level of the review**: concept (is this the right thing?), structure (flow and hierarchy), or surface (visual detail and copy). Do not polish pixels on a concept that has a structural problem.

## 2. Severity scale

| Severity | Meaning |
|---|---|
| **Blocker** | Users cannot complete the task, are misled, or are exposed to harm. Fix before release. |
| **Major** | Many users will struggle or lose trust. Fix soon. |
| **Minor** | Causes friction but users get through. |
| **Polish** | Improves quality; no effect on task success. |

## 3. Finding format

```text
[Severity] Short title
What: the observable problem, with its location
Why it matters: the effect on the user or the business
Fix: a concrete change, with example copy or layout where relevant
```

## 4. Rubric for AI features

Rate each as good, weak, or missing, and give evidence.

| Area | Check |
|---|---|
| Fit | Is AI the right tool here, and is the interaction model the lightest one that works? |
| Expectations | Does the user know what it can and cannot do before trying? |
| Input | Is it clear what to ask and how? Are there starters or examples? |
| Progress | Is there feedback within 1 second, and a way to stop? |
| Output | Is the result scannable, labelled as AI, and easy to use, copy, or edit? |
| Trust | Are sources and uncertainty shown where facts matter? |
| Control | Can the user edit, undo, and approve? Does autonomy match risk? |
| Failure | Are wrong, slow, refused, and unavailable states designed, with a way forward? |
| Feedback | Can users report bad output with little effort? |
| Accessibility | Keyboard, screen reader announcements, contrast, target size, motion |
| Privacy | Is the user told what data is used and stored? |
| Voice | Is tone consistent, and free of unearned human-like claims? |

## 5. Rubric for visuals (including AI-generated)

| Area | Check |
|---|---|
| Message | Is the main idea clear within about three seconds? |
| Hierarchy | Is there one focal point, and does the eye move in the intended order? |
| Composition | Balance, alignment, spacing, and room for text |
| Color | Palette discipline, contrast, brand fit |
| Typography | Legible, limited families, real type (not generated) |
| Consistency | Does it match the rest of the set or brand? |
| Craft | Artifacts, edge quality, resolution at final size |
| Originality | Does it avoid generic AI aesthetics and look-alikes? |
| Risk | Likeness, trademark, stereotype, and disclosure issues |
| Accessibility | Text contrast, alt text, no meaning carried by color alone |

## 6. Critique output structure

1. Summary in two or three sentences: does it meet its goal, and what is the single biggest issue.
2. What works (keep these).
3. Findings, ordered by severity.
4. Top three fixes by impact for effort.
5. What to test with real users, and the cheapest way to test it.

## 7. Handoff checklists

**To engineering (AI feature):**

- [ ] Flow and state table complete, with real copy
- [ ] Autonomy and confirmation rules stated
- [ ] Behavior spec for the model: role, scope, tone, refusals, format
- [ ] Sample dialogues usable as evaluation cases
- [ ] Loading, streaming, and timeout behavior with thresholds
- [ ] Accessibility notes: focus order, live regions, labels
- [ ] Analytics events mapped to the metrics
- [ ] Open questions with an owner

**To production or client (visual assets):**

- [ ] Final files in required sizes and formats
- [ ] Editable source files
- [ ] Prompt pack and style sheet for future extension
- [ ] QA checklist result
- [ ] Rights and disclosure notes
- [ ] Alt text for each web asset
