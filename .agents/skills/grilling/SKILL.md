---
name: grilling
description: Interviews the user relentlessly, one question at a time with a recommended answer, until every branch of a plan's design tree is resolved. Use when the user says "stress-test this plan", "poke holes in this design", "interview me about this", "challenge my thinking", or when another skill needs an interview. Do not use for a single clarifying question, or for facts the agent can look up itself.
metadata:
  version: 2.0.0
  status: active
  last-reviewed: 2026-12-30
  risk: low
  owner: ContextEngineering maintainers
  source-repository: https://github.com/Tariatan/ContextEngineering
  adapted-from: https://github.com/mattpocock/skills (skills/productivity/grilling, MIT, Copyright (c) 2026 Matt Pocock)
---

# Grilling

Interview the user relentlessly until you reach a shared understanding of a plan, decision or idea.

## Critical

- Do not act on the outcome until the user confirms you have reached a shared understanding.

## Scope

- Use for: stress-testing a plan, decision or idea by interview; the interview step inside another skill.
- Not for: a single clarifying question; looking up facts (do that yourself, see Step 2).
- Prerequisites: none.

## Instructions

1. **MAP**: Map the subject as a **design tree**: every decision branches into the decisions that hang off it. Expected: the root decisions named.
2. **LOOK UP FACTS**: When a decision needs a fact you can look up, dispatch a sub-agent to find it. While a lookup runs, you can ask about an independent decision. If all remaining decisions depend on pending results, wait for them. Expected: only decisions that require the user's judgment go to the user.
3. **ASK**: Choose one decision whose prerequisites are settled. Ask exactly one numbered question, even when several decisions are ready. Give your recommendation and phrase the question so "yes" accepts it. Wait for the user's reply. Expected: one question about one decision per message.
4. **UPDATE**: Apply the reply to every branch it resolves. Return to Step 2 for any open decisions. Expected: the next question reflects the reply and skips decisions already settled.
5. **CLOSE**: Once every branch is resolved, summarize the decisions and ask the user to confirm the summary in a separate turn. Expected: the user confirms or reopens a decision.

## Question format

```
❓ **Q1** - **Rollout**: Should we migrate one region at a time?

➡️ I recommend one region at a time to limit the impact of a failed migration.
```

## Examples

- "Grill this migration plan" → Ask Q1 above. Wait for the reply before choosing Q2.
- A caller skill says "resolve this ticket by interview" → Steps 1-5 run inside the caller. Result: settled decisions handed back to it.

## Troubleshooting

- **The agent asks the user for something it could have read from the repo** - cause: Step 2 skipped. Fix: dispatch the sub-agent and ask only the decisions.
