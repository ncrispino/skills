---
name: research-figure-design
description: Design publication-quality SVG figures for academic papers, grant proposals, slide decks, talks, and posters. Use whenever the user wants a Figure 1, overview figure, schematic, method diagram, system architecture, experimental design figure, or any clean vector graphic for a research artifact. Also use when the user shares a reference figure and says "make something like this", asks for iteration on a draft figure, or needs to convey a research idea visually rather than in prose. This skill produces SVG source plus PDF and high-resolution PNG exports.
---

# Research Figure Design

Design crisp, publication-quality SVG figures for research artifacts of any kind — papers, proposals, talks, posters, blog posts. Works across subfields; nothing about the workflow assumes a specific domain.

The skill has five pieces:

1. A **workflow**: get the story, sketch 3 real layouts, iterate on the chosen one with a render-and-look loop, export.
2. **Design principles**: show the thing, one meaning per color, general case before example, mark the problem.
3. A **helper library**, `scripts/figlib.py`, that measures every piece of text, so nothing runs out of its box.
4. **Finished examples** in `references/examples/`, made with the user over many rounds. Start from the closest one.
5. A **self-improvement loop**: learned preferences go in the last section.

## The non-negotiable habit: render and look

Render the SVG to a PNG and look at it before showing the user. Always. Most figure problems — overflow, misaligned labels, chips poking out of panels, glyphs that render strangely, overlapping shapes — are invisible in raw SVG and immediate in the rendered image. The cost is one bash call.

```bash
python make_figure.py                    # a script using figlib: writes SVG, PNG and PDF
python scripts/render_svg.py figure.svg  # for an SVG written by hand
```

With figlib, fix every `WARNING` first (text too wide, off the canvas, too small to print), then look. The render script writes `figure.png` (~2000px wide) next to the input. Open it with the file tool, scan it, then iterate. Do this every time you change the SVG — not just at the end. When the figure is final, the same script produces a vector PDF and a hi-res PNG (see "Export").

## Workflow

### Phase 1 — Reference and story

Two things to extract from the user before drawing anything. Skipping either is the most common reason a figure goes sideways.

**Get a reference.** Ask: "Is there a paper figure or existing diagram whose look-and-feel you want to match?" If yes, study it: panel structure, background tints, line styles, branching conventions, icon vocabulary, arrow styles. You're going to inherit its visual language. If the user has no reference, look for one in the relevant subfield (a well-known paper, a textbook figure) and confirm it.

**Get the story in three bullets.** A research figure is an argument, not decoration. Pin down: *what* (the object of study or method), *how* (what we do with it), *what we expect to show* (the outcome). For an overview figure these often map directly to three panels.

Until you can write those three bullets in plain language, don't draw.

### Phase 2 — Three real layouts, not rough sketches

Don't commit to one design before the user sees options. Make **three layouts that differ in structure**, each with the real content in it, and say in one line what each is best at and which you would pick. Send them as images, because the user is often on a phone. `references/viewer_template.html` puts candidates in one page when they are on a computer.

Structures to choose from:

- **Columns, read top to bottom.** One example per column, the same rows in each. Best for "several problems, one example each". See `overview_columns.svg`.
- **Type panels.** One question on top, one panel per answer, general case then example. Best for "this problem has three types". See the `types_*` files.
- **Worked grid.** Rows are cases, columns are steps, one conclusion at the bottom. See `worked_example_grid.svg`.
- **Framework plus open questions.** Boxes inside a dashed frame, small pictures below. See `framework_and_questions.svg`.
- **Case study with real output.** Real terminal text on one side, real records on the other. See `case_study_real_output.svg`.
- Pipeline, layered stack, hub, two-axis chart, conditions × methods grid.

Skip this step for a change to an existing figure, or when the user names the layout.

### Phase 3 — Iterate on the chosen design

Once the user picks a direction, build out the chosen sketch with real content. The loop:

1. Apply user feedback / next chunk of content to the SVG.
2. Render to PNG with `scripts/render_svg.py`.
3. Read the PNG yourself.
4. Note overflow, misalignment, weird glyphs, overlap, or aesthetic issues.
5. Fix those silently (don't show the user an obviously-broken render).
6. Show the user the result, say what changed point by point against their feedback, and name any weak spot you see.
7. Repeat.

When the user gives multiple fixes in one message, batch them — apply all of them, render once, show one updated PNG. Not five.

When the user says a part is "confusing" or "weird", replace its structure. Rewording or restyling the same idea rarely fixes it.

When you're unsure between two paths ("should this example be code review or citation? should the bar chart show reduction or remaining?"), don't guess. Offer 2–3 short options as text, let the user pick, then build.

### Phase 4 — Export

When the figure is final, produce three exports together:

```bash
python scripts/render_svg.py figure.svg --all
```

This writes:

1. `figure.pdf` — vector, best for LaTeX / Word inclusion. Drop in as `\includegraphics{figure.pdf}` and stays crisp at any scale. **Recommend this as the default for paper / proposal submissions.**
2. `figure_hires.png` — ~4000px wide, ~300 dpi at letter-width, for venues that don't accept vector.
3. `figure.png` — display-quality 2000px PNG for previews / Slack / quick sharing.

Present all three with a one-line note on which to use for which purpose.

## Design principles

**Show, don't tell.** This is the most common complaint about a first draft. If a panel is a box of sentences, draw the thing instead: the plant, the water, the roots. A label is 1 to 4 words. Boxes of text in a row are not a figure.

**Show the change itself.** An arrow pointing at something does not show that it changed. Draw it before and after, with the changed part in a different color.

**Show where the problem is.** Someone should be able to point at the problem. Mark it in red, and use red for nothing else. If something is missing, draw the gap as a dashed red box.

**General case first, then one example.** For each type: its name, a plain one-line definition, a general picture, a quiet "Example" divider, then one concrete example. Never let the examples stand in for the types.

**One question on top.** Types of a problem differ along one axis. Write that axis as a question ("Where did the error start?") and make each panel an answer. Draw the same picture in every panel, and vary only the part that defines the type.

**Use the same pair of words everywhere.** For example, "Looks like: the model improved" against "Really: the test set got easier". The reader learns the pair once. Repeat it word for word in every figure of the paper.

**No undefined symbols or terms.** "A", "X" or "the record" stops the reader. Say it in ordinary words, or define it inside the figure. No internal labels, such as case numbers.

**Questions follow from what is on screen.** A question between two panels should be one a reader would ask at that point, and should not give away the answer.

**Few arrows, one meaning each.** To show that something can see or covers an area, put both in the same shaded area rather than drawing an arrow. Don't reuse one icon for two meanings.

**Examples must hold up.** Check each one: would this really happen, does it happen at once, and does it show this type and not another one? A flaw in the example gets noticed before the design does.

**Color.** One meaning per color, across every figure of the paper. These are in `figlib.py`:

| color | ink / tint | meaning |
|---|---|---|
| blue | `#3a62d0` / `#edf2fe` | what one side says or sees |
| green | `#0c8070` / `#e4f5f1` | what really happened, or our method |
| red | `#d03a5c` / `#fff0f3` | the problem, and nothing else |
| amber, purple | `#b06600`, `#7049d0` | categories, or an outside cause |
| ink, slate, line | `#1b2333`, `#5d6679`, `#dbe1ea` | text, secondary text, card outlines |
| yellow | `#8a6d1a` / `#fff6d6` | placeholders only |

A category's color goes on the background tint and the top heading. Inside the panel use the meanings above, or the figure turns into one flat color.

**Clean style.** White cards on soft tints. No heavy outlines, solid header bars, shadows or gradients. A thick border only on the one thing that matters most. A pale strip for the wrong conclusion and a solid strip for the right one. Inter, with semibold for emphasis.

**Print size.** Draw on a 1000-unit canvas. At a 6.5 in text width, size 14 prints at 6.6 pt. Use 14 to 16, never below 12.5. Aim for a height of 300 to 550.

**One thing per figure.** If a figure needs lettered panels that don't connect, merge them into one picture (a diagram can become the row labels of the examples) or split them. Titles and explanations belong in the LaTeX caption.

**Tight bounds and alignment.** Matching elements across panels share the same x or y. Keep 10 to 14 units of margin.

**The user's own vocabulary.** Use the names agreed on for types and methods, exactly.

## Building-block patterns

Patterns that come up repeatedly. The first six are in the finished examples.

- **Toy transcript** — "runs / sees / says" labels in slate, commands in mono, output in blue, speech in italics. Three or four lines.
- **Conclusion strip** — a colored line along the bottom of a card: "Looks like: **…**", "Really: **…**".
- **Two lanes** — one side above, the other below; an action goes down, a result comes back up.
- **State grid** — a small grid of squares for "the state of something", with one square changed.
- **Side-by-side claims** — two tinted areas with a small ≠, ? or = between matching rows, and the wrong or missing one in red.
- **Fork** — one warning sign leading to three choices, each with its own icon and a short label.

- **Pipeline of N panels** — equal-width rectangles, arrow between each pair, one concept per panel.
- **Hub-and-spokes** — central circle with the unified object; chips on spokes for the inputs; colored arrows pointing inward. Two arrow styles (solid vs. dashed, full-color vs. red) can distinguish "combined into" vs. "orthogonalized against / contrasted with."
- **Definition card stack** — vertical bar in the category color on the left of a white rectangle, name in bold, definition in slate, italic example to the right. Repeat for a taxonomy.
- **Before/after with ✗ / ✓** — two stacked rectangles, light pink for ✗ + light green for ✓, bold red ✗ / green ✓ symbol at left, italic example text to the right. Header above describes the setting in italic.
- **Chain-of-icons** for sequences (agent trajectories, pipelines, workflows) — bubble → gear → file → terminal → bubble, connected by light arrows.
- **Stacked-card icon** for "N existing things." Four overlapping rounded rectangles with `×N` centered on top.
- **Donut gauges** for headline percentages — outer light track, inner colored arc, big bold % in the center, small label below.
- **Per-category bars with baseline tick** — pink track + green "ours" bar + thin vertical slate tick marking the best baseline. Subtitle: *(longer = better →)*.
- **2×2 quadrant** with axis labels at ends, prior work as gray dots, our work as a star in the target quadrant.

`references/example_proposal_figure1.svg` is an older, denser example. It is useful for hubs, gauges and bars. For overall style, follow `references/examples/`.

## Tables

- No vertical rules. Top, header and bottom rules, plus thin gray rules between rows when cells wrap. `references/latex_tables.tex` has the preamble and a template.
- Word the cells of a column in parallel, as direct questions or short phrases.
- Drop a table that repeats a figure. Drop a check-mark table where one column gets every check: it proves nothing.
- A position paper often needs no results table. Show results next to the cases and put the full numbers in the appendix.

## Placeholders and real data

- When results don't exist yet, build the figure with marked yellow placeholders. Never put in made-up numbers or curves.
- When a real output can be produced by running something, run it and quote it. Say in the caption what was planted or shortened.
- Keep all figures and tables in one LaTeX package with a preview PDF, in paper order, and compile it after every change.

## Common pitfalls

These come up over and over; check for them on every render.

- **Combining-mark glyphs render strangely.** Letters with combining marks (e.g., `v⃗`, `x̄`) often render badly in cairosvg and many font stacks. Use plain words ("honesty vector", "mean x") or draw the mark as a separate SVG path.
- **Drawn-over rectangles disappear.** If a darker rectangle is drawn after a lighter one at the same `x, y, width, height`, only the darker shows. To show both, draw them side-by-side at non-overlapping `x` ranges, or use a vertical tick mark instead of overlapping bars.
- **Long subtitles eat horizontal room.** Long descriptive text next to a `+` symbol or a sibling chip can quietly push elements into each other. Shorten the subtitle, split into two lines, or move elements; iterate.
- **Gauge labels under donuts drop off the panel.** Donut radius + stroke + label-gap can quietly exceed 50 px; verify the bottom-most label is inside the panel before declaring done.
- **Bar charts that look like growth when they should show reduction.** If "longer green = more reduction = better," make that explicit (subtitle `*"longer = better →"*`, or flip to a "shorter = better" presentation).
- **Empty space on one side of a panel.** Usually means elements are clustered to one side; spread them evenly, or use the space for a small complementary visual.
- **Chips overflowing the panel because of hub geometry.** When chips ring a central hub, their outer edges sit at `hub_center ± (chip_offset + chip_width)`. It's easy to set those values larger than the panel half-width. Compute carefully.

## Iteration etiquette

The user will give specific, surgical feedback ("move the + a bit more left, and the new box too" / "drop the v⃗ glyph" / "align this with that"). Apply the change, render to PNG, look at the result, and report what you actually *see* in the rendered output — not just what you typed into the SVG. If the change introduced a new problem, fix it before showing.

Batch multiple fixes from one message into one updated render.

When uncertain between two design paths, offer 2–3 short options as text rather than guessing. The user will pick faster than they will critique your wrong choice.

## Self-improvement: this skill should drift toward the user

This skill is meant to get better at matching this particular user's taste over time. At the end of a substantive session — meaningful feedback exchanged, a final figure produced — propose 1–3 short principles to add to this SKILL.md based on what the user chose and what they pushed back on. The point is not to record everything; the point is to capture *latent preferences* the user has revealed.

Things worth encoding:

- A reusable pattern preference. "User prefers minus-in-circle markers over crossed-out arrows for orthogonalize relationships."
- A taste anti-pattern. "User dislikes dense charts with numeric labels at the end of every bar; prefers visualizations to speak for themselves."
- A vocabulary choice. "User dislikes the `v⃗` glyph (combining mark); use plain words instead."
- A workflow preference. "User wants 3–5 layout candidates in an HTML viewer before committing to one design."
- A specific palette tweak or color preference.

Things not worth encoding:

- One-off content choices specific to a single figure ("the example was about auth code").
- Things any reasonable designer would already do.
- Vague aesthetic adjectives without a corresponding rule.

How to do it. After the session reaches a stable end-state, write a short proposal to the user:

> Based on this session, here are 2 principles I'd like to add to this skill so future figures lean closer to what you want:
>
> 1. *short principle, ≤ 1 sentence*
> 2. *short principle, ≤ 1 sentence*
>
> OK to add these?

If the user approves, edit `SKILL.md` to add them under the "User preferences (learned)" section below. Keep entries short — one bullet each. If you ever notice an entry is contradicted by later feedback, remove or revise it; don't accumulate stale rules.

### User preferences (learned)

- Never put unpublished figures or their content in this public repo. Keep the layout and move the content to an unrelated topic first.
- Prefers pictures over text, and simple over complete. Cut before adding.
- Likes a unified format across the figures of one paper.
- Likes the "Looks like / Really" pairing and the clear split between what is seen and what is true.
- Dislikes solid header bars, heavy outlines, one-color panels and large operator symbols.
- Dislikes abstract placeholders such as "says A, shows not A".
- Wants each sub-type to look different at a glance, with the agreed name as its title.
- Wants no internal case numbers in anything meant for the paper.
- Reviews on a phone: send PNGs to look at, with the PDF for LaTeX beside them.
- Wants options before big changes, but expects small fixes to be made directly.

## References

- `scripts/figlib.py` — measured text, cards, strips, chips, arrows, icons, palette and export. Use it for any new figure.
- `references/examples/type_panels.py` — a short script to copy and adapt. Run it once to check that the setup works.
- `references/examples/*.svg` — finished figures. The layouts and style come from real figures made with the user, but the content was replaced with an invented garden theme. Reuse the structure and style, not the content.
  - `overview_columns.svg` — main figure: three problems, one example each, read top to bottom.
  - `types_before_after.svg`, `types_two_lanes.svg`, `types_side_by_side.svg` — three types of a problem, in one shared format.
  - `worked_example_grid.svg` — from what to worry about to a decision.
  - `framework_and_questions.svg` — a framework, with open questions drawn as small pictures.
  - `case_study_real_output.svg` — terminal output beside a log, with a marked placeholder. The output here is invented; in a paper, use real output.
- `references/latex_tables.tex` — table template, light rules and placeholder commands.
- `references/viewer_template.html` — one page for comparing candidates on a computer.
- `references/example_proposal_figure1.svg` — older example with hub, gauges and bars.
- `scripts/render_svg.py` — renders a hand-written SVG. Needs cairosvg.
