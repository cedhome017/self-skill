---
name: content-to-slide-webpage
description: Convert pasted text, TXT, Markdown, PDF, DOCX, webpages, audio, video, or YouTube URLs into a content-adaptive, presentation-style interactive teaching webpage delivered as one offline HTML file. Use when Codex must extract and summarize source material, create an AI-illustrated infographic overview, structure 8–15 teaching slides, render responsive slide navigation, apply a topic-appropriate visual style, or update an existing generated slide webpage. Temporary JSON may be used internally but must be deleted unless the user asks to keep it.
---

# Content to Slide Webpage

Turn source material into a self-contained Traditional Chinese slide webpage. Preserve source fidelity, adapt the information architecture and visual language to the topic, and deliver only the final HTML by default.

## Required workflow

1. Inspect the input and identify its source type.
2. Read [input-handling.md](references/input-handling.md) and extract the main content.
3. Normalize the source, record uncertainties, and separate source facts from inference.
4. Analyze purpose, audience, central question, important facts, causal links, sequence, limitations, and conclusions.
5. Create a short analysis summary before authoring slides.
6. Read [content-schema.md](references/content-schema.md) and form temporary course data.
7. Read [visual-quality.md](references/visual-quality.md). Choose the overview structure and visual direction from the source rather than copying a previous topic's style.
8. Create one AI-illustrated 16:9 overview infographic with 4–7 nodes and 2–4 takeaways. When an image-generation capability is available, using it is mandatory. Prefer the hybrid workflow in `visual-quality.md`: generate the illustration-rich visual layer with AI, then correct or overlay exact text deterministically. Deliver a 1600×900 raster image, embed it in the homepage, and reuse it in the enlargement dialog. Inspect the final pixels and regenerate when the visual-quality gate fails. Do not silently replace AI imagery with a programmatically drawn flowchart.
9. Render an 8–15 page offline HTML. Use `assets/templates/default.html` as a functional baseline when suitable; adapt its theme tokens and components to the content.
10. Run `scripts/validate_course_json.py` when temporary JSON exists. Run `scripts/validate_single_html.py` on the finished HTML.
11. Read [quality-checklist.md](references/quality-checklist.md) and complete content, interaction, responsive, accessibility, and offline checks.
12. Embed all required data and media, delete temporary JSON and project-bound temporary images, and retain only `<主題>_互動教學網頁.html` unless the user explicitly asks for intermediate files.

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

The overview is a required visual deliverable, not merely a semantic section. It must be a single composed image that lets a reader understand the complete source at a glance before opening the detailed slides. Do not substitute a collection of normal webpage cards.

Treat `assets/references/overview-quality-reference.webp` as a quality bar for visual richness, hierarchy, topic-specific imagery, and polish. Do not copy its blue 3D style by default; derive a new art direction for every source.

Choose one structure: `process` for operations, `timeline` for events, `comparison` for alternatives, `framework` for system parts, `cause-effect` for impacts and responses, or `overview` for parallel points.

Include a title and one-line positioning statement, 4–7 nodes, truthful connectors, and 2–4 bottom takeaways. Keep the title to roughly 8–16 Chinese characters, node titles to 4–8, and node summaries to 8–20. Rework content if unreadable at mobile thumbnail size.

Render the final overview at exactly 1600×900 when practical, and never below 1200 x 675. Mark the homepage image with `data-overview-image` and the enlargement trigger with `data-overview-enlarge`. Use a meaningful `alt`; never add a hidden or one-pixel image to satisfy validation. If generated text is inaccurate, regenerate or create a low-text illustrated plate and overlay verified typography. Do not abandon the AI-created visual layer merely to fix text.

If image generation is unavailable, stop before authoring the infographic, explain that the visual result would be downgraded, and ask whether a deterministic fallback is acceptable. Use a fully programmatic infographic only after explicit user approval or when the user specifically requests that style.

Derive the visual direction from topic, tone, audience, purpose, and recurring imagery. Adjust palette, contrast, typography, illustration medium, card geometry, texture, and connector style. Never reuse a previous style without re-analysis.

## HTML contract

- Produce one directly openable HTML with embedded CSS, JavaScript, course data, and essential media.
- Do not require a server, external font, CDN, or network request for normal viewing.
- Provide homepage, the required raster overview, enlargement dialog, chapter access, previous/next, progress, fullscreen, keyboard arrows, and touch swipe.
- Put the actual overview data URI directly on an `<img data-overview-image>` in the homepage. Reuse that exact image in the enlargement dialog; do not use a placeholder, hidden pixel, CSS-only substitute, or unrelated image.
- Make the top-left logo and short title one keyboard-accessible control that returns home from every slide.
- Add meaningful labels, visible focus, adequate contrast, and `prefers-reduced-motion` handling.
- Escape source text. Render unknown page types through a safe fallback and report them.
- Keep source attribution and uncertainty or time-sensitivity notices when relevant.

## Style controls

Keep content independent from presentation. Apply styles in this order:

1. Theme tokens for colors, fonts, radius, shadow, spacing, and width.
2. Presets: `friendly-tech`, `classroom-playful`, `academic-clean`, `editorial-story`, `dark-stage`, `minimal-mono`.
3. Controlled component variants such as `cover:centered`, `cards:grid`, or `steps:timeline`.
4. Replace the full template only when navigation or learning behavior must materially change.

Natural-language style requests override defaults. From visual references, borrow general palette, density, typography character, and shape language only; do not copy logos or protected layouts.

## Output and reporting

Return the clickable absolute path to the HTML, selected style, infographic production method (`AI-generated`, `AI + exact-text overlay`, or approved fallback), slide count, source timestamp where relevant, and unresolved uncertainty. State that temporary JSON was removed. Do not leave copied generation assets after embedding unless requested.

## Resources

- Read [input-handling.md](references/input-handling.md) for extraction and failures.
- Read [content-schema.md](references/content-schema.md) before course-data work.
- Read [quality-checklist.md](references/quality-checklist.md) before delivery.
- Read [visual-quality.md](references/visual-quality.md) before generating and judging the overview infographic.
- Run `scripts/validate_course_json.py` on temporary JSON.
- Run `scripts/validate_single_html.py` on the final artifact.
- Use `assets/templates/default.html` as a functional baseline, not a mandatory style.
