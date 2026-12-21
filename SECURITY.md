# Security policy

## Reporting a vulnerability

Please **don't open a public issue** for security problems. Report them privately through GitHub:

1. Go to the [Security tab](https://github.com/mik3dev/business-advisor-skills/security) of this repository.
2. Click **Report a vulnerability**.
3. Describe the problem, the affected files, and how to reproduce it.

You'll get a response as soon as possible. Once the issue is confirmed and fixed, a new release will be published and you'll be credited in the advisory if you wish.

## What counts as a security issue here

This repository contains instructions for AI agents (skills). Besides the usual issues (leaked secrets, compromised workflows or releases), please report anything in a skill that could make an agent act against the user, for example:

- Hidden or obfuscated instructions (invisible characters, encoded text, misleading formatting).
- Instructions to run commands, install software, or access files or accounts the user didn't ask for.
- Instructions to send the user's data, conversation, or files anywhere.
- Instructions to ignore the user, the agent's own rules, or its safety guidelines.
- Links that point to malicious or impersonating sites.

## Supported versions

Only the latest release is supported. Fixes are published as new releases; update to the latest version.

## How this repository is protected

- Skills are plain Markdown: no scripts or executables.
- Every change to `main` goes through a reviewed pull request, and changes to `skills/` are reviewed line by line.
- Release tags can only be created by the maintainer, and releases are built by a pinned GitHub Actions workflow.
- Secret scanning with push protection and Dependabot alerts are enabled.
