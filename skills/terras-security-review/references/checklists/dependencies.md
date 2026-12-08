# Checklist: Dependências

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## SC-01 · Known vulnerable versions (CWE-1395)

Direct and transitive dependencies matching a published advisory; prefer scanning the lockfile, which lists the exact resolved versions.

## SC-02 · Reproducible resolution (CWE-1357)

No committed lockfile, or a build that ignores it (npm install instead of npm ci, unpinned requirements without hashes); wildcard, latest or dynamic versions.

## SC-03 · Dependency confusion and registries (CWE-829)

Internal packages resolvable from a public registry, extra package indexes, registries over HTTP, scopes or groups not reserved on public registries.

## SC-04 · Untrusted sources (CWE-829)

Dependencies installed from VCS branches, URLs, local paths or unreviewed forks.

## SC-05 · Install-time code execution (CWE-829)

preinstall/postinstall scripts, setup.py doing network calls, build plugins that download and run code.

## SC-06 · Abandoned or typosquatted packages (CWE-1104)

Unmaintained packages, names close to popular ones, packages with a sudden ownership change.

## SC-07 · Lockfile integrity (CWE-494)

Integrity hashes missing or removed, resolved URLs pointing to unexpected hosts or registries, lockfile changes not matching the manifest change in the same diff.

## SC-08 · Vendored and copied code (CWE-1104)

Third-party code copied into the repository without version or origin, never updated, or modified locally without tracking.

## SC-09 · Update policy (CWE-1104)

No automated update tool (Renovate, Dependabot), no deadline for fixing critical advisories, end-of-life runtimes or frameworks.
