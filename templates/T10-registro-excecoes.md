# T10 — Registro de Exceções

| Campo | Valor |
|---|---|
| ID | T10 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Registrar exceções formais a requisitos obrigatórios ou prazos, com controles compensatórios, aprovador, expiração e revisões |
| Quando usar | Requisito `OBRIGATÓRIO` não atendido no prazo ou achado não tratado no prazo; `G5`, `G6` e revisão em `G7` |
| Quem preenche | Agente redige; solicitante e responsável completam |
| Quem aprova | Pessoa com a autoridade da [tabela](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco), diferente do solicitante em `P2`/`P3`. O agente nunca aprova |
| Relacionados | [risco-excecoes.md](../core/risco-excecoes.md#9-exceções), [T04](T04-registro-riscos.md), [T05](T05-relatorio-auditoria.md), [gates.md](../core/gates.md#2-algoritmo-de-decisão) |

## Instruções de preenchimento

1. Preencha os 10 campos; campo vazio invalida o pedido.
2. A exceção não altera estados: um `FAIL` continua `FAIL`, com referência ao `EXC-`.
3. Controles compensatórios exigem evidência (`E2`/`E3`), não alegação.
4. Não são excepcionáveis: PRH-01 a PRH-12, falsificação de evidências e obrigações legais ([seção 10](../core/risco-excecoes.md#10-o-que-não-é-excepcionável)).
5. Respeite a duração máxima (pela severidade original); renovação exige reavaliação e nova aprovação, com contador: Crítico no máximo 1 renovação (só com residual abaixo de Crítico por compensatório verificado), Alto no máximo 2; além disso, só a autoridade do nível acima.
6. A exceção só é **vigente** depois de os compensatórios estarem implantados e verificados (`E2`/`E3`); até lá o item segue aberto para o gate. Exceção temporária de Médio/Baixo: item do plano aprovado ([T06](T06-plano-remediacao.md)) com responsável, prazo dentro do SLA e residual, aprovado pela autoridade da tabela; registre aqui com o `REM-` (expiração = prazo do SLA).
7. Sem segredos nem dados pessoais reais.

## 1. Duração máxima e autoridade

| Severidade | Duração máx. | Autoridade (P1) | P2 | P3 |
|---|---|---|---|---|
| Crítico | 30 dias | Dono do sistema (controles compensatórios, prazo ≤ 30 dias) | Executivo responsável + liderança de segurança | Executivo responsável + comitê de risco |
| Alto | 90 dias | Dono do sistema | Diretor/dono do negócio + liderança de segurança | Idem + comitê de risco |
| Médio | 180 dias | Dono do sistema | Dono do sistema + responsável de segurança | Idem |
| Baixo | 365 dias | Dono do sistema | Dono do sistema | Dono do sistema |

## 2. Registro da exceção

| # | Campo | Valor |
|---|---|---|
| 1 | ID e itens cobertos | EXC-<NNN>; <requisitos, F-NNN> |
| 2 | Justificativa | <por que não é possível cumprir agora> |
| 3 | Controles compensatórios (com evidência) | <...; EV-NNN> |
| 4 | Risco residual | <I × P, severidade> |
| 5 | Responsável pela correção | <nome/papel> |
| 6 | Aprovador (autoridade) | <nome/papel; ≠ solicitante em P2/P3> |
| 7 | Aprovação / expiração | <AAAA-MM-DD> / <AAAA-MM-DD> |
| 8 | Plano de saída | <como e quando; REM-NNN> |
| 9 | Condições que anulam | <ex.: exploração ativa, mudança de exposição, incidente> |
| 10 | Cadência de revisão e estado | <ex.: mensal> / <aprovada, não vigente / vigente / expirada / encerrada> |
| 11 | Renovações | <contador: 0/1/2; aprovador de cada renovação> |

Vigente desde: <data de verificação dos compensatórios, EV-NNN>. Solicitante: <papel>. O agente redigiu; não aprovou.

## 3. Log de revisões e renovações

| Data | Tipo (revisão/renovação/encerramento) | Resultado | Revisor/aprovador | Observação |
|---|---|---|---|---|
| <...> | <...> | <...> | <...> | <duas renovações sem progresso escalam> |

## Exemplo mínimo preenchido

| # | Campo | Valor |
|---|---|---|
| 1 | EXC-001 | F-003 (Médio): TLS 1.0 ainda aceito em `legacy.example.com` |
| 2 | Justificativa | Equipamento legado de parceiro só negocia TLS 1.0; substituição contratada para fevereiro |
| 3 | Compensatórios | Acesso restrito a 198.51.100.0/24 (EV-008, E2) |
| 4 | Residual | 2 × 1 = 2, Baixo |
| 5 | Responsável | Líder de infraestrutura (papel fictício) |
| 6 | Aprovador | Dono do sistema + responsável de segurança (P2) |
| 7 | Vigência | 2026-12-11 até 2027-03-11 (≤ 180 dias) |
| 8 | Saída | REM-004 até 2027-02-28 |
| 9 | Anulação | Abertura do acesso à internet ou incidente |
| 10 | Revisão | Mensal; vigente desde 2026-12-11 (compensatório verificado, EV-008) |
| 11 | Renovações | 0 |

## Erros comuns

- Exceção sem expiração ou acima da duração máxima.
- Controle compensatório alegado, sem evidência.
- Mudar o estado do requisito para `PASS` por haver exceção.
- Aprovador igual ao solicitante em `P2`/`P3` ou sem autoridade suficiente.
- Renovar além do limite (Crítico 1, Alto 2) ou sem escalonamento.
- Contar a exceção como vigente antes de verificar os compensatórios.
- Tentar excepcionar proibição absoluta ou obrigação legal.
