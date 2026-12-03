# terras-linkedin-desempenho

Skill de agente para medir os seus posts do LinkedIn: impressões, alcance dentro e fora da
rede, reações, comentários, salvamentos, views de perfil, seguidores e público. O agente abre
as páginas de análise do LinkedIn no navegador, salva o texto delas, e o script transforma
isso em histórico, relatório e planilha.

## Instalar

1. Instale pelo marketplace `terras` (instruções no README do repositório) ou copie esta
   pasta para a pasta de skills do seu agente.
2. Instale a dependência: `python3 -m pip install --user pyyaml`
   (para a planilha `.xlsx`, também `openpyxl` e a skill `xlsx` da Anthropic; sem elas
   saem CSV, JSON e YAML).
3. Crie `~/.config/linkedin-metricas/config.json` a partir de `config.example.json`, com o
   seu nome como aparece no LinkedIn e o público que você quer alcançar. Se pular este passo,
   o agente pergunta na primeira vez.

## Usar

Num agente que controla um navegador, logado no LinkedIn nesse navegador, peça algo como:

- "Coleta as estatísticas dos meus posts no LinkedIn e faz o relatório."
- "Por que meu último post rendeu menos que o anterior?"
- "Exporta as métricas para planilha."

Uma coleta por semana basta. Compare posts com a mesma idade, de pelo menos 7 dias, e
leia os números por mil impressões, não só a impressão bruta.

## Cuidado

O LinkedIn restringe acesso automatizado. A skill lê só as suas páginas de análise, uma
por vez e em ritmo de pessoa. Não peça para ela varrer dezenas de posts em laço.
