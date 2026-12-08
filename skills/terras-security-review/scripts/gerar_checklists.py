#!/usr/bin/env python3
"""Regera references/checklists/*.md a partir de references/regras-upstream.toml.

Rodar depois de atualizar o TOML vendorizado de cyr-ius/security-review:
  python3 -I scripts/gerar_checklists.py
O texto dos itens fica no inglês do upstream (fiel à fonte e fácil de atualizar).
"""

import tomllib
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
REGRAS = RAIZ / "references" / "regras-upstream.toml"
SAIDA = RAIZ / "references" / "checklists"

NOMES = {
    "*": ("geral", "Geral (vale para toda revisão)"), "api": ("api", "APIs e endpoints"),
    "config": ("config", "Configuração, contêiner e arquivos de agente"),
    "cicd": ("cicd", "Pipelines de CI/CD"), "dependencies": ("dependencies", "Dependências"),
    "python": ("python", "Python"), "java": ("java", "Java"), "go": ("go", "Go"),
    "csharp": ("csharp", "C# / .NET"), "node": ("node", "Node.js"),
    "angular": ("angular", "Angular / front-end TypeScript"), "rust": ("rust", "Rust"),
    "ruby": ("ruby", "Ruby / Rails"), "php": ("php", "PHP / Laravel"),
    "terraform": ("terraform", "Terraform"), "kotlin": ("kotlin", "Kotlin / Android"),
}


def main() -> None:
    dados = tomllib.loads(REGRAS.read_text(encoding="utf-8"))
    por_dominio = defaultdict(list)
    for item in dados["checklist"]:
        por_dominio[item["domain"]].append(item)
    SAIDA.mkdir(parents=True, exist_ok=True)
    for dominio, itens in sorted(por_dominio.items()):
        arquivo, titulo = NOMES.get(dominio, (dominio, dominio))
        linhas = [
            f"# Checklist: {titulo}",
            "",
            "> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` "
            "(cyr-ius/security-review, Apache 2.0). Não editar à mão.",
            "> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou "
            "`não verificável`.",
            "",
        ]
        for i in itens:
            linhas += [f"## {i['id']} · {i['title']} ({i['cwe']})", "", i["what_to_look_for"], ""]
        (SAIDA / f"{arquivo}.md").write_text("\n".join(linhas), encoding="utf-8")
        print(f"{arquivo}.md: {len(itens)} itens")


if __name__ == "__main__":
    main()
