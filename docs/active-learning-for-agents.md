# Active Learning for AI Agents

A working mode for agents (and the humans directing them): **when you don't
know, learn; when you've learned, sediment it so next time is direct; never
declare "can't do it" without a learning pass.**

## Triage first

- **L0 — known and simple:** just do it.
- **L1 — check what exists:** memory, existing skills/playbooks, connectors.
- **L2 — unfamiliar or failed:** enter active learning (below).
- **L3 — high risk or client delivery:** deep research plus a human decision.

Not every task goes to GitHub. The process serves the task, not the reverse.

## Forced routing

Before saying any of these, run a learning pass first:

- "It can't be done" / "that needs a paid tool" / "you need to provide X"
- A step failed
- You're about to downgrade scope or deliver half
- The result doesn't match expectations

A "can't do it" that hasn't been through this pass is not a conclusion.

## Learn from the right source

- Tool or information gap → GitHub and official docs
- Method or judgment gap → primary sources and best real cases
- Permission or decision gap → ask the human, with a recommendation

## Safety before reuse

External code gets checked before it runs: maintenance activity, recent
updates, license, install scripts, telemetry. Never run unpinned remote
commands. Never hand credentials to a script you haven't read. Stars are not
trust.

## Sediment, don't hoard

- Preferences and facts → memory
- Operating rules → the agent's rulebook
- Project state → the project workspace
- Reusable methods → a methods ledger first

A method earns promotion to a standalone skill only after repeated real use
and improvement, with human approval. Skill count is not the goal; task fit,
efficiency, and quality are.
