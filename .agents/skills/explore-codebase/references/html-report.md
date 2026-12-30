# HTML Walkthrough

Sections: [Output](#output-contract) · [Narrative](#narrative-and-chapter-contract) · [Layout](#layout-and-reading-experience) · [Visual style](#visual-style) · [Living diagrams](#living-diagrams) · [Behavior](#behavior-the-system-in-action) · [Practice](#practice-navigate-and-work-in-the-repository) · [Evidence and mental model](#evidence-reading-path-and-mental-model) · [Acceptance checks](#acceptance-checks)

## Output contract

Write one new `codebase-walkthrough-<scope>-<timestamp>.html` file to the output location for generated files named in the user's instructions (the prompt first, then global or project CLAUDE.md, AGENTS.md or memory). Expand `~` and environment variables in that path and create the folder if it is missing. If no instruction names a location, or the location is inside the explored repository, use the OS temporary directory (use the platform's temp-directory API). Sanitize the scope for use in a filename. In an artifact-only environment, use its designated output directory. Do not overwrite existing files.

Use embedded CSS, inline SVG and native HTML controls with report-owned JavaScript for meaningful interactions. No CDN, external fonts, remote scripts, network requests, project runtime dependencies or external assets. Escape repository-derived text before inserting into HTML, SVG or embedded data; never interpolate it into executable JavaScript. Render dynamic text with safe DOM APIs (e.g. `textContent`), never evaluate user input. Use synthetic inputs; do not embed real secrets, payloads or production records.

## Narrative and chapter contract

Tell a guided story: what this system does → who it talks to → how it behaves → how to work with it → what to remember. Lead each section with its plain-language takeaway. Explain unfamiliar domain terms on first use.

| Chapter | Required content | Primary visual |
|---|---|---|
| Orientation | Repository purpose, actors, observable outcomes, scope, representative question | Key-number cards and a capability card grid |
| Architecture | System context, major responsibilities, dependencies, initialization and key technologies | Context graph and layered building-block diagram |
| Behavior | Representative execution trace, data flow/transformation, lifecycle/state and relevant branches/failures | Sequence diagram, data-flow graph with flow filters, state diagram, simulation lab |
| Practice | Configuration and deployment; developer workflow, build/tests, relevant design decisions; interactive repository map; task-to-file entry points | Build/deploy flow above a grouped comparison table, clickable tree |
| Evidence and reading path | Verified facts, documented intent, inference, gaps, uninspected areas; 3-5 ordered reading stops | Compact evidence list and numbered reading path |
| Mental model | "Take this with you": memorable system summary, 3-5 operating principles and their consequences | Compact overview or mnemonic flow |

Adapt scope, headings and visuals to the real repository. Keep Behavior, interactive repository map and Mental model even in scoped reports. For data flow, lifecycle and configuration/deployment, explicitly show what exists or what is unknown/not applicable with a reason; never invent states, products, services or mechanisms to fill a slot. Expand relevant topics rather than duplicating diagrams.

## Layout and reading experience

- Keep every chapter in ordinary vertical document flow. Scrolling reaches the end without using navigation. Never hide chapters behind tabs, slide indices, routing or next/previous buttons.
- Provide a sticky sidebar table of contents (dark sidebar, grouped by chapter, numbered entries, active-section highlight, compact on narrow screens) with anchor links and stable section IDs. Put the confidence legend (Verified, Documented, Assumption) at the bottom of the sidebar.
- Use the width. Center the content column between the sidebar and the window edge with `max-width` about 1280 px and side padding about 44 px. Diagrams, tables and card grids span the full content width. Never leave an empty gutter beside a diagram that is wider than the diagram's own margin.
- Open each subsection with an uppercase accent kicker (12 px, letter-spaced), a headline that states the takeaway (about 28 px, bold) and at most one muted hint line (13 px). Then show one primary visual. No paragraphs of prose before the visual.
- Never place a details panel beside a diagram when that shrinks the diagram. Put details directly below the diagram at full width, or in a drawer that slides in from the right over the page and closes with Esc, its close button or a click on empty diagram space. Use side-by-side cards only where both halves stay readable: tree plus detail card, simulation input plus output.
- Keep source anchors as small monospace path chips; click copies the path and shows a short toast. Put long technical detail in the details panel or a collapsed `details` element.
- Provide a compact header (repository, scope, revision if known, date), visible keyboard focus and accessible names on interactive SVG groups.

## Visual style

Aim for the look of a polished product page: colour carries meaning, whitespace is deliberate, nothing is grey by default.

- **Palette:** assign one hue per major module or area (e.g. blue, amber, violet, cyan, red, green, slate) and reuse it in every diagram, card accent, tree dot and table group. Externals and platform pieces use slate. The system under study is a solid dark node (`#0f172a`) with white text.
- **Nodes:** rounded rectangles (`rx` 10), fill = the hue at about 10% opacity (hex suffix `18`), stroke = the hue at 1.8 px. Centered bold title (13.5 px) and one or two muted subtitle lines (11 px) saying what it is or does. Minimum size about 170 × 56; give every node room, never shrink text to fit a box.
- **Edges:** cubic Bézier curves between side ports of the two nodes, coloured by the flow or source module, with a matching filled arrowhead marker. Edge labels sit at the curve midpoint with a white halo (`paint-order: stroke; stroke: #fff; stroke-width: 4px`). Add a wide transparent hit path so thin edges are easy to click.
- **Containment and layers:** a dashed rounded frame with its label at the top left. For building blocks, show the entry point as a full-width dark bar, the modules as a grid of coloured cards inside the composition frame, and platform and third-party packages as full-width rows below.
- **Uncertainty:** a dashed border plus a small amber dot in the node corner for assumptions; the same colours as the sidebar legend.
- **Cards:** white, 1 px `#e2e8f0` border, radius 14, faint shadow; a 4 px coloured top border for categorized cards. Output and code samples use dark blocks (`#0f172a` background, light monospace text, highlighted marks).
- **Tables:** uppercase muted header row (12 px, letter-spaced), full-width group rows as section dividers (e.g. EVENT STREAM, PROBLEM REPORT), bold first column, short values only. No prose cells, no code chips in headers, no column background highlights, no button-like chips inside cells. Explanations belong in the hint line or the details panel.

## Living diagrams

Make the diagrams communicate movement and relationships before the reader clicks anything.

- **Legible size:** author each SVG `viewBox` at the width it renders (the content width), so the rendered scale is at least 0.9. Rendered SVG text is at least 13 px for node titles and 11 px for subtitles and edge labels. Size the height to the content, without empty bands. If a graph does not fit at that scale, split it into views or group nodes; never shrink it.
- Draw all substantive nodes, connectors, arrowheads and edge labels visibly in the initial state. Distinguish dependency, runtime call, data transfer and containment. Use consistent labels, a one-line legend and source-backed directions.
- **Animation always runs:** runtime edges show continuous directional motion (moving dash or travelling dots) from load. There is no Pause/Play button. The only exception is `prefers-reduced-motion: reduce`, which shows a static view. Static dependencies do not animate as runtime traffic. Do not animate unknown or inferred behavior as a verified flow.
- **Selection without extra buttons:** click or Enter on a node or edge highlights it, its edges and its neighbours, dims everything else (other edges to about 12% opacity, other nodes to about 40%) and shows responsibility, inputs/outputs, direction and source chips in the details panel. A click on empty diagram space or Esc clears the selection. There is no Clear selection button and no selection status text.
- **Filter chips:** when one diagram carries several flows, add a chip row (All, Flow A, Flow B, ...) that highlights one flow and dims the rest. Chips replace separate per-flow diagrams.
- Use solid edges for verified relationships; use dashed lines plus a text label for inferred or unresolved ones. Give each SVG an accessible title and description. Label animation as an illustrative model, not live telemetry or measured timing. Provide a readable static text alternative in a collapsed `details` element.

## Behavior: the system in action

### Execution trace

Show at least one representative end-to-end scenario as a sequence diagram: tinted lifeline header boxes in module colours, dashed lifelines, numbered circles on each message, dashed return arrows. Draw the relevant evidenced failure or alternative path inside the same diagram as a dashed amber `alt` frame, not behind a toggle button.

The reader drives the flow. Provide Previous and Next buttons, ←/→ keys and click-a-message-to-jump, plus a step counter. No Play, auto-advance, timers or Reset button. The current step is bold in the accent colour, past steps are muted and future steps stay faintly visible, so the full route is always readable. Below the diagram, at full width, an explanation card shows the step's operation, data/state change and source chips.

### Data flow

Draw one graph in columns: sources → processing modules → produced artifacts → destinations. Use the module palette and filter chips per flow (All flows, Flow A, ...). Show what changes, what is retained or dropped and where the result ends up through node subtitles and edge labels; put the synthetic data example for a boundary in the details panel of that node or edge. Distinguish processing from persistence and external hand-off. Do not render data flow as wrapped rows of text cards with arrows and monospace dumps.

### Lifecycle

Show important states, transition triggers, terminal or error states, and recovery when evidenced, as a state diagram in the same visual style. A lifecycle may be a process, request, job, session, resource or domain entity. The reader steps through an evidenced example path with Previous/Next or by clicking a transition; no Play button. Use chips to switch between several lifecycles. Expose configuration-sensitive conditions on the transition label. Do not infer a state machine where none exists; use an honest lifecycle sequence or note the gap.

### Interactive simulation lab

Include at least one working hands-on example of meaningful repository-specific behavior (e.g., transformation, routing, validation, policy, configuration or state transition). It is a local explanatory model of source-backed semantics, not execution of the project. Keep it easy to read at a glance.

- Two equal cards side by side. **Input card:** one prefilled synthetic input (textarea or value) and at most three selectors, each with a small uppercase label; optionally one "Example" selector for verified cases. **Output card:** a one-sentence decision ("Not listed: the body is written unchanged"), the result in a dark code block with changed parts highlighted, and at most one state block (e.g. an in-memory table).
- Recompute on every input change. Add an action button only for a real state operation (e.g. reset an accumulated table). No rows of example buttons, no stacked decision-path list plus before/after plus explanation.
- Put the modeled rules in the hint line with source chips, and simplifications and omitted behavior in a collapsed note below. Handle unsupported inputs with a clear output message. If evidence does not support a substantive simulation, show the gap and a reader-driven step-through instead; never invent a rule.

## Practice: navigate and work in the repository

### Configuration and deployment

When the repository builds or deploys to several products, environments or profiles, show a flow diagram first (repository → pipeline → images and packages → host), then a comparison table with one column per variant and group rows per module. Side-by-side columns already compare the variants; add no variant-highlight buttons. Show defaults, overrides and precedence only when verified. If only one profile exists, show a configuration-to-behavior mapping instead. Name missing deployment inputs or external dependencies without guessing.

Summarize build, packaging, tests and developer workflow when relevant. Ground design decisions in documentation or clearly labelled inference; do not turn the walkthrough into a refactoring review.

### Interactive repository map: where things live

Always include a clickable hierarchical tree of the actual relevant files and directories, not a flat list or illustrative layout. Cover entry points, modules, configuration, tests and deployment artifacts where present. Collapse noisy or generated subtrees and label incomplete coverage.

- Tree card and detail card side by side at equal width (stacked on narrow screens). Rows show a caret, a small square dot in the area colour (tests, configuration, source, tooling) and the name; hover tints the row, selection is a soft accent pill. Expand/collapse and select directories and files by click or keyboard.
- The detail card shows the name as its title, a one-line responsibility, important symbols or child areas, and path chips that copy on click. No path text input and no Copy button.
- Open useful levels initially and preselect a meaningful entry point so the detail card is populated on load.
- Add a short task-to-file index ("I want to… → open this first") as compact rows of task text followed by path chips. Not a bordered table with button-like cells.
- Every task text is a link button: a click scrolls to the repository map, expands the ancestors of the task's first path, selects that tree entry and fills the detail card. Every first path must therefore exist as a tree entry; add the entry to the tree when it is missing. Path chips keep copy on click. The hint line says both: "Click the task text to show it in the repository map. Click a path to copy it."

## Evidence, reading path and mental model

For each major node, edge, behavior step, simulation rule and configuration variant, provide repository-relative path and symbol (line ranges when reliable) as path chips at the point of use. Mark each claim Verified, Documented or Assumption with a small coloured badge. Do not imply an external dependency was inspected when only its interface was visible.

Include a compact evidence and coverage section. Provide three to five ordered reading stops as a numbered list, each with a path chip and the question it answers.

Finish with **Mental model: take this with you**: distill the system into one memorable analogy or concise operational sentence and 3-5 source-grounded principles. Explain what each means for understanding or changing the system. Summarize the journey in a small visual if it adds clarity. Do not introduce new claims or repeat the file list.

## Acceptance checks

Before delivery, check all applicable items below; fix failures or disclose unavailable checks and evidence-dependent exceptions.

| Check | Pass condition |
|---|---|
| Continuous document | Starting at the top, scroll to Mental model without selecting a chapter; navigation anchors jump and all chapters remain rendered. |
| Space and legibility | At a 1600 px window, every diagram spans the content width with rendered scale ≥ 0.9; no SVG text renders below 11 px; no details panel sits beside a diagram; no wide empty gutter. |
| Visual style | Module hues are consistent across diagrams, cards, tree dots and table groups; nodes are tinted with coloured strokes; edges are curved with matching arrowheads and haloed labels. |
| Diagram behavior | Runtime edges animate on load with no control; click highlights a node and its neighbours; empty-space click and Esc clear; there are no Pause/Play or Clear selection buttons; reduced motion gives a static view. |
| Trace and lifecycle | Only Previous/Next, arrow keys and clicks move the step; nothing auto-advances; diagram and explanation change together; the failure path is visible in the diagram. |
| Data flow | One graph with flow filter chips; selecting a flow dims the others. |
| Simulation | At most three selectors plus one input; changing an input updates the output at once; two verified cases give different correct outputs. |
| Repository map | Expand/collapse, select a directory and a file; detail card updates with accurate path and responsibility; a path chip copies on click. Each task text in the task index selects its tree entry in the map. |
| Configuration | Where verified variants exist, the flow diagram and grouped comparison table match configuration and code; otherwise the single profile or explicit gap is shown. |
| Mental model | Final summary and principles are consistent with the source and previous diagrams. |
| Technical fidelity | Cross-check major nodes, edges, trace steps, rules and variants with source anchors; unknowns are marked. |
| Offline and layout | Open locally; no external requests or console errors; check wide and narrow layouts, keyboard controls and static fallbacks; no clipped labels or obscured navigation. |

If browser tools are unavailable, inspect HTML, SVG, scripts and anchors statically and compute the diagram scale from `viewBox` width and column width; report missing interactive checks rather than claiming success. Do not treat valid HTML alone as proof of working interactivity.
