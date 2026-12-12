# T11 — Relatório de Evidências

| Campo | Valor |
|---|---|
| ID | T11 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Indexar evidências (`EV-`) com integridade, redação e cobertura, resumindo estados por requisito |
| Quando usar | `G5` e todo gate com decisão; reteste; avaliação periódica (`G7`) |
| Quem preenche | Agente (papel Security Testing & Verification) |
| Quem aprova | Revisor independente em `P2`/`P3` para `PASS` de requisitos obrigatórios; dono do sistema recebe |
| Relacionados | [evidencias-estados.md](../core/evidencias-estados.md#5-registro-de-evidência), [T05](T05-relatorio-auditoria.md), [T09](T09-plano-testes.md), [gates.md](../core/gates.md#9-g5--testes-pré-release), [M20](../modules/M20-testes-validacao-auditoria.md) |

## Instruções de preenchimento

1. Uma linha por `EV-`, com todos os campos da [seção 5](../core/evidencias-estados.md#5-registro-de-evidência) de evidências-estados.
2. Hash SHA-256 do artefato bruto no momento da coleta; guarde o bruto em local controlado.
3. Redija segredos (tipo, local e, se preciso distinguir ocorrências, ID do KMS ou HMAC com chave do engajamento; nunca *hash* simples de senhas/PINs) e dados pessoais (contagens ou máscara); nunca publique em canal aberto.
4. `PASS` exige a força mínima (`E1` documental, `E2` técnico, `E3` comportamental positivo e negativo); `E0` mantém `NOT_TESTED`.
5. Evidência fornecida pelo usuário: origem "fornecida pelo usuário", integridade não verificada.
6. Mudança relevante no ativo invalida a evidência: volte o requisito a `NOT_TESTED`.
7. Não fabricar evidência, datas ou versões.

## 1. Declaração de cobertura

| Item | Registro |
|---|---|
| Escopo analisado / não analisado | <...> / <...> |
| Classe de ação mais alta e `AUT-` | <ACT-n / AUT-NNN> |
| Ferramentas e versões | <ou "nenhuma ferramenta executada"> |
| Janela (UTC) | <...> |
| Premissas / limitações | <...> |

## 2. Índice de evidências

| ID | Requisito(s) | Estado | Data/hora UTC | Ambiente | Ativo e escopo | Método (ACT) | Ferramenta/versão/regras | Executado por | Origem | Artefato (local) | SHA-256 | Resultado | Limitações | Redação | Revisor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EV-<NNN> | <...> | <estado> | <...> | <...> | <...> | <ACT-n> | <...> | <papel> | <coletada/usuário/terceiro> | <local> | <64 hex> | <resumo> | <...> | <...> | <papel, data> |

## 3. Resumo de estados por requisito

| Requisito | Estado agregado | Evidências (força) | Achado (`F-`) / exceção (`EXC-`) | Observação |
|---|---|---|---|---|
| <módulo/ID> | <estado> | <EV-NNN (E2)> | <...> | <amostra n/N, se houver> |

Agregação: pior estado entre escopos (`FAIL` > `PARTIAL` > `BLOCKED` > `NOT_TESTED` > `PASS`); amostragem registrada como "PASS (amostra n/N)" com seleção por risco + sorteio (semente registrada) e mínimo de max(3, 10%); `PASS` por amostra, com evidência fornecida pelo usuário ou com revisão não independente são contados separadamente.

## 4. Declaração de redação

Declaro que segredos e dados pessoais foram removidos ou mascarados conforme a [seção 6](../core/evidencias-estados.md#6-redação-e-minimização); artefatos brutos estão sob controle de acesso definido por <responsável>. Retenção: <política / premissa: até a próxima avaliação completa>.

## Exemplo mínimo preenchido

| ID | Requisito | Estado | UTC | Amb. | Método | Ferramenta | Origem | SHA-256 | Resultado | Limitações | Redação | Revisor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EV-002 | Autorização por objeto (M06) | FAIL | 2026-12-14T15:20Z | HML | ACT-3 (AUT-001) | cliente HTTP, v0.0 (fictícia) | coletada | `<hash 64 hex>` | Conta A leu pedido do tenant B (F-001) | 12 de 40 endpoints | ID do pedido mascarado | Revisor independente, 2026-12-15 |

Resumo: requisito de autorização por objeto = `FAIL` (EV-002, E3), F-001. Cobertura: HML apenas; PRD não analisada.

## Erros comuns

- Evidência sem hash ou sem local do artefato bruto.
- `PASS` com força insuficiente (ex.: `E1` para controle comportamental em `P2`/`P3`).
- Capturas com tokens, cookies ou dados pessoais visíveis.
- Reaproveitar evidência após mudança relevante do ativo.
- Declaração de cobertura omitindo o que não foi analisado.
- Agregar amostra como `PASS` total sem registrar `n/N`.
