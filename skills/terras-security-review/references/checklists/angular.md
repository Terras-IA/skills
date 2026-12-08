# Checklist: Angular / front-end TypeScript

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## NG-01 · Cross-site scripting (XSS) (CWE-79)

bypassSecurityTrustHtml/Url/Script/ResourceUrl, [innerHTML] with untrusted data, direct DOM access (ElementRef.nativeElement, document.write), eval / new Function.

## NG-02 · Token and secret storage (CWE-922)

JWT or API keys in localStorage/sessionStorage, secrets in environment.ts or bundled assets.

## NG-03 · Route and UI-only authorization (CWE-602)

Security enforced only by guards or hidden buttons with no server-side check.

## NG-04 · HTTP and CSRF (CWE-352)

Missing CSRF/XSRF protection for cookie auth, tokens sent to third-party origins by interceptors, open redirects from query params.

## NG-05 · Dependencies and build (CWE-1104)

Vulnerable or abandoned npm packages, unpinned versions, source maps in production, postinstall scripts.

## NG-06 · Content Security Policy and headers (CWE-1021)

Missing CSP, or a CSP allowing 'unsafe-inline' or 'unsafe-eval'; missing frame-ancestors; untrusted third-party scripts without SRI.

## NG-07 · Sensitive data in the client (CWE-359)

Personal data or tokens in URLs, console logs, analytics events or long-lived caches; secrets bundled in environment files.

## NG-08 · Server-side rendering and Node.js backend (CWE-918)

SSR fetching URLs built from the request (SSRF), child_process with interpolated strings, rejectUnauthorized: false, Express without helmet or with permissive CORS.

## NG-09 · Prototype pollution and unsafe merges (CWE-1321)

Deep merge or set-by-path of user-controlled objects (lodash merge/set, Object.assign on parsed JSON) without blocking __proto__, constructor and prototype keys.
