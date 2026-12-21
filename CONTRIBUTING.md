# Contributing

Thanks for your interest in improving these skills. Contributions are welcome: fixes, clearer guidance, better templates, or new skills that fit the collection.

## Before you start

- For anything larger than a small fix, open an issue first to discuss the idea.
- For security problems, follow [SECURITY.md](SECURITY.md) instead of opening an issue.

## Rules for skills

These skills are instructions that AI agents follow on other people's machines, so the bar for changes is high.

1. **Plain text only.** Skills are Markdown. Don't add scripts, executables, binaries, or files that an agent would run.
2. **No hidden content.** No invisible or zero-width characters, encoded text, HTML comments with instructions, or anything a reviewer can't read plainly.
3. **No actions beyond advice.** A skill must not tell the agent to run commands, install software, access accounts or files, call external services, or send data anywhere.
4. **No overriding the user or the agent's rules.** A skill must not tell the agent to ignore the user, hide information, or bypass its own guidelines.
5. **Original wording.** Describe methods in your own words. Don't copy text from books, articles, or other sources. Short, attributed references are fine.
6. **Cite your sources.** List the books or methods a skill is based on in its `README.md` and in the [Sources](README.md#sources) section of the main README.
7. **Honest and safe advice.** Don't present legal, tax, financial, or medical guidance as definitive; point to professionals where it matters. Don't invent data or claim current facts the skill can't verify.

## Structure of a skill

```
skills/<skill-name>/
├── SKILL.md        # Required: frontmatter (name, description) + core instructions
├── README.md       # Human-facing description and sources
├── references/     # Detailed guidance, loaded on demand
└── assets/         # Templates
```

- `name` in `SKILL.md` must match the folder name. Quote `name` and `description` in the frontmatter (descriptions often contain `: `, which breaks unquoted YAML).
- Keep `SKILL.md` short: stance, scope and handoffs, when to load each reference, and response format.
- Keep each skill self-contained: don't reference files in another skill's folder. Refer to other skills by name in a "Scope and handoffs" section, and say in the description what the skill doesn't cover.
- Write in English. Skills should reply in the user's language.

## Testing your change

```bash
# Run the same checks as CI: Markdown only, valid frontmatter,
# no hidden characters or HTML comments, and a list of lines to review
python3 -m pip install pyyaml
python3 scripts/validate_skills.py

# Check that the skills are discovered by the skills CLI
npx skills add ./ --list

# Validate the Claude Code plugin marketplace
claude plugin validate .
```

Try the skill with a few realistic questions and check that it activates when it should, and that other skills don't activate instead.

## Pull requests

- Keep each pull request focused on one change.
- Fill in the pull request checklist.
- The **validate** check must pass. It fails on non-Markdown files, invalid frontmatter, hidden characters, and HTML comments, and it flags lines and links for the reviewer.
- All changes to `main` go through review. Changes to `skills/` are reviewed line by line before merging.
- Workflows from first-time and external contributors need approval before they run.

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
