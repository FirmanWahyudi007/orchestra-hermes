# Contributing to AI Company OS (CLI Edition)

## Development Certificate of Origin (DCO)

By contributing, you certify that you wrote the contribution or have the right to submit it under this project's MIT license.

Add a sign-off to every commit:

```bash
git commit -s -m "type(scope): message"
```

This adds:

```txt
Signed-off-by: Your Name <you@example.com>
```

## Contribution rules

- Keep MVP CLI-first.
- Do not add telemetry without explicit opt-in and privacy notice.
- Do not log secrets, API keys, tokens, or passwords.
- Prefer small PRs.
- Update docs and examples when changing commands.
- Run smoke test before submitting:

```bash
aioco smoke-test
```

## Security

Do not include credentials in issues, pull requests, logs, task briefs, prompts, or outputs.

If you find a security issue, report privately to project owner before public disclosure.
