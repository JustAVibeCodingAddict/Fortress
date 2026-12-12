# Checklists da FORTRESS

| Checklist | Tipo | Quando usar |
|---|---|---|
| [preflight-agente.md](preflight-agente.md) | Processo | Antes de **qualquer** ação `ACT-2` ou superior, e antes de responder com conclusões |
| [secure-build.md](secure-build.md) | Processo | Projeto novo (modo `SB`), fase a fase |
| [assess-harden.md](assess-harden.md) | Processo | Sistema existente (modo `AH`), fase a fase |
| [mudanca-producao.md](mudanca-producao.md) | Processo | Antes, durante e depois de mudança em produção (`ACT-6`) |
| [gate-G0.md](gate-G0.md) a [gate-G7.md](gate-G7.md) | Gerado dos módulos | Decisão de cada gate: requisitos de domínio mapeados ao gate |

Os checklists de gate (`gate-G0.md` … `gate-G7.md`) são **gerados** por `python3 -I tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos; não os edite manualmente. Os critérios de processo de cada gate e o algoritmo de decisão estão em [../core/gates.md](../core/gates.md).

Regras de preenchimento comuns: estados canônicos (`PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED`); nunca `PASS` sem evidência de força adequada; `NOT_APPLICABLE` com justificativa factual; evidências referenciadas por `EV-NNN` ([../core/evidencias-estados.md](../core/evidencias-estados.md)).
