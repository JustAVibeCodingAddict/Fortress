# Checklist de processo — Assess & Harden (AH)

Referência: [../core/modo-assess-harden.md](../core/modo-assess-harden.md). Marque cada item com o estado e a evidência/artefato.

| Fase | Item | Artefato | Estado |
|---|---|---|---|
| AH-0 | Triagem e T01 registrados | T01 | |
| AH-0 | Responsável pelos ativos identificado; autoridade do solicitante confirmada; ativos de terceiros excluídos sem autorização | T01, `AUT-` | |
| AH-0 | Autorizações por classe de ação (`ACT-2` escrita; `ACT-3` com T12); restrições operacionais e contatos | T12 | |
| AH-0 | **Decisão do G0** | Registro de gate | |
| AH-1 | Material lido (código, IaC, configs, *pipelines*, documentação, relatórios anteriores) | Notas | |
| AH-1 | OSINT passivo apenas de ativos do solicitante | Notas | |
| AH-1 | Documentação tratada como hipótese; divergências registradas | Achados | |
| AH-2 | Inventário real, fluxos e fronteiras **como estão** | T02, T03 | |
| AH-2 | Requisitos aplicáveis selecionados por módulo e perfil | Checklists de gate | |
| AH-2 | **Decisão do G1** | Registro de gate | |
| AH-3 | Cada requisito verificado com a menor classe de ação suficiente; estados e evidências registrados | T11 | |
| AH-3 | Achado Crítico comunicado imediatamente ao responsável, com recomendação de contenção e pedido de aprovação específico; horários de comunicação, aprovação e contenção registrados; hipótese Crítico/Alto verificada no prazo (deixa o gate `BLOQUEADO` até lá) | Registro | |
| AH-3 | Sinais de incidente → avaliação interrompida no escopo; M14 | T13 | |
| AH-4 | Achados pontuados (impacto × probabilidade, regras de contexto, confiança) e agrupados por causa raiz | T04 | |
| AH-5 | Relatório com cobertura e limitações | T05 | |
| AH-5 | Plano de correção com evidência, impacto, pré-requisitos, risco da mudança, teste, *rollback*, sequência e prazos | T06 | |
| AH-5 | ⛔ Aprovação do responsável registrada **item a item**, dada ao agente principal no canal designado; item adiado que passe do SLA exige exceção formal (T10, vigente só após compensatório verificado); Médio/Baixo do T06 aprovado vira exceção temporária registrada no T10 | T06, T10 | |
| AH-6 | Somente itens aprovados implementados (ACT-4 → ACT-5 → ACT-6) com G2–G6 | PRs, T07, T08 | |
| AH-6 | Desvios do plano → parada e aditivo de aprovação | T06 | |
| AH-7 | Reteste independente; estados e evidências atualizados; risco residual repontuado | T11, T04 | |
| AH-8 | Rotinas do G7 ativas; próximo ciclo recomeça em AH-0 | Calendário G7 | |
