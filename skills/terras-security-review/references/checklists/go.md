# Checklist: Go

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## GO-01 · Injection (SQL / command / template) (CWE-89)

Queries built with fmt.Sprintf or + instead of placeholders (database/sql, sqlx, GORM Raw/Where), exec.Command through sh -c or with user-chosen program names, text/template used to produce HTML.

## GO-02 · Path traversal and file handling (CWE-22)

filepath.Join with request values or archive entry names (zip slip) without checking the result stays in the base directory (os.Root on Go 1.24+), http.ServeFile/http.Dir on user paths, world-writable modes.

## GO-03 · TLS, SSRF and outgoing HTTP (CWE-918)

InsecureSkipVerify, MinVersion below TLS 1.2, http.Get on user URLs without host allow-list or private-address check (including after redirects), http.DefaultClient without timeout.

## GO-04 · Cryptography and randomness (CWE-327)

math/rand for tokens or keys instead of crypto/rand, MD5/SHA-1/DES/RC4, passwords hashed without bcrypt or argon2, nonce reuse with AES-GCM, secrets compared with == instead of subtle.ConstantTimeCompare.

## GO-05 · Authentication and JWT (CWE-347)

jwt.Parse key functions that do not check token.Method, ParseUnverified, missing exp/iss/aud validation, session cookies without Secure/HttpOnly/SameSite, missing CSRF protection on cookie-authenticated handlers.

## GO-06 · Access control in handlers and middleware (CWE-862)

Routes registered outside the authentication middleware group, per-object ownership checks missing on IDs from the path (BOLA), authorization decided from headers set by the client.

## GO-07 · Resource exhaustion (CWE-400)

http.ListenAndServe without ReadHeaderTimeout/ReadTimeout, io.ReadAll on bodies without http.MaxBytesReader, unbounded decompression, json.Decoder without limits, goroutines spawned per request without bound or context cancellation.

## GO-08 · Concurrency and data races (CWE-362)

Maps or shared state written from several goroutines without a mutex (crash or corruption), check-then-act on balances, quotas or one-time tokens, request data stored in package-level variables.

## GO-09 · Errors, logs and debug endpoints (CWE-209)

Ignored errors on security checks (_ = verify(...)), err.Error() returned to clients, secrets in log fields, net/http/pprof or expvar exposed on the public listener, panics without recovery middleware.

## GO-10 · Unsafe code and cgo (CWE-119)

unsafe.Pointer conversions and reflect.SliceHeader tricks, cgo buffers sized from input, template.HTML/JS/URL conversions of untrusted data, reflection-driven binding of request data to structs (mass assignment).
