# Relatório Final de Qualidade e Lacunas — FORTRESS 1.0.0-rc.1

| Campo | Valor |
|---|---|
| Versão do pacote | 1.0.0-rc.1 |
| Data | 2026-12-11 |
| Responsável | Chief Security Architect (agente principal) |
| Base | Especificação em [build/spec/](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/spec/PROMPT_CLAUDE.md), decisões em [build/DECISOES_PREMISSAS.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/DECISOES_PREMISSAS.md), revisões em [build/ACHADOS_REVISAO.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/ACHADOS_REVISAO.md) |

## Sumário
1. [Resultado](#1-resultado)
2. [Árvore de arquivos](#árvore-de-arquivos)
3. [Conteúdo entregue](#3-conteúdo-entregue)
4. [Agentes utilizados e tarefas delegadas](#4-agentes-utilizados-e-tarefas-delegadas)
5. [Referências consultadas](#5-referências-consultadas)
6. [Testes de aceite do pacote](#6-testes-de-aceite-do-pacote)
7. [Testes de qualidade executados](#7-testes-de-qualidade-executados)
8. [Revisão independente e correções](#8-revisão-independente-e-correções)
9. [Limitações, premissas e pendências](#9-limitações-premissas-e-pendências)
10. [Caminho do pacote final](#10-caminho-do-pacote-final)

---

## 1. Resultado

O pacote cobre os 20 domínios da especificação com 511 requisitos testáveis, restritos à segurança técnica do código e da estrutura (questões jurídicas e de conformidade legal estão fora do escopo por decisão do usuário, DEC-038). O núcleo operacional da skill está completo: autorização, estados de evidência, gates, risco, orquestração e protocolo de respostas. A validação estrutural automatizada não aponta erros. Três revisores independentes examinaram o pacote e um quarto revisou a consistência. Todos os achados de severidade Alta foram corrigidos.

**Recomendação do agente principal:** liberar como **versão candidata para uso piloto**. Não recomendo tratá-la como norma definitiva antes de três pendências da [seção 9](#9-limitações-premissas-e-pendências): reteste independente das correções, piloto em projeto real e verificação das referências ainda não confirmadas. No vocabulário da própria FORTRESS, esta é uma recomendação, não uma decisão de gate: a decisão cabe ao responsável pelo pacote.

## Árvore de arquivos

```text
skills/fortress/
├── AGENT_ORCHESTRATION.md
├── CHANGELOG.md
├── GLOSSARIO.md
├── MANIFEST.sha256
├── README.md
├── RELATORIO_QUALIDADE.md
├── SKILL.md
├── checklists/
│   ├── README.md
│   ├── assess-harden.md
│   ├── gate-G0.md
│   ├── gate-G1.md
│   ├── gate-G2.md
│   ├── gate-G3.md
│   ├── gate-G4.md
│   ├── gate-G5.md
│   ├── gate-G6.md
│   ├── gate-G7.md
│   ├── mudanca-producao.md
│   ├── preflight-agente.md
│   └── secure-build.md
├── core/
│   ├── autorizacao-mudancas.md
│   ├── evidencias-estados.md
│   ├── gates.md
│   ├── modo-assess-harden.md
│   ├── modo-secure-build.md
│   ├── padrao-modulos.md
│   ├── protocolo-respostas.md
│   ├── risco-excecoes.md
│   └── triagem-perfis.md
├── examples/
│   ├── EX01-projeto-pequeno.md
│   ├── EX02-saas-crescimento.md
│   └── EX03-corporativo-complexo.md
├── matrices/
│   ├── aplicabilidade.md
│   ├── cobertura-ameacas.md
│   ├── dominio-agente.md
│   ├── mapeamento-normas.md
│   ├── rastreabilidade.csv
│   └── rastreabilidade.md
├── modules/
│   ├── M01-governanca-risco-politicas.md
│   ├── M02-modelagem-ameacas-arquitetura.md
│   ├── M03-identidade-autenticacao-autorizacao.md
│   ├── M04-pam-sod-insider-risk.md
│   ├── M05-aplicacoes-logica-negocio.md
│   ├── M06-apis-integracoes.md
│   ├── M07-dados-criptografia-chaves-segredos.md
│   ├── M08-bancos-caches-filas-armazenamento.md
│   ├── M09-sistemas-operacionais-endpoints.md
│   ├── M10-redes-dns-tls-segmentacao.md
│   ├── M11-cloud-containers-kubernetes-iac.md
│   ├── M12-devsecops-cicd-repositorios.md
│   ├── M13-cadeia-suprimentos-dependencias.md
│   ├── M14-logging-deteccao-resposta.md
│   ├── M15-backup-continuidade-resiliencia.md
│   ├── M16-privacidade-protecao-dados.md
│   ├── M17-terceiros-fornecedores.md
│   ├── M18-ia-llm-agentes.md
│   ├── M19-seguranca-fisica.md
│   └── M20-testes-validacao-auditoria.md
├── references/
│   └── REFERENCIAS.md
├── templates/
│   ├── README.md
│   ├── T01-intake-projeto.md
│   ├── T02-inventario-ativos.md
│   ├── T03-modelo-ameacas.md
│   ├── T04-registro-riscos.md
│   ├── T05-relatorio-auditoria.md
│   ├── T06-plano-remediacao.md
│   ├── T07-aprovacao-mudanca.md
│   ├── T08-plano-rollback.md
│   ├── T09-plano-testes.md
│   ├── T10-registro-excecoes.md
│   ├── T11-relatorio-evidencias.md
│   ├── T12-autorizacao-regras-engajamento.md
│   ├── T13-registro-incidente.md
│   └── T14-delegacao-quadro-tarefas.md
└── tools/
    └── validate_fortress.py
```

O registro da construção (especificação original, *briefs*, decisões, quadro de tarefas, delegações, revisões) fica fora da skill, em `docs/build/` do repositório, e não é necessário em *runtime*.

## 3. Conteúdo entregue

Medido em 2026-12-11 sobre o pacote final (script de contagem sobre a matriz de rastreabilidade gerada):

| Métrica | Valor |
|---|---|
| Arquivos no pacote | 88 (85 em Markdown, 21.697 linhas de Markdown) |
| Módulos de domínio | 20 (M01–M20), cada um com 16 seções obrigatórias |
| Requisitos | 511: 394 obrigatórios e 117 condicionais |
| Controles fundamentais (obrigatórios em `P1`, valem para todos os perfis) | 316 |
| Obrigatórios por perfil | P1 316 · P2 393 · P3 394 |
| Requisitos por gate | G0 21 · G1 242 · G2 128 · G3 64 · G4 65 · G5 213 · G6 137 · G7 371 |
| Classes de ação citadas nas verificações | ACT-1 494 · ACT-2 185 · ACT-3 242 (sempre com T12) · ACT-0 4 · ACT-4/5/6 4 (testes executados pelo responsável em DEV/HML, revisados pelo agente) |
| Força de evidência citada | E1 225 · E2 422 · E3 243 |
| Requisitos com referência cruzada explícita a outros módulos | 67 |
| Templates · checklists · matrizes · exemplos | 14 · 13 (5 de processo + 8 de gate) · 6 arquivos · 3 |

| Componente | Conteúdo |
|---|---|
| Ponto de entrada | [SKILL.md](SKILL.md): regras inegociáveis R1–R13, fluxo de entrada, modos, classes de ação, estados, severidade, gates, mapa de módulos, recursos, *fallbacks* e limitações |
| Núcleo (`core/`) | Contrato de módulos e vocabulário canônico; triagem e perfis; modos Secure Build e Assess & Harden; autorização e controle de mudanças (ACT-0–ACT-6, PRH-01–PRH-12, caminho emergencial, critérios de parada e retomada); evidências e estados (E0–E3, redação, amostragem, agregação); risco, prazos e exceções; gates G0–G7 com algoritmo de falha segura e casos de teste; protocolo de respostas com lista canônica de paradas |
| Orquestração | [AGENT_ORCHESTRATION.md](AGENT_ORCHESTRATION.md): 16 papéis, ciclo O-1–O-8, cartão de delegação, contrato de retorno, independência, conflitos, segurança dos próprios agentes, veto do Safety & Change-Control, *fallbacks* e matriz domínio × agente |
| Módulos | M01–M20, cada um com as 16 seções obrigatórias (objetivo, ameaças, aplicabilidade, obrigatórios, condicionais, procedimentos SB/AH, ferramentas, evidências, PASS/FAIL, exceções, *rollback*, exemplos e anti-padrões, atuação do agente, referências, relações, histórico) |
| Templates | T01–T14: intake, inventário, modelo de ameaças, riscos, auditoria, remediação, aprovação de mudança, *rollback*, testes, exceções, evidências e três adicionais (autorização/regras de engajamento, incidente, delegação/quadro de tarefas) |
| Checklists | *Preflight* do agente, Secure Build, Assess & Harden, mudança em produção e oito checklists por gate gerados dos módulos |
| Matrizes | Rastreabilidade (gerada, `.md` e `.csv`, com referências cruzadas), mapeamento indicativo de normas, aplicabilidade por tipo de sistema, domínio × agente, cobertura de ameaças (STRIDE, 15 táticas do ATT&CK v20, ameaças transversais) |
| Exemplos | Projeto pequeno (SB, P1), SaaS em crescimento (AH, P2), corporativo complexo (Programa, P3) |
| Documentação | [README.md](README.md) (instalação, uso, estrutura, manutenção, limitações, regras sempre ativas), [GLOSSARIO.md](GLOSSARIO.md), [CHANGELOG.md](CHANGELOG.md), este relatório |
| Ferramenta | `tools/validate_fortress.py` (biblioteca padrão): valida estrutura, campos, IDs, gates, classes de ação, links, âncoras, referências ao registro e linguagem absoluta; gera matriz e checklists; autoteste |

Cobertura do escopo universal da especificação (§3) — todos os itens têm módulo dono:

| Item do escopo | Módulos |
|---|---|
| Sites, aplicações web, mobile, desktop, SaaS | M05, M03, M06 |
| Sistemas embarcados/IoT | M09 (dispositivos, *firmware*), M05 (código) |
| APIs REST, GraphQL, gRPC, *webhooks*, integrações | M06 |
| *Backend*, *frontend*, lógica de negócio, autenticação, autorização | M05, M03 |
| Bancos relacionais/NoSQL, *caches*, filas, armazenamento | M08, M07 |
| SO, *endpoints*, servidores, virtualização, containers | M09, M11 |
| Redes, DNS, TLS, *firewalls*, *gateways*, VPN, segmentação | M10 |
| Cloud pública/privada/híbrida, serviços gerenciados | M11 |
| Kubernetes, IaC, CI/CD | M11, M12 |
| Repositórios, artefatos, *registries*, dependências, cadeia de suprimentos | M12, M13 |
| Identidade corporativa, diretórios, SSO, PAM, contas de serviço, dispositivos | M03, M04, M09 |
| *Backup*, DR, alta disponibilidade, continuidade | M15 |
| Ambientes dev/teste/homologação/produção | `core/autorizacao-mudancas.md` §10, M02, M07, M12 |
| Dados pessoais, financeiros, confidenciais, regulados | M07, M16, M01 |
| Governança, risco, auditoria, terceiros, conformidade | M01, M17, M20, `core/risco-excecoes.md` |
| IA/LLM e agentes | M18, `AGENT_ORCHESTRATION.md` §10 |
| Segurança física | M19 |

## 4. Agentes utilizados e tarefas delegadas

Execução real com a ferramenta de subagentes da plataforma; nenhuma execução foi simulada. O detalhamento por tarefa (executor, modelo, tentativas, revisor) está em [build/REGISTRO_DELEGACAO.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/REGISTRO_DELEGACAO.md) e o quadro de dependências em [build/QUADRO_TAREFAS.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/QUADRO_TAREFAS.md).

| Grupo | Tarefas | Papéis | Executor |
|---|---|---|---|
| Autoria de módulos | TASK-001–TASK-020 | Threat Modeling, Application Security, API & Identity (2 instâncias), Data Security, Cloud & Infrastructure (2), DevSecOps & Supply Chain, Enterprise & Insider Risk (2), Privacy & Compliance, Detection/IR & Resilience, Security Testing, AI/LLM & Agent Security | Subagentes reais |
| Pesquisa de referências | TASK-021 | Standards & References Researcher | Subagente real |
| Templates | TASK-022 | Safety & Change-Control | Subagente real |
| Exemplos e cobertura | TASK-023–TASK-026 | Examples (3), Threat Modeling | Subagentes reais |
| Revisão independente | TASK-027–TASK-029 | Independent Defensive Reviewer (3 instâncias) | Subagentes reais |
| Revisão de consistência | TASK-030 | Documentation & Consistency Reviewer | Subagente real |
| Remediação | TASK-031–TASK-040 | Implementation/Remediation (10 instâncias) | Subagentes reais |
| Arquitetura, núcleo, integração | TASK-000 | Chief Security Architect | Agente principal |

Fatos relevantes da execução:
- A primeira rodada (14 subagentes em paralelo) foi interrompida por limites de uso **antes de gravar qualquer entregável**; a construção foi refeita em lotes, com gravação incremental (DEC-016).
- Houve mais três interrupções por limite de uso; em todas, os agentes foram retomados a partir do trabalho gravado em disco.
- Autores e remediadores usaram o modelo Sonnet; revisores independentes, pesquisa e integração usaram o Opus (diversidade de modelo entre autor e revisor).
- Três subagentes gravaram entregáveis completos e válidos, mas foram interrompidos antes de devolver o relatório final (TASK-015/016, TASK-019, TASK-023); seus arquivos passaram por validação e revisão independente.

## 5. Referências consultadas

Registro autoritativo: [references/REFERENCIAS.md](references/REFERENCIAS.md) (versão, URL oficial, data e estado de verificação de cada item).

| Estado | Quantidade |
|---|---|
| VERIFICADO | 50 |
| PARCIAL | 11 |
| NÃO_VERIFICADO | 58 (11 do registro principal e 47 entradas complementares citadas pelos módulos) |
| **Total** | **119** (72 principais, após remover as referências legais, + 47 complementares) |

- **Método:** buscas web restritas a domínios oficiais (cerca de 65, em duas rodadas); a leitura direta de páginas foi bloqueada para `csrc.nist.gov` e `owasp.org` pela *allowlist* de rede da sessão, de modo que a confirmação se apoiou em títulos e URLs de domínio oficial.
- **Verificação independente pelo agente principal** (busca em domínio oficial, 2026-12-11): OWASP Top 10 for LLM Applications 2026 (vigente) e Top 10 for Agentic Applications 2026; divisão da tática *Defense Evasion* em *Stealth* (TA0005) e *Defense Impairment* (TA0112) no ATT&CK v19; revogação da BOD 22-01 pela BOD 26-04.
- **Divergências incorporadas aos módulos:** ATT&CK v20; NIST SP 800-88 Rev. 2; SLSA v1.2; CycloneDX 1.7 (ECMA-424 2ª ed.); OWASP Top 10:2025; CSA CCM v4.1; NIST SP 800-53 release 5.2.0; NIST SP 800-228; NIST IR 8547 (final); OWASP MASTG 2.0.0; OWASP Kubernetes Top 10 2025; marcos do EU Cyber Resilience Act; Res. CD/ANPD 15/2024 e 19/2024.
- As entradas complementares (citadas por módulos e criadas na integração) **não foram verificadas** e estão marcadas assim no registro.
- Normas pagas (ISO/IEC, PCI DSS) são citadas por identificador, sem reprodução de texto.

## 6. Testes de aceite do pacote

Estados no vocabulário da FORTRESS; evidência entre parênteses.

| # | Teste de aceite (prompt) | Estado | Evidência e observações |
|---|---|---|---|
| 1 | Todos os arquivos referenciados existem | PASS | Validador: 0 links ou âncoras quebrados em todos os arquivos Markdown (E2) |
| 2 | A árvore de arquivos está documentada | PASS | [Árvore de arquivos](#árvore-de-arquivos) e [README §4](README.md#4-estrutura) (E1) |
| 3 | `SKILL.md` conciso, como ponto de entrada que encaminha aos módulos | PASS | 146 linhas (limite recomendado: 500); descrição com 781 caracteres (limite do padrão: 1024); divulgação progressiva para `core/` e módulos (E2) |
| 4 | Não há instruções contraditórias | PARTIAL | Três revisões independentes, revisão de consistência e remediação eliminaram as contradições **encontradas** (E2). Não há prova de ausência; as correções não tiveram reteste independente |
| 5 | Todos os domínios do escopo foram abordados | PASS | 20 módulos, correspondência 1:1 com a §5 da especificação; tabela de cobertura do escopo universal na [seção 3](#3-conteúdo-entregue) (E2) |
| 6 | Cada requisito relevante tem método de verificação e evidência esperada | PASS | Validador exige, nos 511 requisitos, verificação com classe de ação, evidência, PASS/FAIL, gates e referências (E2) |
| 7 | Fluxo de autorização e controle de mudanças explícito | PASS | [core/autorizacao-mudancas.md](core/autorizacao-mudancas.md), T07, T08, T12, gates G0 e G6, checklists de *preflight* e de mudança em produção (E1) |
| 8 | Distinção entre orientação, inspeção, teste e execução | PASS | Classes ACT-0 a ACT-6 com regra de classe pelo efeito (E1) |
| 9 | Modelo de orquestração multiagente utilizável | PASS | [AGENT_ORCHESTRATION.md](AGENT_ORCHESTRATION.md), T14 e exemplos EX02/EX03; o modelo foi aplicado na própria construção do pacote (E2). Não testado em projeto de terceiros |
| 10 | Instruções de *fallback* sem agentes ou ferramentas | PASS | `SKILL.md` §11 e `AGENT_ORCHESTRATION.md` §13 (E1) |
| 11 | Não há promessas de invulnerabilidade | PASS | Varredura de linguagem absoluta do validador sem ocorrências; nenhuma apontada pelos revisores (E2). A varredura usa padrões, não semântica |
| 12 | Limitações, premissas e itens não verificados declarados | PASS | [Seção 9](#9-limitações-premissas-e-pendências), [DECISOES_PREMISSAS](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/DECISOES_PREMISSAS.md), estados do registro de referências (E1) |

Critério de qualidade por módulo (14 itens do prompt): PASS — o validador confirma as 16 seções obrigatórias, na ordem, nos 20 módulos.

## 7. Testes de qualidade executados

| Teste | Resultado |
|---|---|
| `python3 -I tools/validate_fortress.py --selftest` | `selftest OK` (parser de requisitos, *slugs* de âncora, detecção de campo/gate/classe inválidos, referências cruzadas, linguagem absoluta) |
| `python3 -I tools/validate_fortress.py` (pacote inteiro) | 0 erros e 0 avisos: 511 requisitos em 20 módulos, com os 10 campos completos; 16 seções na ordem em todos os módulos; links e âncoras resolvidos em todos os arquivos Markdown; nenhuma referência a ID inexistente; nenhuma ocorrência de linguagem absoluta; `SKILL.md` dentro dos limites |
| Unicidade de IDs de requisito e referências a IDs inexistentes | Sem duplicatas; nenhuma referência a requisito inexistente em todo o pacote |
| Vinculação de referências | Toda linha da seção 14 dos módulos aponta para um `REF-NNN` existente; nenhuma "pendente" ou "ausente" |
| Coerência de prazos (SLA) com o núcleo | Verificação dirigida por expressão regular nos módulos; divergências encontradas foram tratadas pela remediação (DEC-027) |
| Integridade do pacote | `MANIFEST.sha256` gerado sobre os arquivos da skill (`skills/fortress/`); conferível com `sha256sum -c MANIFEST.sha256` |

O validador verifica estrutura e consistência. Ele não verifica a correção técnica do conteúdo, que depende de revisão especializada.

## 8. Revisão independente e correções

| Revisão | Escopo | Achados | Alto | Resultado |
|---|---|---|---|---|
| REV-A | Núcleo, `SKILL.md`, orquestração, templates, checklists | 51 | 9 | Corrigidos pelo agente principal; 1 parcial (histórico de templates via CHANGELOG) |
| REV-B | M01–M10 | 89 | 4 | Corrigidos por remediação; 1 parcial (RB-080) |
| REV-C | M11–M20 | 84 | 3 | Corrigidos por remediação; 1 parcial (RC-059) |
| REV-D | Consistência do pacote (exemplos, templates, terminologia) | 54 | 10 | 43 corrigidos pelo revisor; 11 relatados e corrigidos pelo agente principal |
| Agentes de templates e exemplos | Núcleo (uso prático) | 14 | — | 13 corrigidos, 1 aceito |

Triagem completa e decisões: [build/ACHADOS_REVISAO.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/ACHADOS_REVISAO.md). Nenhum achado Crítico foi encontrado; os 16 Altos das revisões A–C e os 10 da revisão D foram corrigidos. As correções não passaram por reteste independente (pendência 1 da seção 9).

## 9. Limitações, premissas e pendências

**Limitações**
1. **Sem piloto em projeto real.** A skill não foi aplicada a um sistema real; a eficácia prática das instruções não foi medida.
2. **Correções sem reteste independente.** As remediações foram feitas por subagentes e triadas pelo agente principal; não houve segunda rodada de revisão defensiva sobre o texto corrigido.
3. **Revisão por amostragem em parte das seções.** Os revisores leram integralmente as seções 4–6, 9–11 e 13 dos módulos e amostraram as demais.
4. **Referências parcialmente verificadas.** Ver [seção 5](#5-referências-consultadas); prazos da BOD 26-04, marcos do *Digital Omnibus* do EU AI Act, artigos do CRA e prazos da ANPD não foram lidos no texto oficial.
5. **Escopo exclui o jurídico (DEC-038).** A skill não trata de leis, conformidade legal, direitos de titulares, prazos ou notificações legais, nem de contratos; o agente responde "fora do escopo da skill". Os controles técnicos de proteção de dados (minimização, criptografia, retenção e exclusão técnica, mascaramento) permanecem.
6. **Limiares numéricos operacionais** (rotação, janelas, frequências, tempos) são valores de referência escolhidos pelos autores e ajustáveis por política; não são exigências normativas, salvo quando a referência indicar.
7. **Ferramentas citadas não foram executadas** nem tiveram disponibilidade ou comportamento confirmados (ex.: opções de linha de comando).
8. **Ativação depende do carregamento da skill**: mitigado pelas regras sempre ativas do README §7.
9. **Mapeamento para normas é indicativo**: não equivale a conformidade nem certificação.
10. **Idioma:** apenas português do Brasil.

**Premissas** (detalhe em [build/DECISOES_PREMISSAS.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/main/docs/build/DECISOES_PREMISSAS.md)): público principal são agentes de codificação e equipes que os supervisionam; exemplos regulatórios priorizam o Brasil; nenhum sistema real foi testado na construção; datas de referência entre 2026-12-05 e 2026-12-11.

**Pendências para a versão 1.0.0**
1. Reteste independente das correções das revisões A, B e C **e da remoção do conteúdo jurídico (DEC-038)**, que foi feita depois das revisões e verificada apenas pelo validador e por varredura de termos.
2. Piloto em ao menos um projeto real por perfil (P1, P2, P3) e incorporação das lições.
3. Verificação das referências marcadas NÃO_VERIFICADO e PARCIAL, com acesso aos hosts oficiais.
4. Lacunas de cobertura de ameaças COV-5 (não repúdio de *logs*), COV-8 (LINDDUN *detectability*/*non-repudiation*) e COV-10 (identidade/atestação de agentes de IA) — ver [matrices/cobertura-ameacas.md](matrices/cobertura-ameacas.md).
5. Revisão da proporcionalidade em P1 apontada pela matriz de cobertura (*egress*, segmentação leste-oeste, *insider* malicioso).
6. Prefixo de achados de revisão distinto do prefixo de *rollback* (`RB-`).
7. Histórico de alterações por template.

## 10. Caminho do pacote final

| Item | Caminho |
|---|---|
| Diretório da skill no repositório | `skills/fortress/` (o que é instalado) |
| Registros da construção | `docs/build/` (fora da skill; não necessários em *runtime*) |
| Repositório | `https://github.com/JustAVibeCodingAddict/Fortress`, ramo `main` |
| Pacote pronto para instalar | `fortress.zip` anexado à *release* do GitHub (contém a pasta `fortress/` com o `SKILL.md`) |
| Manifesto de integridade | `MANIFEST.sha256` (arquivos da skill) |

Instalação: ver [README §2](README.md#2-instalação).
