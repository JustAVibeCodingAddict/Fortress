# Matriz domínio × agente (construção 1.0.0-rc.1)

Versão preenchida, para a construção deste pacote, da matriz exigida por [AGENT_ORCHESTRATION.md](../AGENT_ORCHESTRATION.md#14-matriz-domínio--agente): domínio, agente responsável, agente revisor, entregável, evidência e status. Para uso em projetos reais, copie a tabela de atribuição padrão daquele arquivo e o cartão/quadro do [T14](../templates/T14-delegacao-quadro-tarefas.md).

Evidência estrutural: `python3 -I tools/validate_fortress.py` (0 erros por módulo no momento da integração). Evidência de revisão: arquivos `build/reviews/REV-*.md` e a triagem em [build/ACHADOS_REVISAO.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/ACHADOS_REVISAO.md). Detalhes de execução: [build/REGISTRO_DELEGACAO.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/REGISTRO_DELEGACAO.md).

| Domínio | Responsável (tarefa) | Revisor (tarefa) | Entregável | Evidência | Status |
|---|---|---|---|---|---|
| Núcleo, `SKILL.md`, orquestração | Chief Security Architect (TASK-000) | Independent Defensive Reviewer A (TASK-027); Documentation & Consistency (TASK-030) | `SKILL.md`, `AGENT_ORCHESTRATION.md`, `core/*` | Validador; REV-A | DONE |
| M01 Governança | Privacy & Compliance (TASK-015) | Reviewer B (TASK-028) | [M01](../modules/M01-governanca-risco-politicas.md) | Validador; REV-B | DONE |
| M02 Ameaças e arquitetura | Threat Modeling (TASK-001) | Reviewer B | [M02](../modules/M02-modelagem-ameacas-arquitetura.md) | Validador; REV-B | DONE |
| M03 Identidade | API & Identity (TASK-003) | Reviewer B | [M03](../modules/M03-identidade-autenticacao-autorizacao.md) | Validador; REV-B | DONE |
| M04 PAM e insider | Enterprise & Insider Risk (TASK-012) | Reviewer B | [M04](../modules/M04-pam-sod-insider-risk.md) | Validador; REV-B | DONE |
| M05 Aplicações | Application Security (TASK-002) | Reviewer B | [M05](../modules/M05-aplicacoes-logica-negocio.md) | Validador; REV-B | DONE |
| M06 APIs | API & Identity (TASK-004) | Reviewer B | [M06](../modules/M06-apis-integracoes.md) | Validador; REV-B | DONE |
| M07 Dados e cripto | Data Security (TASK-005) | Reviewer B | [M07](../modules/M07-dados-criptografia-chaves-segredos.md) | Validador; REV-B | DONE |
| M08 Armazenamento | Data Security (TASK-006) | Reviewer B | [M08](../modules/M08-bancos-caches-filas-armazenamento.md) | Validador; REV-B | DONE |
| M09 SO e endpoints | Cloud & Infrastructure (TASK-008) | Reviewer B | [M09](../modules/M09-sistemas-operacionais-endpoints.md) | Validador; REV-B | DONE |
| M10 Redes | Cloud & Infrastructure (TASK-009) | Reviewer B | [M10](../modules/M10-redes-dns-tls-segmentacao.md) | Validador; REV-B | DONE |
| M11 Cloud e Kubernetes | Cloud & Infrastructure (TASK-007) | Reviewer C (TASK-029) | [M11](../modules/M11-cloud-containers-kubernetes-iac.md) | Validador; REV-C | DONE |
| M12 DevSecOps | DevSecOps & Supply Chain (TASK-010) | Reviewer C | [M12](../modules/M12-devsecops-cicd-repositorios.md) | Validador; REV-C | DONE |
| M13 Cadeia de suprimentos | DevSecOps & Supply Chain (TASK-011) | Reviewer C | [M13](../modules/M13-cadeia-suprimentos-dependencias.md) | Validador; REV-C | DONE |
| M14 Detecção e resposta | Detection, IR & Resilience (TASK-017) | Reviewer C | [M14](../modules/M14-logging-deteccao-resposta.md) | Validador; REV-C | DONE |
| M15 Continuidade | Detection, IR & Resilience (TASK-018) | Reviewer C | [M15](../modules/M15-backup-continuidade-resiliencia.md) | Validador; REV-C | DONE |
| M16 Privacidade | Privacy & Compliance (TASK-016) | Reviewer C | [M16](../modules/M16-privacidade-protecao-dados.md) | Validador; REV-C | DONE |
| M17 Terceiros | Enterprise & Insider Risk (TASK-013) | Reviewer C | [M17](../modules/M17-terceiros-fornecedores.md) | Validador; REV-C | DONE |
| M18 IA e agentes | AI/LLM & Agent Security (TASK-020) | Reviewer C | [M18](../modules/M18-ia-llm-agentes.md) | Validador; REV-C | DONE |
| M19 Física | Enterprise & Insider Risk (TASK-014) | Reviewer C | [M19](../modules/M19-seguranca-fisica.md) | Validador; REV-C | DONE |
| M20 Testes e auditoria | Security Testing & Verification (TASK-019) | Reviewer C | [M20](../modules/M20-testes-validacao-auditoria.md) | Validador; REV-C | DONE |
| Templates T01–T14 | Safety & Change-Control (TASK-022) | Reviewer A | [templates/](../templates/README.md) | Validador; REV-A | DONE |
| Referências e normas | Standards Researcher (TASK-021) | Chief Security Architect (verificação pontual); Documentation & Consistency | [REFERENCIAS](../references/REFERENCIAS.md), [mapeamento](mapeamento-normas.md) | Registro com estado por item | DONE |
| Exemplos | Examples (TASK-023 a TASK-025) | Documentation & Consistency (TASK-030) | `examples/EX01`–`EX03` | Validador; REV-D | DONE |
| Cobertura de ameaças | Threat Modeling (TASK-026) | Documentation & Consistency | [cobertura-ameacas.md](cobertura-ameacas.md) | Validador; REV-D | DONE |
