# Checklist: Java

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## JV-01 · Injection (SQL / JPQL / OS / LDAP / EL) (CWE-89)

Concatenated queries instead of PreparedStatement or bound parameters, Runtime.exec / ProcessBuilder with user input.

## JV-02 · Unsafe deserialization (CWE-502)

ObjectInputStream on untrusted data, Jackson default typing, XMLDecoder, XStream without allow-list.

## JV-03 · XML external entities (XXE) (CWE-611)

DocumentBuilderFactory / SAXParserFactory / XMLInputFactory without secure-processing and disallow-doctype-decl.

## JV-04 · Spring Security configuration (CWE-862)

csrf().disable() on session-based apps, permitAll on sensitive routes, missing method security, wildcard CORS with credentials, actuator endpoints exposed.

## JV-05 · Authentication and session (CWE-287)

Passwords stored with NoOpPasswordEncoder or a fast hash (MD5, SHA-1, plain SHA-256) instead of BCrypt, Argon2 or SCrypt; JWT without signature/exp/aud checks; alg=none accepted.

## JV-06 · Weak cryptography (CWE-327)

MessageDigest with MD5 or SHA-1 instead of SHA-256+; DES or AES/ECB instead of AES/GCM; static IV; java.util.Random instead of SecureRandom for secrets; custom TrustManager accepting all certificates.

## JV-07 · Path traversal and file upload (CWE-22)

new File(userInput), unchecked zip entries (Zip Slip), missing type/size checks.

## JV-08 · Secrets and logging (CWE-798)

Credentials in application.properties / code, sensitive data in logs, log injection via unsanitized input.

## JV-09 · Open redirect and SSRF (CWE-918)

sendRedirect or redirect: with request values, RestTemplate/WebClient/HttpClient calling URLs supplied by the client without an allow-list.

## JV-10 · Error handling and information exposure (CWE-209)

Stack traces or exception messages returned to clients, server.error.include-stacktrace, printStackTrace, verbose @ExceptionHandler responses.

## JV-11 · Cookies and session management (CWE-614)

Session cookies without Secure/HttpOnly/SameSite, no session fixation protection, session ids in URLs, missing timeout or logout invalidation.

## JV-12 · Concurrency and shared state (CWE-362)

Request or user data stored in fields of singleton beans, check-then-act races on balances, quotas or one-time tokens (TOCTOU).
