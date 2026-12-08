# Checklist: Rust

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## RS-01 · Unsafe code and FFI (CWE-119)

unsafe blocks without a SAFETY justification, transmute, from_raw_parts, set_len, get_unchecked, raw pointers from FFI with unchecked lengths or lifetimes, Send/Sync implemented manually; prefer #![forbid(unsafe_code)] in application crates.

## RS-02 · Injection (SQL / command) (CWE-89)

SQL built with format! (sqlx::query, diesel::sql_query, rusqlite execute) instead of bind parameters or the query! macros, Command::new("sh").arg("-c") with user input, program names chosen by the user.

## RS-03 · Panics and denial of service (CWE-400)

unwrap/expect, indexing or integer overflow on untrusted input in request handlers (a panic aborts the task or the process with panic = abort), unbounded bodies (axum DefaultBodyLimit, actix PayloadConfig), recursion on nested input, deserialization without size limits (bincode).

## RS-04 · TLS and outgoing requests (CWE-295)

danger_accept_invalid_certs/hostnames, custom rustls certificate verifiers that accept everything, TLS below 1.2, reqwest calls to user-supplied URLs without allow-list or redirect policy, clients without timeout.

## RS-05 · Cryptography and randomness (CWE-327)

md5/sha1/des/rc4 crates, ECB mode, SmallRng or seed_from_u64 for secrets instead of OsRng, passwords hashed without argon2/bcrypt/scrypt, secrets compared with == instead of subtle::ConstantTimeEq, keys kept in memory without zeroize.

## RS-06 · Authentication, sessions and access control (CWE-862)

jsonwebtoken Validation with signature, exp or aud checks disabled, routes added outside the authentication layer (axum route_layer order, actix wrap), missing ownership checks on path IDs, cookies without Secure/HttpOnly/SameSite, permissive CORS layers.

## RS-07 · Paths, XSS and output (CWE-22)

Paths joined from request values without rejecting .. and absolute paths (Path::join replaces the base with an absolute path), HTML built with format! or PreEscaped, templates with escaping disabled (|safe).

## RS-08 · Crates and build supply chain (CWE-1104)

Dependencies with RustSec advisories (cargo audit, cargo deny), build.rs or proc macros downloading or running code, git dependencies without a pinned rev, Cargo.lock not committed for binaries.

## RS-09 · Errors, logs and secrets (CWE-532)

Secrets or tokens in tracing/log fields, structs holding secrets with a derived Debug printed by {:?} or #[instrument] (use secrecy::SecretString or skip the field), error details returned to clients, database URLs with credentials logged at startup.
