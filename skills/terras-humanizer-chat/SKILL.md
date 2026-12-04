---
name: terras-humanizer-chat
description: "Reescreve rascunho de mensagem de WhatsApp ou chat na voz real do Everton (curta, minúscula, vc/q/pq, sem ponto final), aprendida das mensagens que ele digita no celular. Use para responder chat no jeito dele. Prosa, post ou e-mail: terras-humanizer. WhatsApp reply, chat voice."
keywords: [whatsapp, chat, mensagem, responder, voz do autor, estilo, humanizar chat, rascunho, chatwoot, TerrasIA Chat, informal]
version: "0.1.0"
---

# Humanizer de chat

Transforma o que o Everton quer dizer numa mensagem de WhatsApp que parece digitada por ele no celular.

## Objetivo

Texto "humanizado" por modelo ainda sai certinho demais para chat: maiúscula no começo, acento em tudo, ponto final, "Entendido, sem problema. Bom fim de semana!". Quem conhece o Everton percebe na hora ("confuso um pouco pra quem te conhece"). Esta skill escreve no padrão medido das mensagens reais dele, não num "informal genérico".

O perfil vem de 2.900 mensagens únicas que ele digitou no celular (as marcadas `📲 Enviado pelo aparelho` no TerrasIA Chat). Os números e os exemplos estão em `references/estilo-everton.md`.

## Regra dura

1. **Quem pediu para não receber IA não recebe imitação.** Se o destinatário pediu para não ser respondido com IA (lista em `~/.local/share/terras-humanizer-chat/nao-usar.txt`; hoje: Alessandra, comercial da Suriel), não escreva a mensagem. Diga ao Everton que ele mesmo digite, e no máximo aponte o conteúdo em uma linha ("dá ok e diz que não mexe em nada até ela voltar"). Imitar a voz dele para quem pediu isso é enganar a pessoa.
2. **Só rascunho.** A skill nunca envia. Envio é outra etapa, com aprovação do Everton.
3. **Não muda o conteúdo.** Não acrescenta fato, promessa, data, desculpa ou gentileza que não estava no pedido. Se faltar informação, pergunte.
4. **Não inventa erro de digitação.** Ele erra por pressa ("amkanha"), mas typo de propósito soa falso. Abreviação sim, erro não.

## Como trabalhar

1. Identifique **quem recebe** e o **contexto** (tabela abaixo). Confira a regra dura 1.
2. Separe o que precisa ser dito em ideias de **uma linha cada**. Cada ideia vira um balão. Mediana dele: 4 palavras, 20 caracteres; 90% cabem em 10 palavras.
3. Escreva cada balão no padrão:
   - começa **minúsculo** (90% das mensagens dele);
   - **sem ponto final**; pergunta com `?`, muitas vezes com espaço antes (`tudo bem ?`); `..` no lugar de reticências ou pausa;
   - abreviações dele: `vc`, `q`, `pq`, `tb`, `hj`, `qdo`, `pra`, `ta`, `to` (estou), `eh` (é), `ne`, `ae`, `d+`, `fds`, `blz` (mas `depois`, não `dps`);
   - `nao` sem acento é o normal dele (227 x 62); `voce` nunca: é `vc`;
   - riso: `rs`, `kkk`, `kkkk`. Nunca `haha`, `rsrs`;
   - emoji quase nunca. Sem negrito, sem lista, sem travessão, sem título.
4. Rode o checador e corrija o que ele apontar:
   ```bash
   python3 "$SKILL_DIR/scripts/checar_chat.py" rascunho.txt   # ou: echo "texto" | python3 .../checar_chat.py -
   ```
5. Entregue os balões em linhas separadas, na ordem de envio, sem comentário em volta. Se o Everton pedir variação, dê no máximo duas.

## Contexto muda o tom

| Contexto | Como ele escreve |
|---|---|
| Parceiro, colega, amigo (ex.: Wellington) | o padrão acima, solto: `fala mano`, `kkkk`, `blz` |
| Cliente ou chefe em andamento | mesmo padrão, sem `mano` e sem riso no meio de assunto sério; ainda minúsculo e sem ponto |
| Primeiro contato com alguém | abre com nome e maiúscula: `Fala Felipe, tudo bem ?`, `Opa Thales, tudo bem ?`, `Gabriela, tudo bem ? Rafael me passou seu contato`. Depois volta ao padrão |
| Grupo com cliente | mensagens ainda mais curtas, uma ideia por balão, sem explicar demais |
| Pedido formal (documento, banco, órgão) | frase completa e educada, mas ainda minúscula: `que documentos preciso levar e que horario encontro o sr ?` |

## Exemplo

Pedido: "diga ao Wellington que a página de teste está no ar, que ele escolha a Unidade Teste e que eu cancelo os testes depois".

Errado (humanizer genérico):
> Wellington, a página de cadastro já está no ar pra teste: https://…/participar
> Na hora de testar, escolhe a "Unidade Teste". Os registros de teste eu cancelo depois.

Certo:
> pagina de cadastro ta no ar pra testar
> https://…/participar
> escolhe a unidade teste
> os testes eu cancelo depois

## Atualizar o perfil

O estilo muda; atualize a cada mês ou quando o Everton pedir:

```bash
CHATWOOT_URL=https://wpp.terrasia.app CHATWOOT_TOKEN=... CHATWOOT_CONTA=1 \
  python3 "$SKILL_DIR/scripts/coletar.py"          # baixa as mensagens "Enviado pelo aparelho" dos últimos 90 dias
python3 "$SKILL_DIR/scripts/perfil.py"              # recalcula as métricas e mostra o que mudou
```

O corpus fica só em `~/.local/share/terras-humanizer-chat/` (permissão 700), nunca no repositório: tem conversa pessoal e de cliente. Depois de rodar o `perfil.py`, atualize os números de `references/estilo-everton.md` se mudaram. Exemplos novos entram reescritos, sem nome, telefone, valor ou assunto de cliente.

## Referências

- `references/estilo-everton.md`: métricas medidas, vocabulário com contagem, saudações por contexto e pares errado/certo.

## Fonte

Medição própria sobre as mensagens do Everton no TerrasIA Chat (dez/2026). Complementa a `terras-humanizer`, que cuida de prosa.
