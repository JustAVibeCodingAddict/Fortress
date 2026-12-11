# Risco, Priorização e Exceções

| Campo | Valor |
|---|---|
| ID | CORE-RSK |
| Versão | 1.0.0-rc.1 |
| Proprietário lógico | Chief Security Architect; processo organizacional em [M01](../modules/M01-governanca-risco-politicas.md) |
| Última atualização | 2026-12-05 |
| Escopo | Método de pontuação de achados e riscos, insumos externos (CVSS, EPSS, KEV, SSVC), severidades, confiança, prazos, ciclo de vida, tratamento, exceções e risco residual |
| Dependências | [evidencias-estados.md](evidencias-estados.md), [gates.md](gates.md), [T04](../templates/T04-registro-riscos.md), [T05](../templates/T05-relatorio-auditoria.md), [T06](../templates/T06-plano-remediacao.md), [T10](../templates/T10-registro-excecoes.md) |

## Sumário
1. [Princípios](#1-princípios)
2. [Método de pontuação](#2-método-de-pontuação)
3. [Regras de contexto e insumos externos](#3-regras-de-contexto-e-insumos-externos)
4. [Severidade e ação esperada](#4-severidade-e-ação-esperada)
5. [Confiança do achado](#5-confiança-do-achado)
6. [Prazos padrão de tratamento](#6-prazos-padrão-de-tratamento)
7. [Ciclo de vida do achado](#7-ciclo-de-vida-do-achado)
8. [Opções de tratamento de risco](#8-opções-de-tratamento-de-risco)
9. [Exceções](#9-exceções)
10. [O que não é excepcionável](#10-o-que-não-é-excepcionável)
11. [Risco residual](#11-risco-residual)
12. [Exemplo completo](#12-exemplo-completo)
13. [Histórico de alterações](#13-histórico-de-alterações)

---

## 1. Princípios

1. **CVSS não é risco.** CVSS mede severidade técnica de uma vulnerabilidade; o risco depende de exposição, criticidade do ativo, dados envolvidos, controles compensatórios e probabilidade real de exploração.
2. **Método explícito e reproduzível:** dois avaliadores com as mesmas informações devem chegar à mesma severidade, ou registrar por que divergiram.
3. **Incerteza declarada:** todo achado tem confiança; hipóteses não são apresentadas como fatos.
4. **Decisões de risco são humanas:** o agente calcula, recomenda e redige; aceitar risco ou aprovar exceção é decisão de pessoa com autoridade.

## 2. Método de pontuação

**Severidade = Impacto (1–4) × Probabilidade (1–4)**, ajustada pelas regras da seção 3.

| Impacto | Critério (qualquer um basta) |
|---|---|
| 1 — Baixo | Sem dados sensíveis; interrupção mínima de função não crítica; efeito restrito a ambiente interno |
| 2 — Moderado | Exposição limitada de dados internos ou de poucos dados pessoais básicos; degradação de função não crítica; perda financeira pequena |
| 3 — Alto | Exposição de dados confidenciais ou pessoais de muitos titulares, ou de dados sensíveis de poucos; indisponibilidade de função crítica por horas; ação privilegiada não autorizada em um sistema; notificação regulatória provável |
| 4 — Severo | Exposição massiva de dados sensíveis; comprometimento de sistema crítico (IdP, CI/CD com acesso a produção, KMS, *backup*); quebra de isolamento entre tenants em escala; indisponibilidade prolongada de serviço crítico; risco à segurança de pessoas; consequência legal/regulatória grave |

| Probabilidade | Critério |
|---|---|
| 1 — Rara | Exige pré-condições improváveis (ex.: *insider* privilegiado e falha de vários controles); sem técnica conhecida; ativo não exposto |
| 2 — Possível | Exige acesso autenticado ou condições específicas; sem *exploit* público; exposição limitada |
| 3 — Provável | Exposto à internet ou a muitos usuários internos; técnica conhecida e de baixa complexidade; PoC pública |
| 4 — Quase certa | Exploração ativa conhecida (ex.: CISA KEV) ou exploração trivial sem autenticação em ativo exposto; automação amplamente disponível |

| Pontuação (I × P) | Severidade |
|---|---|
| 12–16 | Crítico |
| 6–9 | Alto |
| 3–4 | Médio |
| 1–2 | Baixo |
| não pontuado (registrar `N/A`) | Informativo: sem vulnerabilidade confirmada (observação, oportunidade de melhoria) |

## 3. Regras de contexto e insumos externos

Aplique em ordem e registre quais regras foram usadas:

| Regra | Condição | Ajuste |
|---|---|---|
| RC-1 | Vulnerabilidade no CISA KEV ou com evidência de exploração ativa, em ativo exposto | Probabilidade = 4 |
| RC-2 | Ativo exposto à internet e vetor sem autenticação | Probabilidade ≥ 3 |
| RC-3 | Probabilidade EPSS alta (referência padrão: percentil ≥ 95, ajustável por política) | Probabilidade ≥ 3 |
| RC-4 | Controle compensatório verificado (`E2`/`E3`) que bloqueia o vetor | Probabilidade − 1 (mínimo 1), citando a evidência |
| RC-5 | Ativo crítico (IdP, CI/CD com acesso a produção, KMS/HSM, *backup*, controladores de domínio, organização cloud) | Impacto ≥ 3 |
| RC-6 | Dados pessoais sensíveis, financeiros ou regulados envolvidos | Impacto ≥ 3 |
| RC-7 | Exposição entre tenants em sistema multi-tenant | Impacto ≥ 3 (4 se em escala) |

**Insumos externos:**
- **CVSS v4.0 (FIRST):** registrar vetor e pontuação como insumo; usar métricas de ameaça/ambientais quando disponíveis. Divergência grande entre CVSS e a severidade FORTRESS deve ser explicada no achado.
- **EPSS (FIRST):** probabilidade estimada de exploração; insumo para RC-3.
- **CISA KEV:** catálogo de vulnerabilidades exploradas; insumo para RC-1.
- **SSVC:** pode apoiar a decisão de tratamento (ex.: *Act*/*Attend*/*Track*); quando usado, registrar a árvore de decisão e manter a severidade FORTRESS para comparabilidade.

## 4. Severidade e ação esperada

| Severidade | Ação esperada | Efeito nos gates |
|---|---|---|
| Crítico | Comunicar o responsável imediatamente; recomendar contenção; corrigir ou mitigar efetivamente no prazo | Bloqueia lançamento e mudanças relacionadas; gate `REPROVADO` |
| Alto | Correção prioritária com responsável e prazo | Bloqueia `G5`/`G6` em todos os perfis salvo exceção vigente (em `P1`, a exceção pode ser aprovada pelo dono do sistema) |
| Médio | Correção planejada e acompanhada | Não reprova o gate se estiver no plano aprovado (T06) com prazo dentro do SLA e registrado no T10 como exceção temporária; fora disso, vale a regra 1 do algoritmo de gates |
| Baixo | Correção no ciclo de manutenção | Idem Médio |
| Informativo | Melhoria ou observação | Não bloqueia |

## 5. Confiança do achado

| Confiança | Critério | Como apresentar |
|---|---|---|
| Alta | Reproduzido com evidência `E2`/`E3` | Como fato, com a evidência |
| Média | Indícios fortes (ex.: configuração vulnerável lida), sem reprodução comportamental | "Provável", com o que falta para confirmar |
| Baixa | Hipótese baseada em padrão, versão ou documentação | "Hipótese a verificar"; severidade marcada como **potencial** |

**Achado confirmado** = confiança Alta ou Média. Hipótese (confiança Baixa) de severidade potencial Crítico ou Alto no escopo de um gate deixa o gate `BLOQUEADO` até ser verificada ou coberta por exceção ([gates.md](gates.md#2-algoritmo-de-decisão)); hipóteses de severidade menor geram tarefa de verificação. Hipótese de Crítico em ativo exposto é verificada no prazo de contenção de Crítico (≤ 24 h). A confiança de um achado só é reduzida com nova evidência registrada.

## 6. Prazos padrão de tratamento

Prazos contados a partir da confirmação do achado. Política da organização, contrato ou regulação mais restritiva prevalece; prazos mais longos exigem aceite de risco registrado.

| Severidade | Contenção ou mitigação | Correção definitiva |
|---|---|---|
| Crítico | ≤ 24 h se exposto à internet; ≤ 72 h nos demais casos | ≤ 7 dias |
| Alto | ≤ 7 dias se exposto à internet | ≤ 30 dias |
| Médio | — | ≤ 90 dias |
| Baixo | — | ≤ 180 dias ou próximo ciclo de manutenção |

Vulnerabilidades no CISA KEV em ativos expostos são tratadas, no mínimo, como Alto quanto ao prazo, mesmo que a pontuação resulte menor.

## 7. Ciclo de vida do achado

```text
NOVO → TRIADO → CONFIRMADO ──► EM_TRATAMENTO → CORRIGIDO_AGUARDANDO_RETESTE → VERIFICADO
          │            │                                   │
          │            ├──► MITIGADO (controle compensatório verificado; risco residual registrado)
          │            ├──► ACEITO (exceção EXC- aprovada e vigente)
          │            └──► TRANSFERIDO (responsabilidade contratual/seguro, registrada)
          ├──► FALSO_POSITIVO (justificativa e evidência)
          └──► DUPLICADO (referência ao achado original)
VERIFICADO ──► REABERTO (se o reteste ou a operação mostrar recorrência)
```

`VERIFICADO` exige reteste com evidência (`EV-`), feito preferencialmente por quem não implementou a correção.

## 8. Opções de tratamento de risco

| Opção | Quando | Exigências |
|---|---|---|
| Mitigar | Padrão | Plano (T06), correção, reteste |
| Evitar | O risco não compensa a funcionalidade | Decisão do dono do negócio; remoção/desativação registrada |
| Transferir | Seguro, contrato ou terceiro assume parte do impacto | Contrato/apólice identificado; transferência não elimina o dever de proteger dados nem obrigações legais |
| Aceitar | O custo de tratar excede o benefício, dentro do apetite de risco | Aprovação pela autoridade da tabela abaixo; registro no T04/T10 com prazo de revisão |

Autoridade mínima para aceitar risco (ajustável pela governança da organização, nunca para menos):

| Severidade residual | P1 | P2 | P3 |
|---|---|---|---|
| Baixo | Dono do sistema | Dono do sistema | Dono do sistema |
| Médio | Dono do sistema | Dono do sistema + responsável de segurança | Dono do sistema + responsável de segurança |
| Alto | Dono do sistema (registro explícito do risco) | Diretor/dono do negócio + liderança de segurança | Diretor/dono do negócio + liderança de segurança + comitê de risco |
| Crítico | Dono do sistema, com controles compensatórios e prazo ≤ 30 dias | Executivo responsável + liderança de segurança | Executivo responsável + comitê de risco |

Em `P1` com uma única pessoa responsável, o agente registra "aceite sem segregação de funções" como limitação.

## 9. Exceções

Uma exceção formal (`EXC-NNN`, [T10](../templates/T10-registro-excecoes.md)) é exigida sempre que um requisito `OBRIGATÓRIO` aplicável não for atendido no prazo ou um achado não for tratado no prazo. Campos obrigatórios:

1. ID e requisitos/achados cobertos;
2. justificativa (por que não é possível cumprir agora);
3. controles compensatórios, com evidência;
4. risco residual (severidade após compensação);
5. responsável nomeado pela correção;
6. aprovador nomeado, com autoridade conforme a seção 8, diferente do solicitante em `P2`/`P3`;
7. data de aprovação e data de expiração;
8. plano de saída (como e quando o requisito será atendido);
9. condições que anulam a exceção (ex.: mudança de exposição, exploração ativa conhecida, incidente);
10. cadência de revisão e estado.

Regras:
- **Duração máxima:** Crítico 30 dias; Alto 90 dias; Médio 180 dias; Baixo 365 dias — pela severidade do achado **antes** dos controles compensatórios. Renovação exige reavaliação e nova aprovação, com contador de renovações no T10: Crítico admite **no máximo uma** renovação, e só se o risco residual tiver sido repontuado abaixo de Crítico por controle compensatório verificado (`E2`/`E3`); Alto admite no máximo duas; além disso, apenas a autoridade do nível acima pode renovar, com plano de saída datado.
- O risco residual de requisito `NOT_TESTED`/`BLOCKED` coberto por exceção é pontuado como se estivesse em `FAIL` (pior caso plausível).
- A exceção só é **vigente** depois que os controles compensatórios declarados estiverem implantados e verificados (`E2`/`E3`); até lá, o achado segue aberto para fins de gate.
- **Exceção temporária de Médio/Baixo:** item do plano aprovado (T06) com responsável, prazo dentro do SLA e risco residual, aprovado pela autoridade da seção 8; registra-se no T10 referenciando o `REM-`, sem processo adicional.
- O agente **pode redigir** a exceção, **nunca aprová-la**.
- A exceção **não altera o estado** do requisito: um `FAIL` continua `FAIL`, com referência ao `EXC-`.
- Exceção expirada devolve o achado ao estado aberto, com prazo vencido, e é escalada.
- Recomendações `CONDICIONAL` não adotadas quando o gatilho estiver presente exigem decisão registrada (T04 ou relatório), não necessariamente exceção formal.

## 10. O que não é excepcionável

- As proibições absolutas PRH-01 a PRH-12 de [autorizacao-mudancas.md](autorizacao-mudancas.md#4-proibições-absolutas).
- Falsificar evidências, estados ou datas; apresentar `NOT_TESTED`/`BLOCKED` como `PASS`.
- Obrigações legais e regulatórias (ex.: prazos legais de comunicação de incidentes): aprovação interna não as dispensa.

## 11. Risco residual

- Após o tratamento, o achado é repontuado e o resultado registrado no T04.
- Toda recomendação de lançamento ou encerramento de avaliação lista os riscos residuais de severidade Médio ou superior, as exceções vigentes e os itens `NOT_TESTED`/`BLOCKED` relevantes.
- Risco residual zero não existe; o relatório nunca o afirma.

## 12. Exemplo completo

> **F-007 — Acesso a pedidos de outro tenant (BOLA) em `/v1/orders/{id}`**
> - Evidência: EV-031 (E3), teste em HML com duas contas de teste de tenants diferentes, autorizado por AUT-002.
> - Impacto: 3 (dados pessoais e comerciais de clientes); RC-7 aplicada (exposição entre tenants) → 3, não em escala comprovada.
> - Probabilidade: 3 (API exposta, exploração por enumeração simples, exige conta válida); RC-2 não se aplica (vetor autenticado).
> - Pontuação: 3 × 3 = 9 → **Alto**. CVSS v4.0 informado como insumo no relatório.
> - Confiança: Alta (reproduzido).
> - Prazo: correção ≤ 30 dias; gate `G5` bloqueado para `P2` até correção ou exceção aprovada.
> - Requisito relacionado: verificação de autorização por objeto em APIs ([M06](../modules/M06-apis-integracoes.md)).

## 13. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-05 | Chief Security Architect | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Chief Security Architect | Informativo não pontuado; Alto bloqueia G5/G6 em todos os perfis; definição de achado confirmado e tratamento de hipóteses Crítico/Alto; exceções: duração pela severidade original, vigência após compensatórios verificados, exceção temporária de Médio/Baixo via T06, limites de renovação, risco residual de itens não testados (exemplos e revisão REV-A) |
