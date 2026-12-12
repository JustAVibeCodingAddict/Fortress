# Mapeamento indicativo de normas por módulo

| Campo | Valor |
|---|---|
| ID | MAP-NORMAS |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Chief Security Architect (agente principal) |
| Autor | Subagente Standards & References Researcher (TASK-021) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Correspondência indicativa, no nível de módulo, entre os módulos M01–M20 e os principais frameworks técnicos de segurança |
| Dependências | [../references/REFERENCIAS.md](../references/REFERENCIAS.md); [../core/padrao-modulos.md](../core/padrao-modulos.md) |

> **Aviso.** Este mapeamento é **indicativo** e opera **no nível de módulo**. Não é certificação, não demonstra conformidade e não estabelece equivalência entre controles de frameworks diferentes. Atender a um módulo da FORTRESS não significa atender aos controles listados ao lado dele. A correspondência fina entre requisito e controle está no campo `Referências` de cada requisito e na matriz de rastreabilidade gerada pelo validador (`matrices/rastreabilidade.md`). Conteúdo jurídico e de conformidade legal está fora do escopo da skill.

## Sumário
1. [Como ler](#1-como-ler)
2. [Tabela principal M01–M20](#2-tabela-principal-m01m20)
3. [Cobertura por função do NIST CSF 2.0](#3-cobertura-por-função-do-nist-csf-20)
4. [Cobertura dos demais frameworks e lacunas](#4-cobertura-dos-demais-frameworks-e-lacunas)
5. [Versões usadas](#5-versões-usadas)
6. [Histórico de alterações](#6-histórico-de-alterações)

## 1. Como ler

- **Versões.** Cada coluna usa a versão registrada em [../references/REFERENCIAS.md](../references/REFERENCIAS.md) (resumo na seção 5). As listas de identificadores estão na seção 5 daquele registro.
- **CSF 2.0:** categorias (ex.: `PR.AA`); subcategorias aparecem só quando esclarecem algo.
- **SSDF:** práticas do SP 800-218 v1.1. O SSDF tem dono DSO (M12), conforme o mapa de fronteiras; os demais módulos aplicam práticas específicas.
- **ASVS 5.0.0:** capítulos `V1`–`V17`. `—` indica módulo sem relação direta com aplicação.
- **CIS Controls v8.1:** número do controle (1–18).
- **ISO/IEC 27001:2022, Anexo A:** apenas números de controle, sem texto da norma.
- **CSA CCM v4.1:** códigos de domínio. Para IA, usa-se também o CSA AICM, cuja versão não foi confirmada.
- **ATT&CK v20 e ATLAS:** táticas relevantes. Na v20, a antiga Defense Evasion corresponde a Stealth e Defense Impairment.

## 2. Tabela principal M01–M20

| Módulo | NIST CSF 2.0 (categorias) | NIST SSDF (práticas) | OWASP ASVS 5.0 (capítulos) | CIS Controls v8.1 | ISO/IEC 27001:2022 Anexo A | CSA CCM v4.1 (domínios) | MITRE ATT&CK v20 / ATLAS (táticas relevantes) |
|---|---|---|---|---|---|---|---|
| [M01 — GOV](../modules/M01-governanca-risco-politicas.md) | GV.OC, GV.RM, GV.RR, GV.PO, GV.OV, GV.SC (programa); ID.AM (processo de inventário); ID.RA (método); ID.IM; PR.AT | PO.1, PO.2, RV.1 (VDP) | — | 1, 2 (processo de inventário); 14; salvaguardas da função Govern | 5.1, 5.2, 5.4, 5.5, 5.6, 5.8, 5.9, 5.10, 5.11, 5.31, 5.35, 5.36, 5.37, 6.2, 6.3, 6.4 (+ cláusulas 4–10) | GRC, A&A, HRS | — (insumo indireto: priorização de risco por TTPs) |
| [M02 — TMA](../modules/M02-modelagem-ameacas-arquitetura.md) | ID.RA; ID.AM (fluxos de dados); PR.IR; GV.OC | PO.1, PW.1, PW.2 | V15; requisitos de projeto de V2 e V8 | 12, 16 (inclui modelagem de ameaças) | 5.8, 8.26, 8.27 | AIS, IVS, GRC | Todas as táticas como insumo de cenários; ATLAS para componentes de IA |
| [M03 — IAM](../modules/M03-identidade-autenticacao-autorizacao.md) | PR.AA | PW.1, PW.5 (indireto) | V6, V7, V8, V9, V10 | 5, 6 | 5.15, 5.16, 5.17, 5.18, 8.3, 8.5 | IAM | Initial Access, Persistence, Privilege Escalation, Credential Access |
| [M04 — PAM](../modules/M04-pam-sod-insider-risk.md) | PR.AA; GV.RR; DE.CM (atividade de pessoal) | PO.5, PS.1 (acesso privilegiado a ambientes de desenvolvimento) | V8 (funções administrativas) | 5, 6 | 5.3, 6.1, 6.4, 6.5, 6.6, 8.2, 8.18 | IAM, HRS | Privilege Escalation, Credential Access, Persistence, Defense Impairment, Collection, Exfiltration (insider) |
| [M05 — APP](../modules/M05-aplicacoes-logica-negocio.md) | PR.PS; ID.RA; PR.DS | PW.1, PW.4, PW.5, PW.6, PW.7, PW.8, PW.9 | V1, V2, V3, V5, V15, V16 (tratamento de erros), V17 | 16 | 8.25, 8.26, 8.28 | AIS | Initial Access, Execution, Privilege Escalation, Collection, Impact |
| [M06 — API](../modules/M06-apis-integracoes.md) | ID.AM (inventário de APIs); PR.AA; PR.DS; PR.PS; DE.CM | PW.1, PW.5, PW.8 | V2, V4, V8, V9, V10 | 13, 16 | 5.15, 8.3, 8.26, 8.28 | AIS, IAM, IPY | Initial Access, Credential Access, Collection, Exfiltration, Impact |
| [M07 — DAT](../modules/M07-dados-criptografia-chaves-segredos.md) | PR.DS; ID.AM (inventário de dados) | PO.5, PS.1 (segredos e chaves no ciclo de desenvolvimento) | V11, V12 (política), V13 (segredos), V14 | 3 | 5.12, 5.13, 5.14, 7.10, 8.10, 8.11, 8.12, 8.24 | CEK, DSP | Credential Access, Collection, Exfiltration, Impact |
| [M08 — DBS](../modules/M08-bancos-caches-filas-armazenamento.md) | PR.DS; PR.PS; PR.AA | PW.9 | V13, V14 | 3, 4, 6 | 5.15, 8.3, 8.9 | DSP, IVS | Discovery, Collection, Exfiltration, Impact |
| [M09 — SYS](../modules/M09-sistemas-operacionais-endpoints.md) | PR.PS; ID.AM; ID.RA; DE.CM | — | — | 1, 2, 4, 7, 9 (navegadores), 10 | 6.7, 8.1, 8.7, 8.8, 8.9, 8.17, 8.19 | UEM, TVM, IVS | Execution, Persistence, Privilege Escalation, Stealth, Defense Impairment, Credential Access |
| [M10 — NET](../modules/M10-redes-dns-tls-segmentacao.md) | PR.IR; PR.DS (em trânsito); DE.CM; ID.AM (superfície externa e fluxos) | — | V12; V3 (HSTS) | 9 (e-mail), 12, 13 | 5.14, 8.20, 8.21, 8.22, 8.23 | IVS, CEK (certificados e TLS) | Reconnaissance, Initial Access, Lateral Movement, Command and Control, Exfiltration, Impact |
| [M11 — CLD](../modules/M11-cloud-containers-kubernetes-iac.md) | PR.PS; PR.IR; PR.AA; ID.AM; DE.CM | PO.3, PO.5, PW.9 | V13 (configuração de implantação) | 4, 5, 6, 12 (+ CIS Benchmarks de nuvem e Kubernetes) | 5.23, 8.9, 8.20, 8.22 | IVS, IAM, CCC, LOG, DSP | Initial Access, Privilege Escalation, Credential Access, Discovery, Lateral Movement, Impact (plataformas cloud e containers) |
| [M12 — DSO](../modules/M12-devsecops-cicd-repositorios.md) | PR.PS; PR.AA; PR.DS | PO.3, PO.4, PO.5, PS.1, PS.2, PS.3, PW.6, PW.7, RV.3 (dono do SSDF) | V15 (indireto) | 4, 6, 16 | 8.4, 8.25, 8.31, 8.32 | AIS, CCC | Initial Access (comprometimento da cadeia de suprimentos), Execution, Persistence, Credential Access |
| [M13 — SCM](../modules/M13-cadeia-suprimentos-dependencias.md) | GV.SC; ID.AM (SBOM); ID.RA | PW.4, PS.2, PS.3, RV.1, RV.2 | V15 (componentes de terceiros) | 2, 7, 16 | 5.19, 5.21, 5.32 (licenças de componentes), 8.8, 8.30 | STA, TVM | Resource Development, Initial Access (Supply Chain Compromise), Execution |
| [M14 — DET](../modules/M14-logging-deteccao-resposta.md) | DE.CM; DE.AE; RS.MA; RS.AN; RS.CO; RS.MI; PR.PS (geração de logs); ID.IM (lições aprendidas) | — | V16 (logging) | 8, 13, 17 | 5.7, 5.24, 5.25, 5.26, 5.27, 5.28, 6.8, 8.15, 8.16 | LOG, SEF | Todas as 15 táticas Enterprise (engenharia de detecção); ATLAS para sistemas de IA |
| [M15 — RES](../modules/M15-backup-continuidade-resiliencia.md) | RC.RP; RC.CO; PR.DS (backups); PR.IR; GV.OC (dependências e BIA) | — | — | 11 | 5.29, 5.30, 8.6, 8.13, 8.14 | BCR | Impact (criptografia de dados para impacto, inibição de recuperação, destruição de dados) |
| [M16 — PRV](../modules/M16-privacidade-protecao-dados.md) | GV.OC; ID.AM (dados pessoais); PR.DS; RS.CO (+ NIST Privacy Framework) | PO.1 (requisitos de privacidade) | V14 | 3 | 5.31, 5.33, 5.34, 8.10, 8.11 | DSP | — (ameaças de privacidade modeladas com LINDDUN) |
| [M17 — TPR](../modules/M17-terceiros-fornecedores.md) | GV.SC; ID.AM (serviços de fornecedores) | PO.1 (requisitos comunicados a terceiros) | — | 15 | 5.19, 5.20, 5.21, 5.22, 5.23, 6.6 | STA | Initial Access (Trusted Relationship, Supply Chain Compromise) |
| [M18 — AIS](../modules/M18-ia-llm-agentes.md) | GV.RM; GV.PO; ID.RA; PR.AA; PR.DS; PR.PS; DE.CM (+ NIST AI RMF: Govern, Map, Measure, Manage) | Práticas do SP 800-218A (perfil de IA generativa do SSDF v1.1) | V1, V2, V4, V8, V14 (aplicáveis a aplicações LLM; o ASVS 5.0 não tem capítulo de IA) | 3, 6, 16 | 5.12, 5.15, 8.25, 8.26, 8.28 (+ ISO/IEC 42001) | CSA AICM (todos os domínios); CCM: AIS, DSP, IAM | ATLAS (citar a release AAAA.MM consultada); ATT&CK v20: técnicas de prompt injection e exfiltração via IA |
| [M19 — PHY](../modules/M19-seguranca-fisica.md) | PR.AA (acesso físico, PR.AA-06); PR.IR (ameaças ambientais, PR.IR-02); DE.CM (ambiente físico, DE.CM-02) | — | — | — (sem controle dedicado; o 1 cobre o inventário de ativos físicos) | 7.1–7.14 | DCS | Initial Access (Hardware Additions; Replication Through Removable Media) |
| [M20 — TST](../modules/M20-testes-validacao-auditoria.md) | ID.RA; ID.IM; GV.OV | PW.7, PW.8, RV.1, RV.2 | V1–V17 (como critérios de verificação) | 7, 16, 18 | 5.35, 8.8, 8.29, 8.33, 8.34 | A&A, TVM | Emulação de adversário por táticas (exige T12); ATLAS para red teaming de IA |

## 3. Cobertura por função do NIST CSF 2.0

| Função | Categoria | Módulo dono principal | Módulos que contribuem | Observação ou lacuna |
|---|---|---|---|---|
| GV — Govern | GV.OC | M01 | M02, M15 (BIA), M16 (requisitos legais) | Coberta |
| GV — Govern | GV.RM | M01 | M18 (risco de IA) | Coberta. O método de pontuação está em `core/risco-excecoes.md` |
| GV — Govern | GV.RR | M01 | M04 (segregação de funções) | Coberta |
| GV — Govern | GV.PO | M01 | M18 (políticas de IA) | Coberta |
| GV — Govern | GV.OV | M01 | M20 (auditoria independente) | Coberta |
| GV — Govern | GV.SC | M17 | M13, M01 | Coberta |
| ID — Identify | ID.AM | M01 (processo) | M06 (APIs), M07 (dados), M09, M10 (superfície externa), M11, M13 (SBOM), M16, M17 (fornecedores) | Coberta, mas distribuída: M01 define o processo e cada domínio mantém o seu inventário. Verificar consistência na integração |
| ID — Identify | ID.RA | M01 (método organizacional) | M02, M05, M09, M13, M18, M20 | Coberta |
| ID — Identify | ID.IM | M01 | M14 (lições aprendidas), M20 (testes e exercícios) | Coberta |
| PR — Protect | PR.AA | M03 | M04, M06, M11, M19 (acesso físico) | Coberta |
| PR — Protect | PR.AT | M01 | M04 (funções privilegiadas) | Coberta só por M01, sem módulo dedicado (aceito pelo contrato). Revisores devem confirmar a profundidade em M01 |
| PR — Protect | PR.DS | M07 | M08, M10 (em trânsito), M15 (backups), M16 | Coberta |
| PR — Protect | PR.PS | M09 | M05, M11, M12, M14 (geração de logs) | Coberta |
| PR — Protect | PR.IR | M10 | M11, M15, M19 (ameaças ambientais) | Coberta |
| DE — Detect | DE.CM | M14 | M04 (atividade de pessoal), M09, M10, M11, M19 (ambiente físico) | Coberta |
| DE — Detect | DE.AE | M14 | — | Dono único, sem redundância |
| RS — Respond | RS.MA | M14 | M15 | Coberta |
| RS — Respond | RS.AN | M14 | — | Dono único |
| RS — Respond | RS.CO | M14 | M16 (notificação de incidentes de privacidade) | Coberta |
| RS — Respond | RS.MI | M14 | — | Dono único |
| RC — Recover | RC.RP | M15 | M14 | Coberta |
| RC — Recover | RC.CO | M15 | M14 | Coberta |

**Resultado:** as 22 categorias do CSF 2.0 têm módulo dono. Não há lacuna no nível de categoria. Há pontos de concentração: DE.AE e RS.* dependem só de M14, RC.* de M15 e PR.AT de M01. A cobertura de subcategorias não foi avaliada aqui; a avaliação fina fica para a integração, na matriz de rastreabilidade.

## 4. Cobertura dos demais frameworks e lacunas

Verificação feita sobre a tabela da seção 2: cada item abaixo aparece em pelo menos um módulo.

| Framework | Itens | Cobertura | Observações |
|---|---|---|---|
| NIST SSDF v1.1 | 19 práticas (PO.1–PO.5, PS.1–PS.3, PW.1, PW.2, PW.4–PW.9, RV.1–RV.3) | 19/19 | PW.2 só em M02. RV.3 (análise de causa raiz) atribuída a M12, dono do SSDF, com contribuição de M20 (reteste) |
| CIS Controls v8.1 | 18 controles | 18/18 | Controle 14 (conscientização) só em M01. Controle 10 (malware) só em M09 |
| ISO/IEC 27001:2022, Anexo A | 93 controles | 93/93 | Atribuições menos óbvias: 5.11 a M01, 5.32 a M13 (licenças), 6.7 a M09 (trabalho remoto) e 8.6 a M15 (capacidade). Revisar na integração |
| CSA CCM v4.1 | 17 domínios | 17/17 | IPY só em M06; DCS só em M19 |
| OWASP ASVS 5.0.0 | 17 capítulos | 17/17 | V17 (WebRTC) só em M05, além de M20, que usa todos os capítulos como critério de verificação |
| MITRE ATT&CK v20 Enterprise | 15 táticas | 15/15 | M14 cobre todas para engenharia de detecção |

**Lacunas e limites conhecidos:**
1. **Privacidade e IA além do CSF.** O CSF 2.0 não cobre privacidade nem IA em profundidade. Use o NIST Privacy Framework 1.0 (M16) e o NIST AI RMF 1.0 com o AI 600-1 (M18).
2. **ATLAS.** Os nomes das táticas não foram listados por causa da cadência mensal de releases; cite a release consultada.
3. **AICM.** A versão não foi confirmada (v1.1, com datas divergentes). O mapeamento cita o AICM sem fixar a versão.
4. **ASVS.** Para M09, M10 (exceto TLS e HSTS), M15, M17 e M19 a relação com o ASVS é inexistente ou indireta. Não é lacuna: esses domínios não são de aplicação.

## 5. Versões usadas

| Framework | Versão | Registro |
|---|---|---|
| NIST CSF | 2.0 (CSWP 29) | REF-001 |
| NIST SSDF | SP 800-218 v1.1; SP 800-218A para IA | REF-002, REF-004 |
| OWASP ASVS | 5.0.0 | REF-031 |
| CIS Controls | v8.1 | REF-046 |
| ISO/IEC 27001 | 2022 + Amd 1:2024 (Anexo A) | REF-052 |
| CSA CCM / AICM | CCM v4.1; AICM (versão a confirmar) | REF-056, REF-057 |
| MITRE ATT&CK / ATLAS | ATT&CK v20; ATLAS release mensal (v2026.11 localizada) | REF-048, REF-049 |
| NIST AI RMF / Privacy Framework | AI RMF 1.0 + AI 600-1; Privacy Framework 1.0 | REF-023, REF-024, REF-027 |

## 6. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Standards & References Researcher (TASK-021) | Versão inicial |
