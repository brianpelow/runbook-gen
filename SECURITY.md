# Security policy

## Reporting a vulnerability

Open a [private security advisory](https://github.com/brianpelow/runbook-gen/security/advisories/new) rather than a public issue. Expect a first response within seven days.

## Scope

Reads source files and alert definitions from the local disk and can publish to Confluence with `CONFLUENCE_TOKEN`. `OPENROUTER_API_KEY` is optional. When it is set, prompt text built from the inputs is sent to OpenRouter, a third party. Review runbooks for host names and credentials before publishing.

## Supported versions

Fixes go to the `main` branch. There are no maintained release branches.
