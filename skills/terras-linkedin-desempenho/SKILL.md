---
name: terras-linkedin-desempenho
description: "Mede os posts do LinkedIn de qualquer conta: coleta as páginas de análise, guarda histórico e explica impressões, alcance na e fora da rede, comentários, salvamentos, views de perfil e público. Use para relatório de desempenho ou para comparar posts."
keywords: [linkedin, metricas, estatisticas, desempenho, impressoes, alcance, fora da rede, engajamento, salvamentos, comentarios, seguidores, publico, demografia, relatorio, diagnostico, analytics]
---

# Desempenho dos posts do LinkedIn

Versão genérica, para qualquer conta: nome e público-alvo vêm da configuração do usuário.

Coleta os números das páginas de análise do próprio LinkedIn, guarda histórico e produz o
diagnóstico de por que cada post rendeu ou não, e qual público ele alcançou.

## O que tem aqui

| Peça | O que faz |
|---|---|
| `scripts/linkedin_metricas.py` | CLI: ingere snapshot, guarda store com histórico, liga métrica aos arquivos de rascunho, gera relatório e o pacote de saída |
| `scripts/exportar.py` | Monta a planilha, o CSV e o pacote JSON/YAML |
| `references/fontes-de-dados.md` | Mapa verificado das páginas, o que cada uma dá, e o estado da API oficial |
| `config.example.json` | Modelo do arquivo de configuração |

Nos comandos abaixo, `$SKILL_DIR` é a pasta onde este `SKILL.md` está.

O CLI **nunca fala com o LinkedIn**: quem fala é o navegador, e o snapshot vira arquivo
antes de entrar. Dependências: Python 3.10+ e `pyyaml`. A planilha `.xlsx` precisa também
de `openpyxl` e do `templates/base.py` da skill `xlsx` da Anthropic (procurado em
`XLSX_SKILL_DIR` ou na pasta de skills do agente); sem isso, o CSV, o JSON e o YAML saem
igual, com aviso no terminal.

## Configuração (uma vez)

`~/.config/linkedin-metricas/config.json`, a partir de `config.example.json`:

- `diretorio`: onde ficam o store, os snapshots (`raw/`) e os relatórios. Sem config, vale
  a variável `LINKEDIN_METRICAS_DIR` ou `./metricas` no diretório atual.
- `autor`: o nome do usuário como aparece no post, para tirar essa linha do texto capturado.
- `alvo`: o público que o usuário quer alcançar (níveis, localidades, cargos, setores, com os
  rótulos como o LinkedIn escreve). Vazio, o relatório mostra o público sem marcar alvo.

Se o arquivo não existir, perguntar ao usuário o nome e o público que ele quer alcançar
antes do primeiro relatório, e criar o arquivo.

## O fluxo (cinco passos)

1. **Abrir e salvar** as páginas de análise no navegador que o agente controla, já logado
   na conta do usuário, e escrever cada snapshot em `<diretorio>/raw/<nome>-<AAAA-MM-DD>.txt`.
2. **Ingerir**: `python3 $SKILL_DIR/scripts/linkedin_metricas.py ingerir <diretorio>/raw`
3. **Ligar aos arquivos** (opcional): `python3 $SKILL_DIR/scripts/linkedin_metricas.py atributos`
4. **Relatório**: `python3 $SKILL_DIR/scripts/linkedin_metricas.py relatorio`
5. **Pacote de saída**: `python3 $SKILL_DIR/scripts/linkedin_metricas.py exportar`
   (planilha, CSV, JSON e YAML; `--somente csv json` limita os formatos)

Antes de qualquer coisa, `check` diz o estado do store e o que já foi coletado. `links`
imprime as URLs de análise dos posts já conhecidos, para abrir uma por uma. `--dir` e
`--workspace` mudam os caminhos numa chamada.

O passo 3 só serve a quem guarda o rascunho de cada post como `post-*.md` numa pasta
(`--workspace`). O parser casa o texto publicado com o arquivo por similaridade; sem
arquivos, os atributos saem do próprio texto capturado do LinkedIn.

## Como coletar (receita verificada)

Cada página tem que ser aberta, esperada e salva. O snapshot precisa começar com a
linha `URL: <endereço>` porque é dela que o parser descobre o tipo de página.

| Página | URL | O que rende |
|---|---|---|
| Análise de conteúdo | `https://www.linkedin.com/analytics/creator/content/` | Agregado da janela: impressões, alcance, na rede / fora da rede, engajamento, série diária do gráfico, demografia e a lista de melhores posts (com URN de cada post) |
| Lista de melhores posts | `.../analytics/creator/top-posts/?endDate=…&startDate=…&metricType=IMPRESSIONS&timeRange=past_7_days` | **Enumera todo o acervo da janela**, não só os três primeiros. Por post: variação de impressões na janela, reações, comentários e idade |
| Análise de público | `https://www.linkedin.com/analytics/creator/audience/` | Total de seguidores, novos seguidores e demografia dos seguidores |
| Análise de um post | `https://www.linkedin.com/analytics/post-summary/<urn:li:activity:...>/` | Números de **tempo de vida** daquele post: impressões, alcance, na rede / fora da rede, reações, comentários, compartilhamentos, salvamentos, envios, views de perfil, seguidores ganhos e demografia |

O widget "Publicações de melhor desempenho" da página de conteúdo mostra só **três** posts.
O "Exibir mais" leva à lista completa. Quando o pedido for "todos os meus posts", a resposta
é a lista, não o widget.

Regras que evitam retrabalho:

- **Esperar as seções que carregam por último.** "Publicações de melhor desempenho" e
  "Principais dados demográficos" chegam depois do resto. Sem espera, o snapshot sai sem elas.
- **Salvar sempre com o cabeçalho `URL:`.** Sem ele o tipo de página não é detectado.
- **Snapshot ARIA ou texto puro.** O parser aceita os dois. No texto puro (`innerText` da
  página, com a linha `URL:` no topo) não há links, então `share_urn` fica vazio.
- **O parser lê a interface em português e em inglês.** Por dentro ele fala português: o
  rótulo em inglês é só outro nome do rótulo canônico (`ROTULOS_EN` e `DIM_EN` no script).

  | Português | Inglês | Campo |
  |---|---|---|
  | `Impressões` | `Impressions` | `impressoes` |
  | `Usuários alcançados` | `Members reached` | `usuarios_alcancados` |
  | `Na rede (seguidores e conexões)` | `In-network (followers and connections)` | `na_rede_pct` |
  | `Fora da rede` | `Out-of-network` | `fora_da_rede_pct` |
  | `Engajamento` / `Engajamento nas redes` | `Engagement` / `Social engagements` | `engajamento_total` |
  | `Reações` | `Reactions` | `reacoes` |
  | `Comentários` | `Comments` | `comentarios` |
  | `Compartilhamentos` | `Reposts` | `compartilhamentos` |
  | `Salvamentos` | `Saves` | `salvamentos` |
  | `Envios no LinkedIn` | `Sends on LinkedIn` | `envios` |
  | `Visualizações do perfil a partir desta publicação` | `Profile viewers from this post` | `visualizacoes_perfil` |
  | `Seguidores obtidos com esta publicação` | `Followers gained from this post` | `seguidores_ganhos` |
  | `Total de seguidores` | `Total followers` | `total_seguidores` |
  | `Cargo`, `Localidade`, `Nível de experiência`, `Empresa`, `Setor`, `Tamanho da empresa` | `Job title`, `Location`, `Seniority`, `Company`, `Industry`, `Company size` | chaves de `demografia` |

  Ainda sem garantia em inglês: `New followers`, os pontos do gráfico e a lista de melhores
  posts. Se o `ingerir` trouxer esses campos vazios numa coleta em inglês, olhar o snapshot
  e acrescentar o rótulo em `ROTULOS_EN`.
- **A janela não é o tempo de vida.** O filtro (7/28/90 dias) vale para os agregados e
  para a lista de melhores posts; a página de um post mostra o acumulado desde a
  publicação. Misturar as duas produz diagnóstico errado.
- **O gráfico é cumulativo** enquanto "Cumulativo" estiver marcado: o último ponto é o
  total da janela, não o do dia.
- **Post pequeno não mostra divisão na rede nem demografia**, só os contadores. No pacote
  esses campos saem `null`. Não é falha de coleta.
- **Ritmo de gente, não de robô.** Uma página por vez, com espera de carregamento, sem
  varrer dezenas de posts de uma vez, sem laço com intervalo fixo apertado. Uma coleta
  semanal dos posts novos basta.

## O que o relatório entrega

`relatorio` escreve `<diretorio>/relatorio-<data>.md` e imprime no terminal:

- **Conta**: seguidores, novos seguidores, agregado da janela e demografia da janela.
- **Posts com métrica**: tabela ordenada por impressões com alcance, fora da rede,
  engajamento, salvos, comentários, views de perfil e seguidores.
- **Eficiência**: alcance/impressões, salvos/reações, comentários/reações, views de perfil e
  seguidores por mil impressões. É aqui que se vê se o post foi consumido ou só visto.
- **Cauda da janela**: quantos posts a janela enumera e quanto os três primeiros concentram.
- **Vencedor contra a mediana** e o **que separa os posts** por atributo do texto (prazo,
  material para salvar, número no início, data no início, pergunta no fim). Só afirma
  separação com pelo menos 2 posts de cada lado.
- **Público alcançado contra o público declarado** em `alvo`, por fonte: seguidores, janela
  e post vencedor podem cair em lados diferentes do alvo.

## Tags e pontuação por tipo

Cada post recebe `tipo` (tag principal) e `tags` por palavra-chave sobre o texto publicado.
A taxonomia que vem pronta é de engenharia de software (`mudanca-com-prazo`, `resiliencia`,
`custo`, `meta-conteudo`, `ia-em-producao`, `decisao-arquitetura`, `outro`) e fica no script,
perto de `"mudanca-com-prazo"`. Para outro tema, trocar as palavras-chave lá.

O ajuste fino é manual: `<diretorio>/tipos-manuais.json` mapeia URN → lista de tags, e o
manual vence a heurística. Quando a heurística errar, pinar lá, não endurecer a palavra-chave.

**Pontuações**, todas por mil impressões: densidade (engajamento), conversa (comentários),
utilidade (salvamentos), atração (views de perfil), conversão (seguidores). Impressões altas
com pontuação baixa é post de distribuição; impressões baixas com densidade alta é post de
conversa.

## Pacote de saída

`exportar` escreve em `<diretorio>/`, com a data da coleta no nome:

| Arquivo | Para quem |
|---|---|
| `linkedin-metricas-<data>.xlsx` | Leitura humana: abas Posts, Janela (todos), Conta, Público, Séries e Leia-me |
| `linkedin-posts-<data>.csv` | Planilha ou pandas; separado por ponto e vírgula |
| `linkedin-metricas-<data>.json` | Outro agente ou modelo: chaves em ASCII, `null` onde o dado é desconhecido |
| `linkedin-metricas-<data>.yaml` | O mesmo conteúdo do JSON |

Os atributos de texto vêm marcados com `"metodo": "heuristica"`: são pista, não medição.

## O que fazer com o resultado

- Ler por mil impressões antes de olhar impressão bruta.
- Comparar posts na mesma idade (7 dias, por exemplo): post continua crescendo por semanas.
- Quando um post sai da rede, olhar o público dele antes do número: o assunto decide quem chega.
- Muito salvamento com pouca reação é material de consulta: repetir o formato.
- Muita impressão com view de perfil perto de zero: o post não levou ninguém ao perfil.

## Risco e limites (ler antes de automatizar)

A coleta é leitura da própria página de análise, na sessão do usuário, em ritmo humano. O
Acordo do Usuário do LinkedIn restringe acesso por meio automatizado e existe risco de
restrição de conta; por isso a coleta é feita a pedido, em volume baixo, sem disfarce,
rotação de proxy ou evasão de detecção. Não aumentar o volume por conta própria.

A API oficial está mapeada em `references/fontes-de-dados.md`. Ela dá os contadores por
post, mas não a divisão na rede / fora da rede nem a demografia, e a permissão para listar
os próprios posts está fechada.

- Impressões e alcance mudam depois da coleta; comparação só é justa entre coletas próximas.
- Com menos de uns 8 posts, o relatório descreve caso, não tendência.
- O LinkedIn não publica os pesos da distribuição. O relatório lê os dados; não promete regra.
- `selftest` só funciona com uma pasta `fixtures/` própria (snapshots e `esperado.json`),
  que esta cópia não traz.
