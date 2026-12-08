#!/usr/bin/env python3
"""Pistas de segurança por padrão, com as regras de cyr-ius/security-review (Apache 2.0).

Varre arquivos ou pastas linha a linha com as regras de references/regras-upstream.toml e
imprime pistas para conferir. Uma pista não é achado: o agente lê o código em volta e decide.
Também lista os checklists de references/checklists/ que valem para as linguagens encontradas.

Uso:
  python3 -I scripts/pistas.py <arquivo-ou-pasta> [...]
  python3 -I scripts/pistas.py --alterados [--base origin/main]   # só arquivos do diff
  python3 -I scripts/pistas.py --json <pasta>

Trechos saem com segredos mascarados e caracteres invisíveis mostrados como <U+XXXX>.
Linhas com "secreview:ignore [ID ...]" saem em "suprimidas", para auditar a supressão.
"""

import argparse
import fnmatch
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

RAIZ_SKILL = Path(__file__).resolve().parent.parent
REGRAS = RAIZ_SKILL / "references" / "regras-upstream.toml"

PASTAS_IGNORADAS = {".git", "node_modules", "vendor", "dist", "build", ".venv", "venv",
                    "__pycache__", ".next", ".astro", "target", "bin", "obj", ".terraform"}
MAX_BYTES = 2_000_000
MAX_LINHA = 2000

POR_EXTENSAO = {
    ".py": "python", ".java": "java", ".ts": "typescript", ".tsx": "typescript",
    ".js": "javascript", ".jsx": "javascript", ".mjs": "javascript", ".cjs": "javascript",
    ".go": "go", ".cs": "csharp", ".cshtml": "csharp", ".razor": "csharp", ".rs": "rust",
    ".php": "php", ".rb": "ruby", ".erb": "ruby", ".kt": "kotlin", ".kts": "kotlin",
    ".tf": "terraform", ".hcl": "terraform", ".yml": "yaml", ".yaml": "yaml",
    ".properties": "config", ".ini": "config", ".env": "config", ".conf": "config",
    ".cfg": "config", ".toml": "config", ".json": "config", ".xml": "config",
    ".groovy": "jenkins", ".md": "agent-instructions", ".mdc": "agent-instructions",
    ".txt": "agent-instructions",
}
POR_NOME = {
    "dockerfile": "docker", "containerfile": "docker", ".gitlab-ci.yml": "gitlab-ci",
    "jenkinsfile": "jenkins", "androidmanifest.xml": "android", ".cursorrules": "agent-instructions",
    ".env": "config", ".mcp.json": "agent-instructions",
}
PAIS = {"gitlab-ci": ("yaml", "config"), "jenkins": ("config",), "terraform": ("config",)}
# Regras de outra linguagem que também valem para arquivos de instrução de agente (CLAUDE.md...)
EXTRAS = {"agent-instructions": {"CFG-006", "CI-001"}}

# linguagem -> checklists (mesmo mapa de prompts.LANGUAGE_DOMAINS do upstream)
CHECKLISTS = {
    "python": ("python",), "java": ("java",), "angular": ("angular",),
    "typescript": ("angular", "node"), "javascript": ("angular", "node"), "go": ("go",),
    "csharp": ("csharp",), "rust": ("rust",), "php": ("php",), "ruby": ("ruby",),
    "kotlin": ("kotlin", "java"), "android": ("kotlin",), "terraform": ("terraform", "config"),
    "config": ("config",), "yaml": ("config",), "docker": ("config",),
    "gitlab-ci": ("config", "cicd"), "jenkins": ("config", "cicd"),
    "agent-instructions": ("config",),
}
ARQUIVOS_DE_DEPENDENCIA = (
    "requirements*.txt", "pyproject.toml", "poetry.lock", "Pipfile.lock", "uv.lock",
    "package.json", "package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml",
    "pom.xml", "build.gradle", "build.gradle.kts", "go.mod", "Cargo.lock", "Cargo.toml",
    "packages.lock.json", "*.csproj", "*.fsproj", "Directory.Packages.props", "packages.config",
    "composer.json", "composer.lock", "Gemfile.lock", "bom.json", "*.cdx.json", "*.spdx.json",
)

SUPRESSAO = re.compile(r"secreview:ignore(?P<resto>[^\n]*)", re.IGNORECASE)
ID_REGRA = re.compile(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+\b")
INVISIVEIS = re.compile(
    "[؜᠎​-‏‪-‮⁠-⁤⁦-⁩﻿"
    "\U000e0000-\U000e007f\U000e0100-\U000e01ef]"
)
MASCARAS = (
    re.compile(r"(?i)((?:password|passwd|pwd|secret(?:[_-]?key)?|api[_-]?key|token|authorization)"
               r"[\"']?\]?\s*[:=]\s*[\"']?(?:(?:bearer|basic)\s+)?)"
               r"(?!(?:read|write|none|\[REDACTED\])(?:[\"'\s,;]|$))([^\"'\s,;]{4,})"),
    re.compile(r"()\b(gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{22,}|glpat-[A-Za-z0-9_-]{20,}"
               r"|xox[abprs]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{35}|(?:sk|rk)_live_[^\"'\s]{8,}"
               r"|npm_[A-Za-z0-9]{36})"),
    re.compile(r"(?i)(bearer\s+)([A-Za-z0-9._~+/=-]{12,})"),
    re.compile(r"()\b((?:AKIA|ASIA)[0-9A-Z]{16})\b"),
    re.compile(r"()\b(eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]*)"),
    re.compile(r"(://[^:/\s@]+:)([^@\s]+)(?=@)"),
)


def trecho(linha: str) -> str:
    """Revela invisíveis antes de mascarar, para o marcador sobreviver dentro do segredo."""
    linha = INVISIVEIS.sub(lambda m: f"<U+{ord(m.group()):04X}>", linha.strip())
    for padrao in MASCARAS:
        linha = padrao.sub(_mascarar, linha)
    return linha[:300]


def _mascarar(m: re.Match) -> str:
    ocultos = re.findall(r"<U\+[0-9A-F]{4,6}>", m.group(2))
    return f"{m.group(1)}[REDACTED{' com ' + ' '.join(ocultos) if ocultos else ''}]"


def carregar_regras() -> list[dict]:
    dados = tomllib.loads(REGRAS.read_text(encoding="utf-8"))
    regras = []
    for r in dados["rules"]:
        flags = re.IGNORECASE if r.get("ignore_case", True) else 0
        regras.append({**r, "langs": set(r["languages"]), "re": re.compile(r["pattern"], flags)})
    return regras


def linguagens_do_arquivo(caminho: Path, angular: bool) -> set[str]:
    nome = caminho.name.lower()
    lang = POR_NOME.get(nome)
    if not lang and (nome.endswith(".dockerfile") or nome.startswith("dockerfile.")):
        lang = "docker"
    if not lang and (nome in {"claude.md", "agents.md"} or nome.endswith(".prompt.md")):
        lang = "agent-instructions"
    if not lang:
        lang = POR_EXTENSAO.get(caminho.suffix.lower())
    if not lang:
        return set()
    langs = {lang, *PAIS.get(lang, ())}
    if angular and lang in {"typescript", "javascript"}:
        langs.add("angular")
    return langs


def eh_dependencia(caminho: Path) -> bool:
    return any(fnmatch.fnmatch(caminho.name, p) for p in ARQUIVOS_DE_DEPENDENCIA)


def listar(alvos: list[Path]) -> list[Path]:
    arquivos = []
    for alvo in alvos:
        if alvo.is_file():
            arquivos.append(alvo)
            continue
        for p in sorted(alvo.rglob("*")):
            if p.is_file() and not (set(p.relative_to(alvo).parts[:-1]) & PASTAS_IGNORADAS):
                arquivos.append(p)
    return arquivos


def alterados(base: str) -> list[Path]:
    saida = subprocess.run(["git", "diff", "--name-only", "--diff-filter=ACMR", base],
                           capture_output=True, text=True, check=True).stdout
    novos = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"],
                           capture_output=True, text=True, check=True).stdout
    return [Path(n) for n in (saida + novos).splitlines() if n and Path(n).is_file()]


def varrer(arquivos: list[Path], regras: list[dict], angular: bool) -> dict:
    pistas, suprimidas, langs_vistas, deps = [], [], set(), []
    for arq in arquivos:
        if eh_dependencia(arq):
            deps.append(str(arq))
        langs = linguagens_do_arquivo(arq, angular)
        if not langs:
            continue
        try:
            if arq.stat().st_size > MAX_BYTES:
                continue
            texto = arq.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        langs_vistas |= langs
        extras = set().union(*(EXTRAS.get(lang, set()) for lang in langs))
        aplicaveis = [r for r in regras
                      if "*" in r["langs"] or r["langs"] & langs or r["id"] in extras]
        for n, linha in enumerate(texto.splitlines(), start=1):
            linha = linha[:MAX_LINHA]
            sup = SUPRESSAO.search(linha)
            ids_sup = set(ID_REGRA.findall(sup.group("resto"))) if sup else None
            # também sem invisíveis: um U+200B no meio do segredo não pode esconder a regra
            limpa = INVISIVEIS.sub("", linha)
            for r in aplicaveis:
                if not (r["re"].search(linha) or (limpa != linha and r["re"].search(limpa))):
                    continue
                item = {"arquivo": str(arq), "linha": n, "regra": r["id"], "titulo": r["title"],
                        "severidade": r["severity"], "cwe": r["cwe"], "trecho": trecho(linha),
                        "conselho": r["advice"]}
                if ids_sup is not None and (not ids_sup or r["id"] in ids_sup):
                    suprimidas.append(item)
                else:
                    pistas.append(item)
    dominios = ["geral"]
    for lang in sorted(langs_vistas):
        for d in CHECKLISTS.get(lang, ()):
            if d not in dominios:
                dominios.append(d)
    if deps:
        dominios.append("dependencies")
    return {"pistas": pistas, "suprimidas": suprimidas, "arquivos_de_dependencia": deps,
            "checklists": [f"references/checklists/{d}.md" for d in dominios],
            "arquivos_varridos": len(arquivos)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("alvos", nargs="*", type=Path)
    ap.add_argument("--alterados", action="store_true", help="só arquivos alterados no git")
    ap.add_argument("--base", default="HEAD", help="base do diff com --alterados (padrão HEAD)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if args.alterados:
        arquivos = alterados(args.base)
        raiz = Path(".")
    elif args.alvos:
        arquivos = listar(args.alvos)
        raiz = args.alvos[0] if args.alvos[0].is_dir() else args.alvos[0].parent
    else:
        ap.error("informe arquivos/pastas ou --alterados")
    angular = (raiz / "angular.json").exists()
    res = varrer(arquivos, carregar_regras(), angular)
    if args.json:
        json.dump(res, sys.stdout, ensure_ascii=False, indent=2)
        print()
        return 0
    print(f"{res['arquivos_varridos']} arquivo(s) varrido(s); {len(res['pistas'])} pista(s); "
          f"{len(res['suprimidas'])} suprimida(s). Pista não é achado: confira no código.\n")
    for titulo, lista in (("PISTAS", res["pistas"]), ("SUPRIMIDAS (auditar)", res["suprimidas"])):
        if lista:
            print(f"== {titulo}")
            for p in lista:
                print(f"{p['arquivo']}:{p['linha']}  [{p['regra']} {p['severidade']} {p['cwe']}] {p['titulo']}")
                print(f"    {p['trecho']}")
            print()
    if res["arquivos_de_dependencia"]:
        print("== DEPENDÊNCIAS (auditar com a ferramenta do ecossistema)")
        print("\n".join(f"    {d}" for d in res["arquivos_de_dependencia"]) + "\n")
    print("== CHECKLISTS A PERCORRER")
    print("\n".join(f"    {c}" for c in res["checklists"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
