# Checklist de processo — Secure Build (SB)

Referência: [../core/modo-secure-build.md](../core/modo-secure-build.md). Marque cada item com o estado e a evidência/artefato.

| Fase | Item | Artefato | Estado |
|---|---|---|---|
| SB-0 | Triagem feita (modo, perfil, esforço, módulos) e comunicada | T01 / bloco de triagem | |
| SB-0 | Classes de ação previstas (pelo efeito) e autorizações registradas (G0), concedidas pelo responsável ao agente principal no canal designado | `AUT-` | |
| SB-1 | Requisitos, usuários/papéis, dados, integrações e ambiente levantados | T01 | |
| SB-1 | Obrigações legais prováveis identificadas ("a confirmar com jurídico") | T01 | |
| SB-1 | Terceiros e serviços gerenciados listados | T02 | |
| SB-2 | Inventário de ativos e fluxos de dados | T02 | |
| SB-2 | Diagrama com fronteiras de confiança | T03 | |
| SB-2 | Modelo de ameaças na profundidade do perfil | T03 | |
| SB-2 | Requisitos aplicáveis selecionados (lista de IDs por módulo) | Checklists de gate | |
| SB-2 | Padrões seguros por padrão escolhidos; ADRs registrados (revisão independente em `P2`/`P3`) | ADRs | |
| SB-2 | Riscos iniciais e plano de testes rascunhado | T04, T09 | |
| SB-2 | **Decisão do G1** | Registro de gate | |
| SB-3 | Cada mudança passa pelo G2 (revisão, SAST, segredos, testes de autorização) | PRs | |
| SB-3 | Cada *build* promovível passa pelo G3; cada mudança de IaC pelo G4 | Saídas de ferramentas | |
| SB-3 | Modelo de ameaças atualizado quando surgem fronteiras/fluxos/dados novos | T03 | |
| SB-3 | Evidências registradas com estados honestos | T11 | |
| SB-4 | Plano de testes executado conforme perfil (ACT-3 só com T12, em HML) | T09, T12 | |
| SB-4 | *Logs*/alertas, *backup*/restauração e privacidade verificados | T11 | |
| SB-4 | Achados pontuados; riscos residuais, exceções e `NOT_TESTED` listados | T04, T05, T10 | |
| SB-4 | **Decisão do G5** e recomendação de lançamento (não lançar com Crítico aberto, Alto sem exceção vigente em qualquer perfil ou hipótese Crítico/Alto não verificada) | Registro de gate | |
| SB-5 | T07 e T08 aprovados; janela definida | T07, T08 | |
| SB-5 | Artefato verificado implantado; verificação pós-*deploy* | T11 | |
| SB-5 | **Decisão do G6** | Registro de gate | |
| SB-6 | Rotinas do G7 ativadas; gatilhos de reavaliação definidos | Calendário G7 | |
