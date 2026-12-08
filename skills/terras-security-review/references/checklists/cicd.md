# Checklist: Pipelines de CI/CD

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## CI-01 · Secrets in pipelines (CWE-532)

Variables not masked or not protected, secrets printed in logs, tokens in URLs or command lines, secrets available to merge requests from forks.

## CI-02 · Script injection through untrusted values (CWE-78)

Branch names, MR titles or parameters interpolated into shell steps (Jenkins sh with ${params.X}, GitLab script with $CI_COMMIT_BRANCH unquoted).

## CI-03 · Supply chain of pipeline code (CWE-829)

Remote includes, shared libraries, images and actions not pinned to a version or digest; scripts downloaded and executed without verification.

## CI-04 · Runner and agent isolation (CWE-250)

Shared or privileged runners for untrusted code, docker.sock mounts, docker-in-docker without TLS, persistent workspaces and caches shared between projects (cache poisoning).

## CI-05 · Protected branches and approvals (CWE-285)

Deploy jobs reachable from unprotected branches, no approval for production, pipelines editable by developers who also hold deploy credentials.

## CI-06 · Security gates (CWE-693)

Security jobs allowed to fail, skipped on some branches, or not blocking the merge.

## CI-07 · Artifacts and registries (CWE-494)

Artifacts readable by everyone, images pushed without scanning or signing, mutable tags used for releases.

## CI-08 · Debug output in pipelines (CWE-532)

CI_DEBUG_TRACE or shell tracing enabled in jobs that handle secrets, verbose tool flags that print headers or tokens.

## CI-09 · Credential lifetime and scope (CWE-1392)

Long-lived static cloud keys instead of OIDC federation, tokens with broader scope than the job needs, no rotation after people leave.

## CI-10 · Dependency installation in pipelines (CWE-1357)

Installs that bypass the lockfile (npm install, unpinned pip), caches shared across branches or projects, package managers pointed at unreviewed registries.
