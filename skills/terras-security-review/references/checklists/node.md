# Checklist: Node.js

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## TS-01 · Injection (SQL / NoSQL / command) (CWE-89)

Template literals in query, $queryRawUnsafe, TypeORM where/orderBy strings, Sequelize literal, request objects passed as MongoDB filters ($ne, $gt, $regex operators), child_process exec or shell: true with user input.

## TS-02 · Input validation and type confusion (CWE-20)

Handlers trusting TypeScript types at runtime instead of a schema (zod, class-validator, ajv), NestJS ValidationPipe without whitelist/forbidNonWhitelisted, arrays or objects where strings are expected (qs parsing, ?a[]=x), req.body spread into models (mass assignment).

## TS-03 · Authentication and JWT (CWE-287)

jwt.verify without a fixed algorithms list, jwt.decode used for authorization, hard-coded signing secrets, missing exp/iss/aud checks, Passport strategies that do not reject unknown users, session cookies without httpOnly/secure/sameSite, session not regenerated at login.

## TS-04 · Authorization in routes, guards and resolvers (CWE-862)

Express routers or NestJS controllers without auth middleware/guards, guards that return true on errors, missing ownership checks on IDs (BOLA), GraphQL resolvers and field resolvers without authorization, introspection enabled in production.

## TS-05 · Code execution and deserialization (CWE-94)

eval, new Function, vm or vm2 used as a sandbox, node-serialize unserialize, require/import with user-chosen paths, template engines compiling user templates (SSTI in pug, ejs, handlebars), prototype pollution through deep merges.

## TS-06 · SSRF, redirects and outgoing requests (CWE-918)

axios/fetch/got on user-supplied URLs without host allow-list and private-address check (including after redirects and DNS rebinding), res.redirect to request values, rejectUnauthorized: false or NODE_TLS_REJECT_UNAUTHORIZED=0.

## TS-07 · HTTP hardening and resource limits (CWE-400)

Missing helmet (or equivalent headers), permissive CORS with credentials, huge body limits, no rate limiting on login and expensive routes, trust proxy set to true, express.static serving dotfiles or the project root, ReDoS in validation regexes.

## TS-08 · Errors, logging and secrets (CWE-209)

Stack traces or error.message returned to clients, NODE_ENV not set to production, secrets or tokens in logs, .env files committed or served, secrets compared with === instead of crypto.timingSafeEqual.

## TS-09 · Files and uploads (CWE-22)

Paths built from req.params or uploaded file names (path.join does not prevent ../), multer without file size, count and type limits, uploads stored in a served directory, archives extracted without entry name checks (zip slip).
