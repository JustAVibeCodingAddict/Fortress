# T06 — Plano de Remediação

| Campo | Valor |
|---|---|
| ID | T06 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Planejar correções (contenção primeiro), sequência dev, HML, PRD, verificação e rollback, e registrar a aprovação do plano |
| Quando usar | Modo `AH`, após a avaliação e antes de qualquer mudança relevante (`ACT-4+`); ciclo novo a cada plano |
| Quem preenche | Agente (papéis de domínio + Safety & Change-Control) |
| Quem aprova | Responsável técnico (`P1`/`P2`); em `P3` também liderança de segurança e processo de mudanças ([quem autoriza o quê](../core/autorizacao-mudancas.md#3-quem-autoriza-o-quê)) |
| Relacionados | [T05](T05-relatorio-auditoria.md), [T04](T04-registro-riscos.md), [T07](T07-aprovacao-mudanca.md), [T08](T08-plano-rollback.md), [T09](T09-plano-testes.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md#6-escopo-e-validade-da-aprovação) |

## Instruções de preenchimento

1. Um item por correção, ligado a achados `F-`; priorize contenção de Crítico/Alto exposto antes de correção definitiva.
2. Prazos pelo [SLA](../core/risco-excecoes.md#6-prazos-padrão-de-tratamento); prazo maior exige aceite registrado ou `EXC-`.
3. Sequência obrigatória: `ACT-4` (dev, `G2`/`G3`/`G4`), `ACT-5` (HML), `ACT-6` (PRD, com [T07](T07-aprovacao-mudanca.md) e [T08](T08-plano-rollback.md)).
4. Pular HML só com justificativa e risco aceito por escrito.
5. A aprovação lista exatamente os itens aprovados; o agente não aprova o próprio plano.
6. Nada de segredos nem dados reais no plano.
7. Item de achado Médio/Baixo aprovado aqui, com responsável e prazo dentro do SLA, só deixa de reprovar o gate se também for registrado no [T10](T10-registro-excecoes.md) como exceção temporária (referenciando o `REM-`); item adiado ou não aprovado não conta.

## 1. Itens do plano

| ID | Achados | Ação | Responsável | Sequência | Pré-requisitos | Risco da mudança | Verificação (`T09`/`EV-`) | Rollback | Prazo (SLA) | Dependências |
|---|---|---|---|---|---|---|---|---|---|---|
| REM-<NNN> | <F-NNN> | <ação concreta> | <papel> | <dev → HML → PRD> | <backup, janela> | <Baixo/Médio/Alto> | <TP-NNN, ACT-n> | <RB-NNN> | <contenção / definitiva> | <REM-NNN> |

## 2. Priorização

| Ordem | Item | Tipo (contenção/definitiva) | Justificativa (severidade, exposição, KEV) |
|---|---|---|---|
| 1 | REM-<NNN> | <...> | <...> |

## 3. Aprovação

| Campo | Valor |
|---|---|
| Itens aprovados (lista exata) | <REM-NNN, REM-NNN> |
| Itens não aprovados / adiados | <REM-NNN — motivo> |
| Ambientes e classes de ação cobertos | <ACT-4, ACT-5 / ACT-6 só com T07> |
| Janela | <início–fim, fuso> |
| Validade | <até AAAA-MM-DD> |
| Aprovador (nome/papel, base da autoridade) | <...> |
| Data / assinatura | <...> |

A aprovação cobre apenas os itens listados, nos ambientes e na janela indicados. Não cobre mudanças futuras nem itens não listados; qualquer desvio exige aditivo e nova aprovação.

## Exemplo mínimo preenchido

| ID | Achados | Ação | Resp. | Sequência | Risco | Verificação | RB | Prazo |
|---|---|---|---|---|---|---|---|---|
| REM-001 | F-001 | Validar `tenant_id` do recurso contra a sessão em `api.example.com` | Líder técnico | dev → HML → PRD | Médio | TP-001 (ACT-3, AUT-001, HML) | RB-001 | Definitiva ≤ 30 dias (Alto) |

Aprovação: itens REM-001; ACT-4 e ACT-5 agora; ACT-6 somente com T07 e T08 aprovados. Janela de HML: 2026-12-14 14:00–18:00 UTC. Validade: 2026-12-31. Aprovador: Diretor de engenharia (papel).

## Erros comuns

- Aprovar "o plano" em bloco sem listar os itens.
- Começar `ACT-4` relevante antes da aprovação do plano no modo `AH`.
- Omitir contenção imediata para achado Crítico/Alto exposto.
- Item sem verificação ou sem rollback.
- Tratar a aprovação como válida para ciclos futuros ou fora da janela.
- Aprovador igual ao implementador em `P2`/`P3`.
