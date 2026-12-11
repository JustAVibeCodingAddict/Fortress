# Checklist do gate G0 — Intake, escopo e autorização

> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos. Não edite manualmente: altere o módulo e gere de novo.

Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` ([core/evidencias-estados.md](../core/evidencias-estados.md)).

Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e `Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.

## M01 — GOV

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [GOV-001](../modules/M01-governanca-risco-politicas.md#gov-001--executivo-responsável-e-dono-da-segurança-nomeados) | Executivo responsável e dono da segurança nomeados | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-002](../modules/M01-governanca-risco-politicas.md#gov-002--raci-de-segurança-e-donos-de-risco) | RACI de segurança e donos de risco | OBRIG. | P2, P3 |  |  |  |
| [GOV-003](../modules/M01-governanca-risco-politicas.md#gov-003--política-de-segurança-com-dono-aprovação-e-versão) | Política de segurança com dono, aprovação e versão | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-004](../modules/M01-governanca-risco-politicas.md#gov-004--conjunto-mínimo-de-políticas-por-perfil) | Conjunto mínimo de políticas por perfil | OBRIG. | P2, P3 |  |  |  |
| [GOV-006](../modules/M01-governanca-risco-politicas.md#gov-006--apetite-e-tolerância-a-risco-definidos) | Apetite e tolerância a risco definidos | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-008](../modules/M01-governanca-risco-politicas.md#gov-008--aceite-de-risco-e-exceções-com-autoridade-e-prazo) | Aceite de risco e exceções com autoridade e prazo | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-009](../modules/M01-governanca-risco-politicas.md#gov-009--registro-de-obrigações-regulatórias-por-jurisdição-e-setor) | Registro de obrigações regulatórias por jurisdição e setor | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-016](../modules/M01-governanca-risco-politicas.md#gov-016--alegações-de-conformidade-somente-com-base-em-auditoria) | Alegações de conformidade somente com base em auditoria | OBRIG. | P1, P2, P3 |  |  |  |

## M12 — DSO

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DSO-001](../modules/M12-devsecops-cicd-repositorios.md#dso-001--sdlc-seguro-documentado-e-mapeado-ao-nist-ssdf) | SDLC seguro documentado e mapeado ao NIST SSDF | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-002](../modules/M12-devsecops-cicd-repositorios.md#dso-002--acesso-ao-vcs-com-sso-mfa-e-menor-privilégio) | Acesso ao VCS com SSO, MFA e menor privilégio | OBRIG. | P1, P2, P3 |  |  |  |

## M16 — PRV

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PRV-002](../modules/M16-privacidade-protecao-dados.md#prv-002--bases-legais-e-finalidade-por-operação-de-tratamento) | Bases legais e finalidade por operação de tratamento | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-004](../modules/M16-privacidade-protecao-dados.md#prv-004--transparência-aviso-de-privacidade) | Transparência: aviso de privacidade | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-013](../modules/M16-privacidade-protecao-dados.md#prv-013--transferências-internacionais) | Transferências internacionais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-014](../modules/M16-privacidade-protecao-dados.md#prv-014--encarregadodpo-e-requisitos-de-privacidade-em-contratos-com-operadores) | Encarregado/DPO e requisitos de privacidade em contratos com operadores | OBRIG. | P1, P2, P3 |  |  |  |

## M17 — TPR

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TPR-001](../modules/M17-terceiros-fornecedores.md#tpr-001--inventário-de-fornecedores-com-dono-e-finalidade) | Inventário de fornecedores com dono e finalidade | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-002](../modules/M17-terceiros-fornecedores.md#tpr-002--classificação-de-criticidade-do-fornecedor) | Classificação de criticidade do fornecedor | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-003](../modules/M17-terceiros-fornecedores.md#tpr-003--due-diligence-proporcional-à-criticidade) | Due diligence proporcional à criticidade | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-005](../modules/M17-terceiros-fornecedores.md#tpr-005--cláusulas-contratuais-mínimas-de-segurança) | Cláusulas contratuais mínimas de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-006](../modules/M17-terceiros-fornecedores.md#tpr-006--notificação-de-incidentes-pelo-fornecedor-com-prazo) | Notificação de incidentes pelo fornecedor com prazo | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-018](../modules/M17-terceiros-fornecedores.md#tpr-018--nenhum-teste-em-ativo-de-fornecedor-sem-autorização-dele) | Nenhum teste em ativo de fornecedor sem autorização dele | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-C05](../modules/M17-terceiros-fornecedores.md#tpr-c05--fornecedores-de-ia-modelos-e-agentes) | Fornecedores de IA, modelos e agentes | COND. | P2, P3 |  |  |  |

## M19 — PHY

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PHY-014](../modules/M19-seguranca-fisica.md#phy-014--testes-físicos-somente-com-t12-aprovação-jurídica-e-predial) | Testes físicos somente com T12, aprovação jurídica e predial | OBRIG. | P1, P2, P3 |  |  |  |

## M20 — TST

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TST-001](../modules/M20-testes-validacao-auditoria.md#tst-001--plano-de-testes-de-segurança-por-perfil-e-declaração-de-cobertura) | Plano de testes de segurança por perfil e declaração de cobertura | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-002](../modules/M20-testes-validacao-auditoria.md#tst-002--autorização-prévia-para-qualquer-teste-ativo-e-proibição-de-alvos-de-terceiros) | Autorização prévia para qualquer teste ativo e proibição de alvos de terceiros | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-003](../modules/M20-testes-validacao-auditoria.md#tst-003--ambiente-de-teste-semelhante-à-produção-e-dados-sem-pessoas-reais) | Ambiente de teste semelhante à produção e dados sem pessoas reais | OBRIG. | P1, P2, P3 |  |  |  |
