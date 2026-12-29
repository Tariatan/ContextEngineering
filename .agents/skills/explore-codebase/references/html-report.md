# HTML Walkthrough

## Output contract

Write one new `codebase-walkthrough-<timestamp>.html` file in the OS temporary directory (use the platform's temp-directory API). In an artifact-only environment, use its designated output directory. Do not overwrite existing files.

Use embedded CSS, inline SVG and native HTML controls. No CDN, external fonts, remote scripts, network requests, project runtime dependencies or external assets. Escape repository-derived text before inserting it into HTML or SVG; never interpolate it into executable JavaScript. Prefer native `details`/`summary` and anchors over custom scripts. If scripts are needed, embed only report-owned code.

## Narrative

Arrange the report as a guided tour, not a directory listing. Start with the user's question and end with a reading path.

| Level | Content | Visual |
|---|---|---|
| 1 - Purpose | Problem, actors, observable outcomes, system boundary | Context diagram |
| 2 - Architecture | Major responsibilities, dependencies, runtime interactions, technology choices | Component map |
| 3 - Implementation | Representative trace, data transformations, state changes, key source anchors | Sequence or flow diagram |

For a scoped walkthrough, include only enough surrounding context to explain the selected subsystem. Show additional views (deployment, lifecycle, persistence) only when they answer a question or clarify the traced scenario. Omit unsupported views and name the gap.

Each section starts with a plain-language takeaway. Put technical detail and source anchors behind expandable panels. Use the project's domain terms and explain unfamiliar terms on first use. Attribute design rationale to decisions when documented; label inferred rationale and unknowns.

## Diagram grammar

- Use boxes for entities or modules, labelled arrows for interactions and nested boxes for containment. Distinguish dependency, runtime call and data transfer; do not imply direction or timing without evidence.
- Prefer an inline SVG context or component diagram with a `viewBox`, accessible title and description, arrowheads and a legend. Use consistent names across diagrams and trace steps.
- Use numbered steps or swimlanes for execution. Show branches only when evidenced; label unknown dispatch explicitly.
- Use solid edges for verified relationships and dashed edges for inferred or unresolved relationships, with a text label. Do not rely on color alone.
- Link diagram nodes to detail sections with stable internal anchors. Use a separate diagram when labels overlap or the view becomes unreadable.

## Interaction and layout

Use a compact header (repository, scope, revision if known, date), a table of contents, and three navigable levels. Include a readable linear fallback for every diagram. Provide expandable implementation details and source anchors at the point of use. Use generous whitespace, a single accent, high contrast, readable monospace source paths and responsive layouts; keep controls keyboard accessible. Use native navigation rather than requiring a slide framework.

## Evidence and reading path

For each major node and traced step, provide a repository-relative path and symbol (line ranges when reliable). Include a small evidence section for architectural decisions, inferred relationships, coverage limits and unresolved questions. Do not imply an external dependency was inspected when only its interface was visible.

End with three to five ordered reading stops tailored to the chosen scope, each with a file or symbol and the question it answers.

## Acceptance checks

- Open the file without network access where possible; diagrams and text remain visible.
- Exercise internal links and expandable controls; check narrow and wide layouts when browser tools permit.
- Match each diagram's nodes and edges to evidence; ensure the traced steps are consistent with the component map.
- Report any unperformed browser or source checks rather than claiming success.
