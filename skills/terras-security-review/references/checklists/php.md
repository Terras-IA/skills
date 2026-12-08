# Checklist: PHP / Laravel

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## PHP-01 · Injection (SQL / command / code) (CWE-89)

Queries built by concatenation or interpolation instead of PDO or mysqli prepared statements; system, exec, shell_exec, passthru, backticks with request data; eval, assert on strings, create_function, preg_replace with /e.

## PHP-02 · File inclusion and paths (CWE-98)

include/require of a path built from the request (LFI/RFI), allow_url_include on, file_get_contents/fopen/readfile on request data (path traversal, SSRF, php:// and phar:// wrappers), uploads stored under the web root with an executable extension.

## PHP-03 · Output escaping (XSS) (CWE-79)

echo, print or <?= of request or database values without htmlspecialchars(..., ENT_QUOTES, 'UTF-8'); templates (Twig, Blade) with autoescape off, |raw or {!! !!}.

## PHP-04 · Deserialization and type juggling (CWE-502)

unserialize() of untrusted data without allowed_classes, phar:// paths reaching file functions, loose comparisons (==, in_array without strict, switch) on tokens, hashes or passwords instead of hash_equals and ===.

## PHP-05 · Sessions, passwords and randomness (CWE-384)

Session id not regenerated at login (session_regenerate_id), cookies without Secure/HttpOnly/SameSite, md5/sha1 password hashes instead of password_hash, rand/mt_rand/uniqid for tokens instead of random_bytes.

## PHP-06 · Configuration exposed (CWE-209)

display_errors on in production, phpinfo() reachable, .env or composer files served by the web server, expose_php on, framework debug mode (APP_DEBUG=true) in production.
