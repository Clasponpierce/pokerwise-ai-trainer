# Security policy

## Supported versions
Only the latest release of Riverwise receives security fixes. The app checks for updates once a day (you can turn this off in the app menu).

## Reporting a vulnerability
Please **do not** open a public issue. Report privately through
[GitHub Security Advisories](https://github.com/Clasponpierce/pokerwise-ai-trainer/security/advisories/new).
Include the version, the operating system, steps to reproduce and, if possible, a sample file that triggers the problem.
We aim to reply within 72 hours and to ship a fix for confirmed issues within 14 days.

## Scope
Riverwise opens files it did not create and passes text to a language model, so these areas matter most:
- Crafted hand-history files that crash the importer, write outside the database or run code.
- Text inside a hand history (player chat, table names) that changes what the model is told to do. Hands are data; the model must never treat them as instructions.
- Crafted GGUF model files that exploit the bundled llama.cpp runtime.
- API mode: anything that sends more than the question, the counted figures and the selected hands, or sends them to a host other than the endpoint the user entered.
- Storage of the API key outside the operating system's keychain, or its appearance in logs and diagnostics.
- The updater: anything that could install an unsigned or tampered build.

Vulnerabilities in llama.cpp itself should also be reported upstream; we update the bundled runtime as soon as fixes are released.

## What Riverwise does not do
It has no account system and sends no telemetry. With the local model it makes no network requests except the update check. It does not read poker clients, their memory or their network traffic.
