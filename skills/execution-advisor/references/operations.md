# Operations

Operations are how the work gets done repeatedly: onboarding customers, delivering the service, handling support, closing the books. Early on they're often improvised; as volume grows, improvisation breaks.

## Thinking in production terms

Most business activities, even knowledge work, can be seen as a process that turns inputs into outputs:

- **Find the limiting step:** the slowest or most constrained step determines the pace of the whole process. Build the process around it and protect it.
- **Catch problems at the lowest-value stage:** fix errors as early as possible, before more work is added on top of a defect.
- **Inspect smartly:** check at the points where problems are most likely or most costly, not everywhere.
- **Build buffers** where variability is high, so one delay doesn't stop everything.

## Indicators

- Choose a few indicators that show the health of each key process (volume, time, quality, cost).
- **Pair indicators** so improving one doesn't silently worsen another: speed with error rate, volume with quality, cost with customer satisfaction.
- Use **leading indicators** that warn of problems before results suffer (for example, support tickets per new user before churn rises).
- Review them in the operating rhythm (see `operating-rhythm.md`).

## Documenting processes

- Document a process once it has been done several times and works.
- Keep it short: purpose, steps, owner, inputs, outputs, and what to do when something goes wrong.
- Store processes where the team works, and update them when they change.
- Automate steps that are repetitive, rule-based, and stable; don't automate a process that's still changing.

## Signs operations need attention

- The same problems recur.
- Only one person knows how to do something critical.
- Quality drops when volume grows.
- The founder is involved in every routine task.
- Customers notice inconsistencies.

## Regulated and sensitive operations

In sectors like payments or health, some processes (identity checks, reconciliation, incident handling, data protection) are also compliance obligations. Document them carefully, assign clear owners, keep records, and review them with specialists.

## Common mistakes

- Optimizing steps that aren't the bottleneck.
- Measuring only volume or speed, so quality degrades unnoticed.
- Writing long process manuals nobody reads.
- Automating too early.
