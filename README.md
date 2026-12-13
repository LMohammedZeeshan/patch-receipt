# Patch Receipt

Patch Receipt is an Agent Skill for verifying AI-assisted code changes. It links each requested outcome to a concrete check and asks the agent to report what the check actually demonstrated. It is useful for bugs, refactors, and reviews where a green test suite alone may leave the changed behavior untested.

## Install in a project

Place [SKILL.md](SKILL.md) at the path for your agent. Then start a session in that project and invoke the skill with your task.

| Agent | Project path | Invoke |
| --- | --- | --- |
| Codex | `.agents/skills/patch-receipt/SKILL.md` | `$patch-receipt` |
| Claude Code | `.claude/skills/patch-receipt/SKILL.md` | `/patch-receipt` |

The [Codex skills guide](https://learn.chatgpt.com/docs/build-skills) and [Claude Code skills guide](https://code.claude.com/docs/en/skills) describe the project paths. The skill follows the [Agent Skills format](https://agentskills.io/specification) and consists of instructions in Markdown.

## Try it on a bug

In a local copy of this repo, run `python example_limit.py --limit 0`. The exercise deliberately accepts zero and exits successfully. Run `python example_limit.py` to see the three default results, then ask your agent to fix it.

> Use Patch Receipt to fix `--limit 0` in `example_limit.py`. Reject zero with a clear usage error and keep the existing default when the flag is omitted.

### Example receipt

- **Changed** `--limit 0` now exits with a usage error. Omitting the flag still uses the default.
- **Verified** Ran `python example_limit.py --limit 0` and `python example_limit.py`. The first invocation exited with code 2 and printed the expected error. The second returned the default three results.

When only an internal parser test is available, the receipt should say that the parser rejected zero and that the command’s exit code and message still need a check. This is what makes the receipt useful during review.

## Inspiration

[Ponytail](https://github.com/DietrichGebert/ponytail) inspired the lightweight coding-agent format. Patch Receipt focuses on matching claims to evidence after a code change. This project is released under the [MIT License](LICENSE).
