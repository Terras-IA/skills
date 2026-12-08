# Checklist: Configuração, contêiner e arquivos de agente

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## CFG-01 · Secrets in configuration (CWE-798)

Passwords, tokens, private keys in YAML/properties/env files, Dockerfiles, CI variables printed in logs, committed .env files.

## CFG-02 · Container hardening (CWE-250)

Running as root (no USER), privileged: true, added capabilities, host network/PID, mounted docker.sock, :latest tags, ADD from URLs.

## CFG-03 · CI/CD pipeline security (CWE-829)

Unpinned images/actions/includes, scripts piped from curl to shell, secrets exposed to untrusted merge requests, runners with excessive privileges.

## CFG-04 · Network exposure (CWE-668)

0.0.0.0 bindings, 0.0.0.0/0 ingress rules, databases or admin ports exposed, plain HTTP for sensitive traffic.

## CFG-05 · TLS and cryptographic settings (CWE-326)

TLS < 1.2, weak ciphers, disabled certificate verification, self-signed certificates in production.

## CFG-06 · Debug and default settings (CWE-1188)

DEBUG enabled, default credentials, sample accounts, verbose error pages, directory listing.

## CFG-07 · Logging and audit (CWE-778)

No audit trail for authentication and admin actions, sensitive data in logs.

## CFG-08 · Permissions and file modes (CWE-732)

chmod 777, world-writable volumes, overly broad IAM/RBAC roles or wildcards.

## CFG-09 · Kubernetes workload hardening (CWE-250)

securityContext without runAsNonRoot: true, readOnlyRootFilesystem: true, allowPrivilegeEscalation: false or capabilities drop ALL; hostPath mounts; no resource limits; no NetworkPolicy.

## CFG-10 · RBAC and service accounts (CWE-269)

Wildcard verbs or resources, cluster-admin bindings, default service account used, service account tokens mounted where the API is not needed.

## CFG-11 · Reverse proxy and HTTP headers (CWE-693)

Missing HSTS, CSP, X-Content-Type-Options and frame-ancestors; server version disclosed; directory listing; wildcard CORS headers; untrusted X-Forwarded-* accepted.

## CFG-12 · Data services and storage (CWE-306)

Databases, caches or search engines without authentication, empty or default passwords, public buckets, no encryption at rest, no TLS between the application and the service (see CFG-14).

## CFG-13 · WAF and request filtering (CWE-693)

WAF disabled, left in detection-only mode or not inspecting request bodies; broad rule exclusions (whole rule ranges or attack tags) instead of one rule for one parameter; backend reachable without going through the WAF or CDN; WAF used as the only fix for a known vulnerability.

## CFG-14 · Encrypted connections to back-end services (CWE-319)

Directories, databases, message brokers, caches, mail or file servers reached in clear text (ldap://, ftp://, amqp://, redis://, sslmode=disable, useSSL=false, encrypt=false, Kafka PLAINTEXT) instead of their TLS variant (ldaps:// or required STARTTLS, sftp, amqps://, rediss://, SASL_SSL); optional STARTTLS that falls back to clear text; TLS without certificate or host name verification (TLS_REQCERT never, trustServerCertificate=true, sslmode=require instead of verify-full).

## CFG-15 · Instructions for AI assistants (CWE-1427)

Changes to files that steer an AI assistant (AGENTS.md, CLAUDE.md, .cursorrules, .github/copilot-instructions.md, *.prompt.md, .claude/ or .cursor/ rules, .mcp.json and other MCP server lists): new MCP servers or hooks, commands run without confirmation, permissions widened, instructions to skip a review, to push, to call a URL or to read secrets; hidden characters (Unicode tags, bidirectional or zero-width characters) in any file the assistant reads.
