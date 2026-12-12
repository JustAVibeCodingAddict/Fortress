# Changelog

Formato inspirado em *Keep a Changelog*; versionamento semântico. Mudanças por módulo ficam também na seção 16 de cada módulo.

## [1.0.0-rc.1] — 2026-12-11

Primeira versão candidata do pacote completo. Construída por orquestração multiagente (ver [build/REGISTRO_DELEGACAO.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/REGISTRO_DELEGACAO.md)); ainda sem piloto em projeto real.

### Adicionado
- `SKILL.md` (ponto de entrada, < 500 linhas) com regras inegociáveis R1–R13, fluxo de triagem, modos, classes de ação, estados, severidade, gates, mapa de módulos e *fallbacks*.
- `AGENT_ORCHESTRATION.md`: 16 papéis, ciclo O-1 a O-8, cartão de delegação, contrato de retorno, independência, resolução de conflitos (`DEC-`), segurança dos próprios agentes, veto do Safety & Change-Control, *fallbacks* e matriz domínio × agente.
- `core/`: contrato de módulos e vocabulário canônico; triagem e perfis `P1`–`P3`; modos Secure Build e Assess & Harden; classes de ação `ACT-0`–`ACT-6` e proibições PRH-01–PRH-12; estados de verificação e força de evidência `E0`–`E3`; método de risco, prazos, exceções e risco residual; gates `G0`–`G7` com algoritmo de decisão; protocolo de respostas.
- `modules/`: 20 módulos de domínio (M01–M20) com 394 requisitos obrigatórios e 117 recomendações condicionais, todos com verificação por classe de ação, evidência, PASS/FAIL, gates e referências.
- `templates/`: T01–T14 (intake, inventário, modelo de ameaças, riscos, auditoria, remediação, mudança, *rollback*, testes, exceções, evidências, autorização/regras de engajamento, incidente, delegação/quadro de tarefas).
- `checklists/`: *preflight* do agente, Secure Build, Assess & Harden, mudança em produção e checklists por gate gerados dos módulos.
- `matrices/`: rastreabilidade (gerada, `.md` e `.csv`), mapeamento indicativo de normas, aplicabilidade por tipo de sistema, domínio × agente e cobertura de ameaças.
- `examples/`: projeto pequeno (SB, `P1`), SaaS em crescimento (AH, `P2`) e ambiente corporativo complexo (Programa, `P3`).
- `references/REFERENCIAS.md`: registro autoritativo com versão, URL, data e estado de verificação (verificado, parcial, não verificado) e lista de divergências em relação ao catálogo inicial.
- `tools/validate_fortress.py`: validador estrutural (seções, campos, IDs, gates, classes de ação, links, âncoras, referências ao registro, promessas absolutas) e gerador de matriz/checklists, com autoteste.
- `GLOSSARIO.md`, `README.md`, `RELATORIO_QUALIDADE.md` e registros de construção (hoje em `docs/build/` do repositório).

### Revisado
- Três revisões defensivas independentes (224 achados, 16 Altos, nenhum Crítico) e uma revisão de documentação e consistência (54 itens); todos os Altos corrigidos. Destaques: algoritmo de gate com falha segura e casos de teste; classe de ação pelo efeito; origem da autorização; ação externa e instalação de ferramentas; caminho emergencial; regras sempre ativas; M04 revisto; novos requisitos SCM-019 (publicação em *registries* públicos) e NET-022 (HSTS obrigatório). Detalhes em [build/ACHADOS_REVISAO.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/ACHADOS_REVISAO.md).

### Escopo (2026-12-12)
- Por decisão do usuário (DEC-038), a skill passou a tratar apenas de segurança cibernética técnica do código e da estrutura. Saíram o conteúdo jurídico e de conformidade legal de todo o pacote: 12 requisitos removidos (um do M01, nove do M16, um do M13 e um do M17) e os demais reescritos como controles técnicos; M16 passou a "Proteção técnica de dados pessoais"; 14 referências legais foram retiradas do registro; os requisitos foram renumerados (511 no total). O papel "Privacy & Compliance" virou "Data Protection & Governance".

### Distribuição (2026-12-12)
- Repositório reorganizado no formato usual de skills públicas: a skill fica em `skills/fortress/`, os registros da construção em `docs/build/`, e a raiz traz `README.md`, `LICENSE` (MIT) e o catálogo de *plugin* do Claude Code (`.claude-plugin/`). O pacote `fortress.zip` passa a ser publicado como anexo da *release*. Links da skill para os registros da construção agora apontam para o GitHub.

### Decisões relevantes
- Ver [build/DECISOES_PREMISSAS.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/DECISOES_PREMISSAS.md) (DEC-001 a DEC-038, PRE-001 a PRE-006).

### Conhecido
- Pendências, limitações e itens não verificados: [RELATORIO_QUALIDADE.md](RELATORIO_QUALIDADE.md).
