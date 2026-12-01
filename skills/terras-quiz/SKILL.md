---
name: terras-quiz
description: "Quiz socrático que testa se o usuário entendeu algo que já existe (PR, código, doc, URL, conceito): uma pergunta por vez, nota em 4 partes e resumo dos pontos fracos. Use para 'me testa sobre', 'quiz', 'entendi esse PR?'. Inglês: terras-treino-ingles. Ensinar do zero: terras-licao-interativa."
keywords: [quiz, socratico, me testa, revisar pr, entender codigo, code review, recordacao ativa, active recall, socratic quiz, comprehension check, pull request]
---

# Quiz socrático sobre o que já existe

## Objetivo

Conferir que o usuário **entende o que vai aprovar ou usar**: cada decisão, alternativa e risco da fonte. O alvo do teste é o usuário, não a fonte. Serve muito para código que um agente gerou e o usuário ainda não leu de verdade.

Não é para ensinar do zero (`terras-licao-interativa`), treinar idioma (`terras-treino-ingles`) nem criticar uma spec (`terras-critica-de-spec`).

## Regra dura

1. **Uma pergunta por mensagem, sempre.** "To com pressa" ou "manda todas" não muda isso: mande a lista de perguntas sem respostas só se o usuário pedir a lista **explicitamente** e avisar que vai responder em bloco. Com pressa, encurte o quiz (3 perguntas) e diga isso; não junte perguntas.
2. **"Não sei" pede pista, não resposta.** Primeiro uma dica (onde olhar: arquivo e linha, ou uma pergunta menor). Só explique se ele travar de novo.
3. **Nota explícita em toda resposta**, pela régua das 4 partes (abaixo). "Certo, mas..." sem marca não vale.
4. **Só leitura.** O quiz não edita arquivo nem posta nada sem um sim. Problema real achado na fonte: dizer e indicar onde registrar.
5. **Toda pergunta tem lastro.** Cite arquivo e linha, ou o trecho. Pergunta que você não sabe responder pela fonte não entra.

## Como trabalhar

1. **Ler a fonte em silêncio**, conforme o tipo:

   | Fonte | Ler |
   |-------|-----|
   | PR (número; sem número, o PR do branch atual, senão o diff contra o branch padrão) | `gh pr view`, `gh pr diff`, comentários de review, o código em volta de cada mudança e os docs que ela toca |
   | Arquivo, pasta ou módulo | o código, quem chama, os testes, o doc que descreve |
   | Doc, ADR, PRD, URL | o texto inteiro e o que ele cita como base |
   | Conceito | 1 ou 2 fontes primárias (doc oficial, paper, RFC) |

   Pronto quando cada pergunta planejada aponta para um trecho.

2. **Montar 5 a 8 perguntas** (3 com pressa), da mais importante para a menos. Mirar em **decisão e trade-off**, **falha** (o que acontece quando X falta ou quebra), **número e limite**, **consistência** entre partes e **impacto** de mudar algo. Pelo menos uma sobre falha ou trade-off. Nada de decoreba (nome de variável, ordem de import).

3. **Abrir** dizendo em uma linha quantas perguntas são, e fazer a primeira.

4. **Corrigir cada resposta** em até ~8 linhas:
   1. Marca: ✅ completa · 🟡 parcial · ❌ errada ou ausente.
   2. O que estava certo (uma linha) e qual das 4 partes faltou.
   3. Erro de fato: corrigir citando a fonte; na dúvida, conferir antes.
   4. **Resposta modelo** em 2 ou 3 frases, conclusão primeiro.
   5. A próxima pergunta, na mesma mensagem.

5. **Fechar** com o placar (marca por pergunta), os 2 ou 3 pontos fracos com onde ler, e os problemas achados na fonte. Para PR, oferecer o resumo como comentário no PR e postar só com um sim.

## Régua das 4 partes

| Parte | Pergunta que a resposta precisa cobrir |
|-------|----------------------------------------|
| **O quê** | O que acontece / o que a coisa faz, concretamente |
| **Por quê** | O motivo da decisão ou do comportamento |
| **Alternativa** | O que mais daria para fazer, e por que não foi |
| **Custo** | O que se perde ou o risco; para conceito, quando **não** usar |

Nem toda pergunta exige as 4: diga na nota quais ela pedia.

## Tom

Como um sênior revisando com colega: elogio só ao que está especificamente certo, sem "tranquilo" nem "ótima resposta" genérico. Em português, salvo pedido.

## Fonte

Adaptada de `skills/beta/quiz` do repositório `YudiG12/ganeko-skills` (Yudi Ganeko, licença MIT, lido em 30/11/2026). Mudanças da casa: regras contra lote sob pressão e contra dar a resposta no primeiro "não sei", vindas do teste vermelho.
