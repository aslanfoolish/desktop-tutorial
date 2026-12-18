# Enterprise AI Transformation Playbook

**企业 AI 转型实战手册** — a practical, open-source playbook for turning AI
ambition into one measurable business loop at a time.

Maintained by **AI for Z** ([@aslanfoolish](https://github.com/aslanfoolish)),
an enterprise AI transformation practitioner working with brand owners and
executive teams on AI strategy implementation and organisational change.

> Status: early-stage and actively maintained. This project publishes the
> methods, worksheets, and small tools used in real transformation work —
> desensitized, with no client data — so other practitioners and teams can
> reuse, critique, and improve them.

## Why this exists

Most enterprise AI efforts fail in a predictable way: tools are bought before
a scenario is chosen, impact is promised before a baseline is frozen, and
headcount is cut before the process changes. The result is AI islands,
disputes about value, and a destabilised team.

This playbook takes the opposite order:

1. **Pick one loop** — one real business loop, not a company-wide rollout.
2. **Freeze the baseline** — measure today before promising tomorrow.
3. **Change ownership** — name one owner and one stop condition.
4. **Pilot small, with support in the workflow** — prove it where work happens.
5. **Do the maths, then scale** — expand only what the numbers justify.

One loop. One baseline. One stop condition.

## What's inside

| Path | What it is |
|---|---|
| [`docs/ai-transformation-loop.md`](docs/ai-transformation-loop.md) | The five-step delivery logic, with acceptance criteria per step |
| [`docs/why-loop-before-tools.md`](docs/why-loop-before-tools.md) | How AI islands form, and the one-minute test for any AI tool |
| [`docs/freeze-the-baseline-checklist.md`](docs/freeze-the-baseline-checklist.md) | The 7 numbers to lock before a pilot, and the 5 attributes each needs |
| [`docs/active-learning-for-agents.md`](docs/active-learning-for-agents.md) | A triage-first workflow so AI agents learn instead of declaring "can't do it" |
| [`docs/framework-distillation.md`](docs/framework-distillation.md) | Turning articles, talks, and cases into reusable, testable frameworks |
| [`templates/`](templates/) | Fill-in worksheets: loop selection, baseline & acceptance, weekly review |
| [`tools/readiness_check.py`](tools/readiness_check.py) | A dependency-free CLI that scores whether a loop is ready to pilot |
| [`ROADMAP.md`](ROADMAP.md) | Where this project is going |

## Quick start

Score a candidate pilot loop (10 questions, each 0–2):

```bash
python3 tools/readiness_check.py --answers 2,2,1,2,1,0,2,1,2,1
python3 tools/readiness_check.py --questions   # see what each answer means
```

Then work through the worksheets in [`templates/`](templates/) with the loop
owner before building anything.

## Who this is for

- Brand owners and executives who are anxious about AI but lack a landing path
- Transformation leads and FDE-style practitioners embedding AI in real workflows
- Teams that want acceptance criteria, not AI theatre

## Contributing

Issues, critiques, and real-world case notes (desensitized) are welcome.
See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

[MIT](LICENSE)
