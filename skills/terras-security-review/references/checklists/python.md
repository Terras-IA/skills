# Checklist: Python

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## PY-01 · Injection (SQL / command / template) (CWE-89)

String-built SQL, subprocess with shell=True or user input, os.system, Jinja2 from_string or render of untrusted templates.

## PY-02 · Unsafe deserialization (CWE-502)

pickle/marshal/shelve on untrusted data, yaml.load without SafeLoader.

## PY-03 · Dynamic code execution (CWE-95)

eval, exec, compile, __import__ driven by user input.

## PY-04 · Path traversal and file handling (CWE-22)

open/send_file/extractall with user-controlled paths, tarfile/zipfile without member validation, insecure temp files (mktemp).

## PY-05 · Weak cryptography and randomness (CWE-327)

Passwords hashed with a fast hash (MD5, SHA-1, plain SHA-256) instead of argon2, bcrypt or scrypt; MD5/SHA-1 for signatures or integrity; ECB mode; hard-coded keys or IV; random instead of secrets for tokens.

## PY-06 · TLS and SSRF (CWE-295)

verify=False, disabled hostname checks, requests to user-supplied URLs without an allow-list.

## PY-07 · Secrets and logging (CWE-798)

Credentials in code or defaults, secrets/PII in logs or exception messages.

## PY-08 · Debug and error exposure (CWE-489)

debug=True, stack traces returned to clients, assert used for authorization.

## PY-09 · Web framework settings (CWE-16)

Hard-coded SECRET_KEY, ALLOWED_HOSTS = ['*'], cookies without Secure/HttpOnly/SameSite, csrf_exempt views, mark_safe/Markup on user data, interactive docs or admin exposed in production.

## PY-10 · Access control (CWE-862)

Views or endpoints without an authentication dependency/decorator, missing per-object ownership checks, authorization done with assert (removed by -O), role checks only on the client.

## PY-11 · XML and parser hardening (CWE-611)

lxml or xml.* parsing untrusted input, resolve_entities/load_dtd/huge_tree enabled, no_network=False; prefer defusedxml.

## PY-12 · Resource exhaustion (CWE-400)

HTTP clients without timeout, unbounded reads (request.body, file.read()), regexes with nested quantifiers on user input (ReDoS), unbounded pagination or decompression.

## PY-13 · Mass assignment and model binding (CWE-915)

Request data spread into ORM models (**request.json, Model(**data)), Pydantic models with extra='allow' bound to entities, writable fields such as is_admin or owner_id.
