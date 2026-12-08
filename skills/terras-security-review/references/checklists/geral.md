# Checklist: Geral (vale para toda revisão)

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## GEN-01 · Prevent information disclosure (CWE-200)

Sensitive information exposed through program output, logs, debugging statements, error messages, API responses or tool execution output; complete objects, variables, data structures, environment variables, configurations or execution results dumped without checking that they are safe to disclose. Apply least disclosure: output only the minimum needed, redact sensitive data, never expose secrets or confidential information; when in doubt, do not disclose.

## GEN-02 · Secrets in logs and stored data (CWE-532)

Tokens, passwords, API keys, session cookies or Authorization headers written to logs, traces, metrics or audit events; URLs that carry credentials (user:password@host, database URLs, tokens in the query string) logged or returned as they are; secrets stored in a database, cache, file or report without being masked, hashed or encrypted first; excerpts, error messages or tool results that echo a secret back. Mask secrets before storing and before returning excerpts, strip credentials from URLs before logging them, and log an identifier instead of the secret.
