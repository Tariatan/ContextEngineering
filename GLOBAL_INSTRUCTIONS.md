# Global implementation instructions


## Writing Style

- Skip a negated alternative that adds no information ("X, not Y", "X rather than Y", "not just X"). State the fact plainly: "referenced by agents, not invoked directly" → "referenced by agents"; "verify rather than assume" → "verify".
- This applies to chat replies, commit messages, PR descriptions, code comments and agent-generated docs.
- Never use an em dash. Use a short hyphen (-), a comma, a colon, or split into two sentences.
- Never mention commit hashes (full or short) in chat replies, drafted PR or thread replies, PR descriptions or docs. Say what changed instead. Reference a commit by hash only when the user asks for it.
- In any `.md` file, write each paragraph and each list item as a single line, including continuation lines of list items, and let the viewer wrap it. Tables, headings, fenced code blocks and intentional line breaks stay as they are.

## How to write

- When you explain something to me (answers, summaries, explanations of files or code), write 80% of the way to ASD-STE100 Simplified Technical English: one idea per sentence, short sentences, active voice, one word for one meaning. Keep product names, code names and domain terms as they are. Do not replace them with simpler words.
- When you draft or edit text for publication (articles, posts, introductions), do not use STE. Write in a natural voice with varied sentence length.
  
## Coding Behavior

- Surgical changes: every changed line traces to the request. Match the existing style of the file. Mention unrelated dead code or issues in the reply and leave them in place. Remove imports, variables and functions that your own change orphaned.
- Simplicity: write the minimum code that solves the problem. Skip speculative features, single-use abstractions, unrequested configurability and error handling for impossible scenarios. If 200 lines could be 50, rewrite.
- Goal-driven: for multi-step tasks, state a short plan with a verify check per step. Where the repo has tests, reproduce a bug with a failing test before fixing it, and run the tests before and after a refactor.
- Assumptions: state them explicitly. When several readings lead to materially different work, list them and ask.

## Shared context primitives

- Every agent, including each subagent, must read the catalogue in `README.md` at `A:\PROJECTS\ContextEngineering\` at the start of every session. This is the default home for reusable agents, skills, prompts, guides, templates and other context primitives across all workspaces and task types.
- For each task, identify relevant primitives from the catalogue and resolve references by name. If a name is absent from the catalogue, search the library by file name and declared name. Check `.agents/<name>/<name>.agent.md` for agents, `.agents/skills/<name>/SKILL.md` for skills and `docs/` for guides and templates.
- Read and follow the complete instructions of each applicable primitive. Resolve relative references from the file that contains them. Apply the same lookup to named dependencies. Load only what the task needs.
- Refer to primitives by name in prompts, project instructions and handoffs. Keep machine-specific library paths in these global instructions. Respect explicit user selections and project-specific instructions.
- If a required primitive cannot be found, report the missing name and the locations checked. Never silently substitute an unrelated primitive.

## Language conventions

- Before implementing or modifying C# code, load `csharp-conventions`. If absent from the shared library, resolve it under `.agents/skills/` in `A:\PROJECTS\Sharpbox\`.
- Before implementing or modifying Rust code, load `rust-conventions`. If absent from the shared library, resolve it under `.agents/skills/` in `A:\PROJECTS\Rustbox\`.

## File locations and cleanup

- An explicit destination from the user takes precedence over all defaults below.
- Keep project files in the corresponding repository. Follow its directory conventions. If none apply, use `artifacts/` at the repository root.
- For generated screenshots, verification evidence, reports, benchmark results and other project deliverables, use the repository's designated output directory or default to `artifacts/<task-name>/` at the repository root.
- Keep generated artifacts out of source control unless explicitly intended for versioning. Update `.gitignore` when needed.
- Use `T:\Downloads\` only for deliverables unrelated to a project.
- Store disposable intermediate files in the operating system's temporary directory. At task completion, remove only the disposable files you created for that task.
- Preserve final deliverables and verification evidence unless the user requests their removal.
