# Checklist: APIs e endpoints

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## API-01 · Broken object-level authorization (BOLA/IDOR) (CWE-639)

Endpoints taking an object id that do not verify that the caller owns or may access that object.

## API-02 · Broken authentication (CWE-287)

Missing auth on endpoints, weak token validation, no rate limit or lockout on login, credentials in query strings.

## API-03 · Broken function-level authorization (CWE-285)

Admin or privileged routes reachable by regular users, role checks missing on write verbs (PUT/PATCH/DELETE).

## API-04 · Mass assignment and excessive data exposure (CWE-915)

Binding request bodies directly to entities, responses returning internal fields (password hashes, internal ids, tokens).

## API-05 · Input validation (CWE-20)

No schema validation, unbounded page sizes, unbounded payloads, missing content type checks.

## API-06 · Resource consumption (CWE-770)

No rate limiting or quotas, expensive queries without limits, unbounded file uploads.

## API-07 · Security misconfiguration (CWE-16)

Wildcard CORS with credentials, verbose errors, missing security headers, exposed docs/actuator/debug endpoints in production.

## API-08 · SSRF and unsafe consumption of third-party APIs (CWE-918)

Fetching user-supplied URLs, trusting upstream data without validation, following redirects blindly.

## API-09 · Inventory and versioning (CWE-1059)

Old API versions or undocumented endpoints still exposed.

## API-10 · Token and OAuth/OIDC validation (CWE-347)

JWT accepted without checking signature, algorithm, iss, aud and exp; redirect_uri not matched exactly; missing state/nonce/PKCE; long-lived tokens without revocation.

## API-11 · Sensitive business flows (CWE-799)

Purchase, sign-up, password reset or invitation flows that can be automated or replayed: no rate limit, no idempotency key, race conditions on balances or one-time codes.

## API-12 · Webhooks and callbacks (CWE-345)

Incoming webhooks without signature or timestamp verification, outgoing callbacks to user-supplied URLs without SSRF protection.

## API-13 · Error responses (CWE-209)

Stack traces, SQL errors or internal paths in responses; different messages that reveal whether an account exists (user enumeration).

## API-14 · HTTP parsing and proxy desync (CWE-444)

Proxy and application that disagree on request boundaries (Content-Length and Transfer-Encoding both accepted, HTTP/2 downgraded without normalization); method override headers or parameters (X-HTTP-Method-Override, _method) that bypass checks made on the HTTP verb; duplicated parameters or headers read differently by the WAF, the proxy and the application (parameter pollution).

## API-15 · Header injection (CRLF) and Host header trust (CWE-113)

Request values copied into response headers, Location redirects or cookies without rejecting CR and LF characters; Host or X-Forwarded-Host header used to build absolute URLs (password reset links, redirects, cache keys) without an allow-list.

## API-16 · Validation before normalization (CWE-180)

Allow-lists, deny-lists or path checks applied before URL decoding, Unicode normalization (NFKC), case folding or path resolution; values decoded twice; security decision made on the raw value while the code uses the decoded one.

## API-17 · File upload (CWE-434)

Extension or Content-Type taken from the client without checking the content; uploaded files stored under the web root or served inline from the application origin; client file names used on disk; no limit on size, file count or archive expansion.
