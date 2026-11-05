---
name: content-to-slide-webpage
description: Convert pasted text, TXT, Markdown, PDF, DOCX, webpages, audio, video, or YouTube URLs into a content-adaptive, presentation-style interactive teaching webpage delivered as one offline HTML file. Use when Codex must extract and summarize source material, create an AI-illustrated infographic overview, structure 8–15 teaching slides, render responsive slide navigation, apply a topic-appropriate visual style, or update an existing generated slide webpage. Temporary JSON may be used internally but must be deleted unless the user asks to keep it.
---

# Content to Slide Webpage

Turn source material into a self-contained Traditional Chinese slide webpage. Preserve source fidelity, adapt the information architecture and visual language to the topic, and deliver only the final HTML by default.

## Required workflow

Read [workflow-phases.md](references/workflow-phases.md) and execute three gated phases in order. Do not begin a later phase until the previous phase passes its gate.

1. **Analyze content and art direction.** Read [input-handling.md](references/input-handling.md), [content-schema.md](references/content-schema.md), [overview-content-coverage.md](references/overview-content-coverage.md), and [visual-quality.md](references/visual-quality.md). Extract the source, create the slide outline, exact infographic copy, a source-section-to-infographic coverage matrix, homepage brief, and topic-specific visual direction. Gate: every essential source section is represented by readable text, terminology and node order are consistent, and art direction comes from the topic.
2. **Generate and approve the infographic.** Create one complete AI-generated 16:9 visual outline. Before generation, switch text-dense sources to low-text mode: keep the title, 4–5 large primary nodes, and only a few core numbers; move exhaustive rankings, names, examples, and figures to the detailed slides. Generate the whole composed infographic first. If any text is wrong, regenerate or edit the image; never repair it with typography overlays. Inspect the final pixels and run the coverage and standalone-understanding tests. Gate: either a 1600×900 image is fully correct, readable, visually rich, and sufficient to explain the source structure at a glance, or the infographic is explicitly omitted because text accuracy remains unstable.
3. **Assemble and validate the HTML.** Read [homepage-layout.md](references/homepage-layout.md) and [layout-typography.md](references/layout-typography.md). Build the responsive homepage, 8–15 detailed slides, navigation, and offline packaging. Include the right-side thumbnail and enlargement dialog only when Phase 2 produced an approved infographic. Run the validators and [quality-checklist.md](references/quality-checklist.md). Delete temporary analysis, JSON, extracted media, prompts, and embedded image files; retain only the final HTML unless requested otherwise.

Default to continuous mode: complete all three gates without interrupting the user. When the user asks to review stages, use checkpoint mode and pause after Phase 1 and Phase 2 for approval.

## Source fidelity

- Do not invent facts, numbers, claims, quotations, examples, or conclusions.
- Mark missing information as `原文未提供`; mark unclear audio as `[聽不清楚]`.
- Keep dates and source timestamps visible for time-sensitive content.
- Verify current or high-stakes claims with authoritative sources when browsing is available.
- Do not present generated maps, diagrams, or illustrations as official source graphics.
- Keep terminology and node order consistent between the overview infographic and detailed slides.

## Content design

- Default to Traditional Chinese, general beginners, 1–3 chapters, and 8–15 slides.
- Put one main idea on each slide. Start each chapter with `cover` and end with `summary`.
- Use supported types only: `cover`, `concept`, `cards`, `steps`, `comparison`, `example`, `warning`, `summary`, `quiz`.
- Do not force a quiz, comparison, or process when the source does not support it.
- Keep titles short, body copy readable, bullets to five or fewer, cards to 2–4, steps to 3–6, and quiz options to 3–4.

## Overview infographic

The overview is a required visual deliverable, not merely a semantic section. It must be a single composed visual outline that lets a reader understand the complete source at a glance before opening the detailed slides. Do not substitute a collection of normal webpage cards or a decorative concept poster.

Treat `assets/references/overview-quality-reference.webp` as a quality bar for visual richness, hierarchy, topic-specific imagery, and polish. Do not copy its blue 3D style by default; derive a new art direction for every source.

Choose one structure: `process` for operations, `timeline` for events, `comparison` for alternatives, `framework` for system parts, `cause-effect` for impacts and responses, or `overview` for parallel points.

Include a title and one-line positioning statement, 4–7 primary nodes, truthful connectors, and up to 2–4 bottom takeaways. Use 4–5 large nodes in low-text mode. Keep the title to roughly 8–16 Chinese characters and primary node titles to 4–8; prefer one short supporting line or one core number per node. When the source is text-dense, preserve its essential structure rather than every proper noun or figure in the raster image; place complete rankings, lists, examples, caveats, and exact data in the detailed slides. Follow [overview-content-coverage.md](references/overview-content-coverage.md).

Render the final overview at exactly 1600×900 when practical, and never below 1200 x 675. Mark the homepage image with `data-overview-image` and the enlargement trigger with `data-overview-enlarge`. Use a meaningful `alt`; never add a hidden or one-pixel image to satisfy validation. If generated text is inaccurate, regenerate the complete infographic or edit the generated image. Do not create a low-text or text-free plate for later typography overlay, and do not add programmatic text layers.

If text remains inaccurate after regeneration or image editing, do not present an infographic. Continue with a text-only homepage, omit the overview image and enlargement control, and mark the homepage with `data-overview-omitted="text-instability"`. Follow the same omission path when image generation is unavailable. Never substitute a fully programmatic infographic, deterministic diagram, HTML card collage, or typography overlay.

Derive the visual direction from topic, tone, audience, purpose, and recurring imagery. Adjust palette, contrast, typography, illustration medium, card geometry, texture, and connector style. Never reuse a previous style without re-analysis.

## HTML contract

- Produce one directly openable HTML with embedded CSS, JavaScript, course data, and essential media.
- Do not require a server, external font, CDN, or network request for normal viewing.
- Provide homepage, chapter access, previous/next, progress, fullscreen, keyboard arrows, and touch swipe. When an approved raster overview exists, also provide its enlargement dialog.
- When an approved overview exists, use a two-column desktop homepage with the concise outline on the left and the 16:9 thumbnail on the right. On narrow screens, switch to one column and place the overview before the outline. When the overview is omitted, use a text-only homepage. Follow [homepage-layout.md](references/homepage-layout.md).
- Mark the homepage wrapper with `data-home-layout` and its concise outline block with `data-home-outline` so the required information architecture can be validated.
- When present, put the actual overview data URI directly on an `<img data-overview-image>` in the homepage and reuse that exact image in the enlargement dialog. When omitted, include neither the image nor the enlargement trigger; use `data-overview-omitted="text-instability"` on the homepage wrapper.
- Make the top-left logo and short title one keyboard-accessible control that returns home from every slide.
- Add meaningful labels, visible focus, adequate contrast, and `prefers-reduced-motion` handling.
- Keep page-type classes scoped: when the outer frame and inner component share a name such as `cards`, `steps`, or `example`, target the inner component with a direct-child selector. Never let the outer frame become the component grid.
- Escape source text. Render unknown page types through a safe fallback and report them.
- Keep source attribution and uncertainty or time-sensitivity notices when relevant.

## Focus enlargement

When assembling or updating the HTML, read [focus-enlargement.md](references/focus-enlargement.md). Make key teaching blocks open a readable focus dialog, and make instructional images open a high-magnification viewer with zoom and pan. These features are required for applicable blocks and images, including the approved homepage overview; omitting the overview does not disable enlargement for other content. The baseline template may need these interactions added before delivery.

## Style controls

Keep content independent from presentation. Apply styles in this order:

1. Theme tokens for colors, fonts, radius, shadow, spacing, and width.
2. Presets: `friendly-tech`, `classroom-playful`, `academic-clean`, `editorial-story`, `dark-stage`, `minimal-mono`.
3. Controlled component variants such as `cover:centered`, `cards:grid`, or `steps:timeline`.
4. Replace the full template only when navigation or learning behavior must materially change.

Natural-language style requests override defaults. From visual references, borrow general palette, density, typography character, and shape language only; do not copy logos or protected layouts.

## Output and reporting

Return the clickable absolute path to the HTML, selected style, infographic status (`AI-generated` or `omitted: text instability`), slide count, source timestamp where relevant, and unresolved uncertainty. State that temporary JSON was removed. Do not leave copied generation assets after embedding unless requested.

## Resources

- Read [input-handling.md](references/input-handling.md) for extraction and failures.
- Read [content-schema.md](references/content-schema.md) before course-data work.
- Read [workflow-phases.md](references/workflow-phases.md) before starting any conversion.
- Read [homepage-layout.md](references/homepage-layout.md) before assembling the HTML.
- Read [layout-typography.md](references/layout-typography.md) before rendering slide headings, cards, steps, examples, warnings, or summaries.
- Read [quality-checklist.md](references/quality-checklist.md) before delivery.
- Read [visual-quality.md](references/visual-quality.md) before generating and judging the overview infographic.
- Read [overview-content-coverage.md](references/overview-content-coverage.md) before finalizing infographic copy and again during visual QA.
- Run `scripts/validate_course_json.py` on temporary JSON.
- Run `scripts/validate_single_html.py` on the final artifact.
- Use `assets/templates/default.html` as a functional baseline, not a mandatory style.
