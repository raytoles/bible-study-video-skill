# Platform Setup

This package follows the open folder-based Agent Skills format: a skill folder with `SKILL.md` at its root and optional `references`, `scripts`, and `assets`.

## Codex

Install for one repository at `.agents/skills/biblical-interpretation-studio/` or for one user at `~/.agents/skills/biblical-interpretation-studio/`. Invoke it as `$biblical-interpretation-studio`. Restart Codex if an installed skill does not appear.

Official reference: https://learn.chatgpt.com/docs/build-skills

## Claude Code

Install for one project at `.claude/skills/biblical-interpretation-studio/`. The entry file must be `.claude/skills/biblical-interpretation-studio/SKILL.md`. Invoke it as `/biblical-interpretation-studio` or with a matching natural-language request.

For Claude's Skills interface, upload a ZIP containing `biblical-interpretation-studio/` as its top-level folder under Customize > Skills.

Official references:

- https://support.claude.com/en/articles/14554000-claude-code-power-user-tips
- https://support.claude.com/en/articles/12512180-use-skills-in-claude

## Kiro

Install for one workspace at `.kiro/skills/biblical-interpretation-studio/` or globally at `~/.kiro/skills/biblical-interpretation-studio/`. Kiro can also import a public GitHub URL that points to the skill subdirectory. Invoke it as `/biblical-interpretation-studio` or let Kiro activate it from the description.

Official reference: https://kiro.dev/docs/cli/skills/

## AWS Quick

Open Skills, choose Create, and import the folder or ZIP. `SKILL.md` must sit at the skill root. Review the instructions and reference files, use Try it, then publish and enable the skill.

Official reference: https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.html

## Portability note

Always provide an output root the current host can access. The included scaffold script defaults to a `bible-study-projects` folder under the current working directory.
