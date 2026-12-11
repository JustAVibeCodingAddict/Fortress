# Modo Assess & Harden (AH) — Sistemas Existentes

| Campo | Valor |
|---|---|
| ID | CORE-AH |
| Versão | 1.0.0-rc.1 |
| Proprietário lógico | Chief Security Architect |
| Última atualização | 2026-12-11 |
| Escopo | Descoberta, avaliação, priorização, plano de correção, aprovação, implementação do escopo aprovado e revalidação em sistemas existentes |
| Dependências | [triagem-perfis.md](triagem-perfis.md), [autorizacao-mudancas.md](autorizacao-mudancas.md), [evidencias-estados.md](evidencias-estados.md), [risco-excecoes.md](risco-excecoes.md), [gates.md](gates.md) |

## Sumário
1. [Objetivo e regra de ouro](#1-objetivo-e-regra-de-ouro)
2. [Visão das fases](#2-visão-das-fases)
3. [AH-0 — Intake e autorização](#3-ah-0--intake-e-autorização)
4. [AH-1 — Descoberta passiva](#4-ah-1--descoberta-passiva)
5. [AH-2 — Mapeamento do estado real](#5-ah-2--mapeamento-do-estado-real)
6. [AH-3 — Avaliação](#6-ah-3--avaliação)
7. [AH-4 — Priorização](#7-ah-4--priorização)
8. [AH-5 — Relatório, plano e aprovação](#8-ah-5--relatório-plano-e-aprovação)
9. [AH-6 — Implementação do escopo aprovado](#9-ah-6--implementação-do-escopo-aprovado)
10. [AH-7 — Revalidação](#10-ah-7--revalidação)
11. [AH-8 — Operação contínua e próximo ciclo](#11-ah-8--operação-contínua-e-próximo-ciclo)
12. [Situações especiais](#12-situações-especiais)
13. [Histórico de alterações](#13-histórico-de-alterações)

---

## 1. Objetivo e regra de ouro

Entender o estado real de segurança de um sistema existente, priorizar riscos e reduzi-los com mudanças controladas e verificadas.

**Regra de ouro:** em sistemas existentes, o agente **primeiro apresenta achados e plano**; mudanças relevantes só começam depois da aprovação do responsável, e a aprovação vale **somente** para o plano aprovado — não é autorização geral para mudanças futuras ([autorizacao-mudancas.md](autorizacao-mudancas.md#6-escopo-e-validade-da-aprovação)).

## 2. Visão das fases

| Fase | Objetivo | Gate | Classes de ação | Artefatos |
|---|---|---|---|---|
| AH-0 | Escopo, perfil, autorizações | G0 | ACT-0, ACT-1 | T01, T12 (se houver ACT-3) |
| AH-1 | Descoberta passiva | — | ACT-1 | Notas, hipóteses |
| AH-2 | Mapa do estado real | G1 | ACT-1, ACT-2 | T02, T03 (estado atual) |
| AH-3 | Avaliação por requisito | — | ACT-1 → ACT-2 → ACT-3 (com T12) | T11, achados |
| AH-4 | Priorização | — | ACT-0 | T04 |
| AH-5 | Relatório, plano e **aprovação** | ⛔ | ACT-0 | T05, T06 |
| AH-6 | Implementação do aprovado | G2–G6 | ACT-4 → ACT-5 → ACT-6 | PRs, T07, T08 |
| AH-7 | Revalidação | G5/G6 | ACT-2, ACT-3 | T11 atualizado, T04 com risco residual |
| AH-8 | Operação e próximo ciclo | G7 | ACT-2 | Métricas, reavaliações |

## 3. AH-0 — Intake e autorização

1. Faça a triagem ([triagem-perfis.md](triagem-perfis.md)) e registre o T01.
2. Identifique o responsável pelos ativos e confirme a autoridade de quem pede. Ativos de terceiros ficam fora até haver autorização do proprietário.
3. Defina as classes de ação necessárias e obtenha as autorizações: `ACT-2` em sistemas vivos com autorização escrita; `ACT-3` com T12.
4. Combine restrições operacionais: janelas, horários proibidos, sistemas frágeis, contatos de emergência.
5. **Saída:** decisão do G0.

## 4. AH-1 — Descoberta passiva

1. Leia o material disponível: código, IaC, configurações, *pipelines*, documentação, diagramas, inventários, relatórios anteriores, *logs* exportados.
2. Faça OSINT passivo **apenas** de ativos do solicitante (registros DNS, *Certificate Transparency*, repositórios públicos da organização, `security.txt`).
3. **Não confie na documentação existente:** trate-a como hipótese a confirmar. Divergências entre documentação e realidade são achados.
4. Monte hipóteses de risco para orientar a avaliação, marcadas com confiança Baixa até serem verificadas.

## 5. AH-2 — Mapeamento do estado real

1. Construa o inventário real (T02): aplicações, APIs, dados, identidades humanas e não humanas, dependências, provedores, ambientes. Use `ACT-2` (listagem *read-only*) quando autorizado.
2. Desenhe os fluxos de dados e fronteiras de confiança **como estão**, não como deveriam estar.
3. Modele ameaças do estado atual (T03) e selecione os requisitos aplicáveis por módulo e perfil.
4. **Saída:** decisão do G1 (mapa mínimo suficiente para priorizar).

## 6. AH-3 — Avaliação

1. Para cada requisito aplicável, verifique com a **menor classe de ação suficiente**: leitura (`ACT-1`), consulta *read-only* (`ACT-2`), teste ativo (`ACT-3`) somente se necessário e com T12.
2. Registre estado e evidência de cada requisito (T11). O que não foi verificado fica `NOT_TESTED` ou `BLOCKED`, com o motivo.
3. Aplique os critérios de parada de [autorizacao-mudancas.md](autorizacao-mudancas.md#9-critérios-de-parada) durante qualquer interação com sistemas vivos.
4. **Achado Crítico:** comunique o responsável imediatamente, com recomendação de contenção e um pedido de aprovação específico para ela (formato de parada) — não espere o relatório final. Não aja sem aprovação. Os prazos de [risco-excecoes.md](risco-excecoes.md#6-prazos-padrão-de-tratamento) são obrigações da organização: registre a hora da comunicação, da aprovação e da contenção para que atrasos de decisão fiquem visíveis. Havendo exploração ativa, use o caminho emergencial.
5. **Sinais de incidente:** pare a avaliação no escopo afetado e siga a seção 12.

## 7. AH-4 — Priorização

1. Pontue cada achado conforme [risco-excecoes.md](risco-excecoes.md) (impacto × probabilidade, regras de contexto, confiança).
2. Agrupe achados por causa raiz (ex.: ausência de autorização centralizada explica vários BOLA).
3. Separe: contenção imediata, correções rápidas de baixo risco, correções estruturais, itens que exigem decisão de negócio.
4. Registre no T04 com dono e prazo pelo SLA.

## 8. AH-5 — Relatório, plano e aprovação

1. Produza o relatório (T05) com cobertura e limitações explícitas.
2. Produza o plano de correção (T06). Cada item traz: achados cobertos, ação, evidência que motivou, impacto esperado, pré-requisitos, risco da mudança, teste de verificação, *rollback*, sequência dev → homologação → produção, responsável e prazo.
3. ⛔ **PARE:** apresente achados e plano ao responsável e peça aprovação **item a item** (ou de um conjunto explicitamente listado). Use o formato de parada de [protocolo-respostas.md](protocolo-respostas.md#5-parada-para-autorização).
4. Registre o que foi aprovado, rejeitado e adiado; itens adiados com risco ≥ Médio viram exceção ou aceite de risco formal.

## 9. AH-6 — Implementação do escopo aprovado

1. Implemente **somente** os itens aprovados, na sequência `ACT-4` (dev, com `G2`/`G3`/`G4`) → `ACT-5` (homologação, com testes e *rollback* ensaiado) → `ACT-6` (produção, com T07/T08 e janela).
2. Qualquer desvio — novo achado que pede outra mudança, sistema adicional, método diferente — ⛔ **PARE** e peça aditivo de aprovação.
3. Mudanças irreversíveis são destacadas e confirmadas explicitamente no T07.
4. Registre cada ação executada; nenhuma ação oculta.

## 10. AH-7 — Revalidação

1. Reteste cada achado corrigido, preferencialmente por agente ou pessoa diferente de quem implementou.
2. Atualize estados e evidências (T11); feche achados como `VERIFICADO` ou reabra.
3. Repontue o risco residual (T04) e atualize o relatório.
4. Liste o que continua `NOT_TESTED`/`BLOCKED` e as exceções vigentes.

## 11. AH-8 — Operação contínua e próximo ciclo

1. Ative as rotinas do `G7` e os gatilhos de reavaliação.
2. O próximo ciclo recomeça em AH-0: aprovações anteriores não se estendem a ele.

## 12. Situações especiais

| Situação | Conduta |
|---|---|
| Sinais de incidente ativo | Interromper a avaliação no escopo afetado; preservar evidências; avisar o responsável; seguir [M14](../modules/M14-logging-deteccao-resposta.md) e o caminho emergencial; não alterar sistemas nem rotacionar credenciais sem decisão do comandante do incidente (pode alertar o atacante ou destruir rastros) |
| Segredo exposto encontrado | Não usar o segredo; registrar tipo e local (sem *hash* simples; ver [evidencias-estados.md](evidencias-estados.md#6-redação-e-minimização)); recomendar revogação e rotação imediatas ([M07](../modules/M07-dados-criptografia-chaves-segredos.md)) |
| Sistema legado sem correção possível | Isolamento, controles compensatórios verificados, monitoramento reforçado, exceção formal com plano de saída |
| Produção sem homologação equivalente | Preferir verificações `ACT-1`/`ACT-2`; testes `ACT-3` só se o T12 permitir explicitamente, com salvaguardas; mudanças com *rollback* ensaiado em ambiente o mais próximo possível |
| Documentação inexistente | Reconstruir a arquitetura a partir de código, IaC e configuração; declarar a confiança do mapa |
| Pedido "corrija tudo" | Converter em plano específico (T06) e pedir aprovação do plano; não é autorização para `ACT-5`/`ACT-6` |
| Dados reais de terceiros vistos durante teste | Interromper o vetor, registrar apenas o fato, comunicar o responsável |
| Divulgação dos resultados | Compartilhar apenas com quem precisa saber; não publicar vulnerabilidades abertas em canais públicos |

## 13. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Chief Security Architect | Versão inicial; pedido de aprovação imediato e registro de horários para achado Crítico (exemplo EX02) |
