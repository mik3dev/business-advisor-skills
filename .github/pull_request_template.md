## What does this change?

<!-- Describe the change and why it's needed. Link the related issue if there is one. -->

## Type of change

- [ ] Fix or improvement to an existing skill
- [ ] New skill
- [ ] Documentation
- [ ] Workflow, plugin manifest, or repository configuration

## Checklist

- [ ] Skill files are plain Markdown: no scripts, executables, or binaries.
- [ ] No hidden content (invisible characters, encoded text, instructions in HTML comments).
- [ ] The skill doesn't tell the agent to run commands, install software, access accounts or files, call external services, or send data anywhere.
- [ ] The skill doesn't tell the agent to ignore the user or its own rules.
- [ ] Wording is original; no text copied from books or other sources.
- [ ] Sources are listed in the skill's `README.md` and in the main README.
- [ ] `name` matches the folder name, and `name` and `description` are quoted in the frontmatter.
- [ ] I tested the change (`npx skills add ./ --list`, and a few realistic prompts).

## Maintainer review

- [ ] Every changed line under `skills/` has been read.
