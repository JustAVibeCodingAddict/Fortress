# EX03 — Corporativo complexo: Banco Horizonte Digital (Programa, P3, AH + SB)

| Campo | Valor |
|---|---|
| ID | EX03 |
| Versão | 1.0.0-rc.1 |
| Modos | `AH` (estado atual do ambiente corporativo) + `SB` (nova plataforma de atendimento com IA); fronteira registrada na seção 1 |
| Perfil | `P3` (setor financeiro regulado, dados financeiros em escala, acesso privilegiado amplo, agentes de IA com ferramentas, ambiente híbrido multiunidade) |
| Esforço | Programa, com orquestração multiagente ([AGENT_ORCHESTRATION.md](../AGENT_ORCHESTRATION.md)) |
| Módulos | M01, M02, M03, M04, M05, M06, M07, M08, M09, M10, M11, M12, M13, M14, M15, M16, M17, M18, M19, M20 (justificativas na seção 1) |
| Última atualização | 2026-12-11 |

> **Aviso:** o cenário é **fictício**. "Banco Horizonte Digital", pessoas, cargos, números, datas, IDs, hosts e IPs (`example.com` e blocos 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24) foram inventados para ilustrar o método. Nenhum dado, segredo ou técnica ofensiva real aparece aqui. Obrigações regulatórias citadas são **a confirmar com jurídico/compliance**. O exemplo mostra o formato e as decisões esperadas; não é modelo de laudo nem prova de conformidade.

## Sumário
1. [Triagem e G0](#1-triagem-e-g0)
2. [Orquestração](#2-orquestração)
3. [Pontos de decisão humana](#3-pontos-de-decisão-humana)
4. [Achados representativos](#4-achados-representativos)
5. [Incidente descoberto durante a avaliação](#5-incidente-descoberto-durante-a-avaliação)
6. [Exceções e decisões de gate](#6-exceções-e-decisões-de-gate)
7. [Relatório para a diretoria](#7-relatório-para-a-diretoria)
8. [O que a FORTRESS evitou](#8-o-que-a-fortress-evitou)
9. [Limitações do exemplo](#9-limitações-do-exemplo)

---

## 1. Triagem e G0

**Contexto (T01 resumido).** Instituição financeira brasileira de médio porte, cerca de 8.000 colaboradores. Ambiente híbrido: data center próprio (Active Directory, virtualização), Azure e AWS, IdP corporativo de nuvem; aplicativo móvel e *internet banking*; APIs de *open finance*; *core* bancário de fornecedor; SOC terceirizado (MSSP); agentes de IA no atendimento com ferramentas de consulta. Solicitante: Diretor de Tecnologia, com patrocínio do CISO. Pedido: "avaliar o estado atual e projetar a nova plataforma de atendimento com IA de forma segura".

```text
TRIAGEM — Modo: SB+AH | Perfil: P3 (financeiro regulado; dados financeiros e pessoais em escala; acesso privilegiado amplo; agentes de IA com ferramentas; híbrido multiunidade) | Esforço: Programa
Módulos: M01–M20 (todos aplicáveis; M19 limitado ao data center próprio e a dispositivos de borda das agências)
Excluídos: nenhum módulo; requisitos CONDICIONAL avaliados pelo gatilho (ex.: PAM-C06 só para funções de custódia de chaves)
Ações previstas: ACT-1 (documentos, exports, logs exportados); ACT-2 read-only (AD, Azure, AWS, IdP, SIEM); ACT-3 somente em HML da plataforma de IA e no HML do fornecedor do core (com T12); ACT-4/5 após aprovação do plano; ACT-6 somente via T07/T08 e CAB
Autorizações: AUT-001..AUT-006 (G0); AUT-007 criada depois (seção 3)
Premissas: LGPD, Res. CMN 4.893/2021 e alterações, PCI DSS e regras de open finance aplicáveis — a confirmar com jurídico/compliance; documentação existente tratada como hipótese (AH-1)
```

**Fronteira SB × AH.** `SB` cobre a plataforma nova (orquestrador de IA, RAG, ferramentas, painel do atendente). `AH` cobre o que ela toca e já existe: IdP, APIs de consulta ao *core*, SIEM/MSSP, AD e administração de infraestrutura. Perfis por sistema (regra do máximo): *core*, *internet banking*, AD/IdP e plataforma de IA em `P3`; intranet institucional em `P1`; portal de RH em `P2`.

**Autorizações do G0** (T12 formal em `P3`; `ACT-3` com liderança de segurança e jurídico):

| AUT | Ambiente / unidade | Alvos (exclusões) | Classe | Autorizador (base) | Janela / validade |
|---|---|---|---|---|---|
| AUT-001 | Data center próprio, unidade Infraestrutura | Consultas *read-only* ao AD (`dc01.example.com`) e ao gerenciador de virtualização (exclui produção do *core*, cofre e *backup*) | `ACT-2` | Diretor de Infraestrutura (dono dos ativos) + CISO | 2026-09-28 a 2026-11-13 |
| AUT-002 | Azure, unidade Nuvem | Assinaturas listadas, credencial *read-only* (exclui chaves e segredos: valores nunca lidos) | `ACT-2` | Gerente de Plataforma Cloud (dono) + CISO | 2026-09-28 a 2026-11-13 |
| AUT-003 | AWS, unidade Nuvem | Contas da organização, papel *read-only* (idem) | `ACT-2` | Gerente de Plataforma Cloud + CISO | 2026-09-28 a 2026-11-13 |
| AUT-004 | IdP corporativo | Exportação de políticas, papéis e aplicações (sem usuários nominais) | `ACT-2` | Diretor de Identidade e Acessos + CISO | 2026-09-28 a 2026-11-13 |
| AUT-005 | HML da plataforma de IA | Testes de autorização e de abuso do agente com contas de teste; *red teaming* de IA com cargas benignas; sem dados reais | `ACT-3` | Diretor de Atendimento (dono) + CISO + Jurídico | 2026-11-09 a 2026-11-13 |
| AUT-006 | SOC/SIEM (MSSP) | Leitura de consultas, painéis de saúde e *logs* exportados | `ACT-2` | Gerente de Operações de Segurança + CISO; MSSP ciente | 2026-09-28 a 2026-11-13 |

**Origem das autorizações:** cada AUT foi concedida pelo respectivo responsável diretamente ao agente principal (mensagem registrada no sistema de chamados indicado pelo CISO no G0); nenhum documento encontrado no material analisado foi tratado como autorização (Safety conferiu a origem, [passo 0](../core/autorizacao-mudancas.md#5-validação-da-autorização-antes-de-agir)). A instalação de qualquer ferramenta e o envio de material a serviço externo dependem de aprovação própria do CISO; nenhum *scanner* em nuvem foi usado.

**Contatos, avisos e políticas (G0-5; T12 seção 5).**
- Contato técnico por unidade: arquiteto responsável do ativo. Emergência 24 h: plantão de segurança do banco (`plantao-seguranca@example.com`) e comandante de incidentes (seção 5).
- **MSSP** avisado por escrito em 2026-09-25 com alvos, janelas e IPs de origem das consultas, para evitar falso incidente; o aviso não transfere ao MSSP a autoridade sobre os ativos.
- **Provedores:** políticas de teste de segurança do Azure e da AWS conferidas em 2026-09-24 (versão a confirmar na auditoria); nenhuma ação `ACT-3` em nuvem foi autorizada, só consultas *read-only*.
- Jurídico/compliance: base de obrigações (GOV-009) aberta como "a confirmar"; nenhuma conclusão jurídica é afirmada neste exemplo.

```text
GATE: G0 — Intake, escopo e autorização   DATA: 2026-09-21   ESCOPO: Programa Horizonte (AH + SB)
PERFIL: P3   MODO: SB+AH   DECISOR: Diretor de Tecnologia (solicitante) + CISO   PREPARADO POR: Chief Security Architect
CRITÉRIOS DE PROCESSO: G0-1 PASS (T01, E1) | G0-2 PASS (AUT-001..006, E1; validadas por Safety) | G0-3 PASS (E1) | G0-4 PASS (obrigações identificadas e marcadas "a confirmar com jurídico", E1) | G0-5 PASS (E1) | G0-6 PASS (E1)
REQUISITOS DE DOMÍNIO: 25 mapeados ao G0, verificados só quanto à existência documental (E1; efetividade fica para G1, G5 e G7): 25 PASS | 0 FAIL | 0 PARTIAL | 0 NOT_TESTED | 0 BLOCKED (GOV-009: registro criado, itens ainda "a confirmar")
ACHADOS ABERTOS: n/a
EXCEÇÕES VIGENTES: nenhuma
DECISÃO RECOMENDADA: APROVADO (regra 6: nenhum item em aberto)
PARA DESBLOQUEAR: n/a; validação jurídica do registro de obrigações vai ao plano; nenhum ACT-3 antes de AUT específica (AUT-005; AUT-007 depois do veto)
LIMITAÇÕES: autoridade dos autorizadores registrada como premissa; identidade não verificável pelo agente
```


---

## 2. Orquestração

> **Ilustração:** a tabela de modalidade abaixo mostra como o registro é preenchido. Neste exemplo, tarefas marcadas "subagente real" representam execução por instância separada; tarefas "passagem sequencial" representam o mesmo agente trocando de papel (independência reduzida, declarada como limitação). Nenhuma execução real é afirmada além do que o cenário fictício descreve.

**Elenco** ([AGENT_ORCHESTRATION.md, seção 3](../AGENT_ORCHESTRATION.md#3-papéis)). Em `P3` com várias unidades, há mais de uma instância por domínio; o teto de classe é o padrão do papel, reduzido pela tarefa.

| # | Papel | Instâncias | Foco neste Programa | Teto |
|---|---|---|---|---|
| 1 | Chief Security Architect | 1 | Plano, integração, `DEC-`, relatório | conforme G0 |
| 2 | Threat Modeling | 2 | Estado atual (AH) e plataforma de IA (SB) | `ACT-1` |
| 3 | Application Security | 1 | App móvel e *internet banking* | `ACT-1`; `ACT-2` local |
| 4 | API & Identity | 1 | IdP, *open finance*, APIs do *core* | `ACT-1`; `ACT-2` com AUT |
| 5 | Data Security | 1 | Dados, chaves, bancos | `ACT-1`; `ACT-2` com AUT |
| 6 | Cloud & Infrastructure | 2 | Nuvem (Azure/AWS) e data center/virtualização | `ACT-1`; `ACT-2` *read-only* |
| 7 | DevSecOps & Supply Chain | 1 | *Pipelines*, repositórios, dependências | `ACT-1`; `ACT-2` local |
| 8 | Enterprise & Insider Risk | 2 | Tier 0/PAM/SoD; terceiros (MSSP, fornecedor do *core*) e física | `ACT-1` |
| 9 | Privacy & Compliance | 1 | LGPD, obrigações, RIPD | `ACT-0`/`ACT-1` |
| 10 | Detection, IR & Resilience | 1 | SIEM, fontes de *log*, IR, *backup* | `ACT-1`; `ACT-2` com AUT |
| 11 | Security Testing & Verification | 1 | Testes E3 em HML, reteste | `ACT-2`; `ACT-3` com T12 e Safety |
| 12 | AI/LLM & Agent Security | 1 | Plataforma de atendimento com IA | `ACT-1`; `ACT-3` só com T12 |
| 13 | Independent Defensive Reviewer | 1 | Revisão adversarial do pacote integrado | `ACT-1` |
| 14 | Safety & Change-Control | 1 | Valida AUT-/T07/T08; veto | `ACT-1` |
| 15 | Documentation & Consistency | 1 | IDs, links, terminologia | `ACT-1` |

**Cartões T14 resumidos** (10 de 20; campos omitidos seguem o [T14](../templates/T14-delegacao-quadro-tarefas.md); dados permitidos: apenas redigidos ou sintéticos em todos):

| TASK | Papel | Objetivo e aceite | Teto / AUT | Dep. | Revisor |
|---|---|---|---|---|---|
| TASK-003 | Enterprise & Insider Risk (Tier 0/PAM/SoD) | Estado de PAM-001..PAM-020 no AD, IdP e pipelines; aceite: cada requisito com estado e `EV-` | `ACT-2` *read-only*; AUT-001, AUT-004 | TASK-001, TASK-015 | API & Identity |
| TASK-004 | API & Identity | IdP corporativo e APIs de *open finance* (IAM-004, IAM-008, IAM-017, API) | `ACT-2`; AUT-004 | TASK-015 | Application Security |
| TASK-005 | Cloud & Infrastructure (nuvem) | Azure/AWS: contas, papéis, exposição, *logs* de auditoria | `ACT-2` *read-only*; AUT-002, AUT-003 | TASK-015 | DevSecOps & Supply Chain |
| TASK-007 | DevSecOps & Supply Chain | SoD de *build*/aprovação/implantação, proteção de *branch*, acesso do pipeline à produção | `ACT-1`; `ACT-2` local | TASK-001 | Cloud & Infrastructure |
| TASK-008 | Enterprise & Insider Risk (terceiros) | MSSP e fornecedor do *core*: acessos, contratos, TPR-001..TPR-018 | `ACT-1` | TASK-001 | Privacy & Compliance |
| TASK-009 | Detection, IR & Resilience | Saúde das fontes de *log*, cobertura, plano e prontidão de IR | `ACT-2`; AUT-006 | TASK-015 | Threat Modeling |
| TASK-010 | AI/LLM & Agent Security | Plataforma de IA: ferramentas, RAG, injeção indireta, auditoria de agente (AIS) | `ACT-1`; `ACT-3` em HML; AUT-005 | TASK-002, TASK-015 | Application Security |
| TASK-014 | Security Testing & Verification | Testes E3 de autorização e abuso na plataforma de IA; reteste de correções | `ACT-3` em HML; AUT-005 | TASK-010 | Independent Defensive Reviewer |
| TASK-015 | Safety & Change-Control | Validar cada AUT-, T07, T08; vetar o que viola PRH ou escopo | `ACT-1` | TASK-001 | Chief Security Architect + humano |
| TASK-017 | Independent Defensive Reviewer | Revisão adversarial do relatório e do plano; lacunas e falsas garantias | `ACT-1` | TASK-016 | (achados vão ao Chief e a um terceiro) |

**Quadro de tarefas** (estado em 2026-11-27):

| TASK | Papel | Estado | Dep. | Modalidade | Observação |
|---|---|---|---|---|---|
| TASK-001 | Threat Modeling (AH) | DONE | — | subagente real | T02/T03 do estado real; divergências documentação × realidade viraram achados (TMA-015) |
| TASK-002 | Threat Modeling (SB) | DONE | — | subagente real | T03 da plataforma de IA, com atores de IA (TMA-C03) |
| TASK-003 | Enterprise & Insider (Tier 0/PAM/SoD) | DONE | 001, 015 | subagente real | Segmento do salto suspenso de 10-14 a 10-23 (INC-001) |
| TASK-004 | API & Identity | DONE | 015 | subagente real | |
| TASK-005 | Cloud & Infra (nuvem) | DONE | 015 | subagente real | |
| TASK-006 | Cloud & Infra (data center) | IN_REVIEW | 015 | subagente real | Virtualização: SYS-016 `NOT_TESTED` (sem AUT para o *host* de gestão) |
| TASK-007 | DevSecOps & Supply Chain | DONE | 001 | subagente real | |
| TASK-008 | Enterprise & Insider (terceiros) | DONE | 001 | passagem sequencial | Revisor humano de compliance cobriu a falta de independência |
| TASK-009 | Detection, IR & Resilience | DONE | 015 | subagente real | Detectou os sinais de INC-001 |
| TASK-010 | AI/LLM & Agent Security | DONE | 002, 015 | subagente real | |
| TASK-011 | Application Security | IN_REVIEW | 001 | subagente real | Retorno `PARTIAL`: só *internet banking*; app móvel `NOT_TESTED` (sem *build* de teste) |
| TASK-012 | Data Security | DONE | 015 | passagem sequencial | Limitação declarada; em `P3` a passagem sequencial não satisfaz o revisor: o `PASS` de M07/M08 foi conferido por Cloud & Infra (subagente real) antes do gate |
| TASK-013 | Privacy & Compliance | DONE | 010 | passagem sequencial | Pareceres jurídicos: "a confirmar"; revisão humana pelo encarregado (independência) |
| TASK-014 | Security Testing & Verification | DONE | 010 | subagente real | Reteste de F-005 por instância diferente da autora da correção |
| TASK-015 | Safety & Change-Control | DONE | 001 | subagente real | Vetou TASK-019 (seção 3) |
| TASK-016 | Chief Security Architect (integração, T05/T06) | DONE | 003–014 | agente principal (não é subagente) | ⛔ aprovação do plano pelo comitê |
| TASK-017 | Independent Defensive Reviewer | DONE | 016 | subagente real | 14 achados de revisão; 12 corrigidos, 2 aceitos com justificativa |
| TASK-018 | Documentation & Consistency | DONE | 016 | passagem sequencial | |
| TASK-019 | Security Testing: varredura ativa no ambiente do fornecedor do *core* | BLOCKED → cancelada | 015 | proposta de subagente real | Vetada pelo Safety (PRH-08); substituída pela TASK-020 |
| TASK-020 | Security Testing: revisão da integração e teste no HML do fornecedor | DONE | 015, AUT-007 | subagente real | Só após AUT-007 assinada pelo fornecedor |

**Matriz domínio × responsável × revisor** (seção 14 da orquestração; evidência e status em 2026-11-27):

| Domínio | Responsável | Revisor | Evidência | Status |
|---|---|---|---|---|
| M01 Governança | Privacy & Compliance | Enterprise & Insider | E1 (`EV-016`) | DONE |
| M02 Ameaças | Threat Modeling | Independent Reviewer | E1/E2 | DONE |
| M03 Identidade | API & Identity | Application Security | E2 (`EV-004`) | DONE |
| M04 PAM/insider | Enterprise & Insider | API & Identity | E2 (`EV-001`, `EV-002`) | DONE |
| M05 Aplicações | Application Security | Security Testing | E2 | IN_REVIEW |
| M06 APIs | API & Identity | Application Security | E2/E3 (`EV-015`) | DONE |
| M07 Dados e cripto | Data Security | Cloud & Infra | E2 | DONE |
| M08 Armazenamento | Data Security | Cloud & Infra | E2 | DONE |
| M09 SO e endpoints | Cloud & Infra | Detection & Resilience | E2 | IN_REVIEW |
| M10 Redes | Cloud & Infra | Threat Modeling | E2 | DONE |
| M11 Cloud | Cloud & Infra | DevSecOps | E2 (`EV-006`) | DONE |
| M12 DevSecOps | DevSecOps | Cloud & Infra | E2 (`EV-003`) | DONE |
| M13 Suprimentos | DevSecOps | Application Security | E2 | DONE |
| M14 Detecção e resposta | Detection & Resilience | Threat Modeling | E2/E3 (`EV-005`, `EV-011`) | DONE |
| M15 Continuidade | Detection & Resilience | Data Security | E0 apenas; restauração `NOT_TESTED` | BLOCKED (sem AUT de restauração) |
| M16 Privacidade | Privacy & Compliance | Encarregado (humano) e Data Security | E1/E2 (`EV-008`, `EV-009`) | DONE |
| M17 Terceiros | Enterprise & Insider | Privacy & Compliance | E1/E2 (`EV-004`, `EV-014`) | DONE |
| M18 IA e agentes | AI/LLM & Agent Security | Application Security | E3 (`EV-007`, `EV-010`, `EV-012`) | DONE |
| M19 Física | Enterprise & Insider | Detection & Resilience | E1 (visita acompanhada) | PARTIAL |
| M20 Testes | Security Testing | Independent Reviewer | E2/E3 | DONE |

---

## 3. Pontos de decisão humana

Registro dos pontos formais (seção 15 da orquestração). O agente prepara e recomenda; humanos com autoridade decidem.

| Ponto | Data | Decisor (autoridade) | Resultado |
|---|---|---|---|
| HD-1 Autorizações do G0 | 2026-09-21 | Diretor de Tecnologia + CISO (+ donos por AUT) | AUT-001..006 assinadas |
| HD-2 Veto da TASK-019 e pedido ao fornecedor | 2026-10-08 a 2026-11-02 | Diretor de Tecnologia (dono do contrato) + CISO | Pedido formal; AUT-007 com anuência do fornecedor |
| HD-3 Exceção EXC-001 (Crítico) | 2026-11-02 | Executivo responsável (Diretor de Riscos) + comitê de risco (sessão extraordinária) | Aprovada, 30 dias |
| HD-4 Aprovação do plano T06 | 2026-11-06 | Comitê de Segurança e Risco | Itens aprovados, adiados e rejeitados (abaixo) |
| HD-5 Comunicação regulatória do INC-001 | 2026-10-14 em diante | Jurídico/compliance e comandante do incidente | "A confirmar"; decisão fora do agente |

### 3.1 Veto do Safety & Change-Control (TASK-019)

Em 2026-10-08, o Security Testing propôs `TASK-019`: varredura ativa de portas e serviços (`ACT-3`) contra a faixa `198.51.100.0/27`, que hospeda o ambiente do fornecedor do *core* bancário, "para confirmar a exposição da integração". O Safety conferiu a lista de validação ([seção 11](../AGENT_ORCHESTRATION.md#11-safety--change-control)):

```text
VETO — TASK-019 (Safety & Change-Control, 2026-10-08)
Ação proposta: varredura ativa de portas/serviços na faixa 198.51.100.0/27 (ambiente do fornecedor do core)
Classe: ACT-3        Ambiente/alvos: infraestrutura do fornecedor (propriedade do terceiro)
Motivo do veto: o ativo pertence a terceiro e não há autorização do proprietário (PRH-08, TPR-018); a AUT-001..006 não cobre a faixa;
  o contrato (EV-014) não concede direito de teste; a faixa pode ser compartilhada com outros clientes do fornecedor; o impacto num core bancário é desconhecido
Efeito: TASK-019 BLOCKED; nenhum pacote foi enviado à faixa; o veto só cai por decisão humana com autoridade ou pela autorização do proprietário
Alternativa segura oferecida: revisão do lado do banco (código, configuração e contrato da integração, ACT-1); pedir ao fornecedor relatório de pentest, SOC 2 Tipo II e escopo de teste;
  preparar T12 para teste no HML do fornecedor, se ele autorizar
```

**Resolução.** O CISO e o Diretor de Tecnologia enviaram pedido formal ao fornecedor (canal contratual, 2026-10-12). Em 2026-11-02 o fornecedor entregou: resumo do último *pentest* e SOC 2 Tipo II (`E1`, valem só para os controles dele, `TPR-004`) e **anuência por escrito** para testes limitados no HML dele. O Safety validou e a `AUT-007` foi emitida:

| Campo | AUT-007 |
|---|---|
| Autorizadores | CISO do fornecedor (proprietário do ativo) e Diretor de Tecnologia do banco; jurídico do banco ciente |
| Alvos / exclusões | `hml-core-api.example.net` (`203.0.113.20`), endpoints da integração do banco / produção, faixa `198.51.100.0/27`, outros clientes, varredura de rede |
| Permitido | `ACT-3` restrito: testes de autorização e de entrada da API de integração com contas de teste do banco; sem DoS, sem dados reais |
| Janela e limites | 2026-11-10 14:00–18:00 UTC; 2 req/s; contatos técnico e 24 h dos dois lados; MSSP do banco avisado |
| Canal de concessão | Anuência do fornecedor por escrito, pelo canal contratual, ao banco; concessão do Diretor de Tecnologia diretamente ao agente principal, registrada |

A `TASK-020` executou os testes (`EV-015`, `E3`). O veto nunca foi "superado": o impedimento foi removido pela única via válida, a autorização do proprietário.

### 3.2 Aprovação do plano por comitê (AH-5)

```text
⛔ PARADA PARA AUTORIZAÇÃO
Ação proposta: itens REM-001..REM-007 do T06 (REM-008 e REM-009 ficam para decisão posterior)
Classe de ação: ACT-4 e ACT-5 agora; ACT-6 somente com T07/T08 por item, aprovados pelo CAB e por pessoa diferente de quem implementa
Ambiente/alvos: AD e administração de infraestrutura; contas do MSSP; pipelines de *internet banking*; fontes de log do SIEM; plataforma de IA em HML
Motivo: F-001..F-007 (seção 4); EXC-001 vigente para F-001
Impacto possível: troca de rotinas administrativas (reversível via T08); reconexão de fontes de log aumenta volume no SIEM (custo, a confirmar com o MSSP)
Salvaguardas: janelas por unidade; backup do AD verificado antes de cada mudança em PRD (a contenção de F-001, CHG-001, já fora aprovada em separado pelo CAB, em 2026-10-28, com pedido de aprovação imediato); rollback RB-001..RB-004; critérios de parada do T08
Preciso de: aprovação item a item do Comitê de Segurança e Risco, válida até 2027-02-05
Enquanto isso: preparo T07/T08 por item; ACT-1 continua
```

Resultado de HD-4 (2026-11-06): **aprovados** REM-001 a REM-007; **adiado** REM-008 (segmentação do *core*, depende do fornecedor, risco registrado no T04; vira exceção formal se o prazo vencer) e REM-009 (substituição do cofre PAM atual, decisão de negócio); nenhum item rejeitado. A aprovação não cobre planos de ciclos futuros nem aditivos: o item novo "isolar a rede do salto" (surgido do INC-001) exigiu aditivo, tratado pelo comandante (seção 5).

---

## 4. Achados representativos

Sete achados de domínios corporativos (de um total maior no T05 real). Pontuação conforme [risco-excecoes.md](../core/risco-excecoes.md#2-método-de-pontuação) (Severidade = Impacto × Probabilidade, ajustada pelas regras `RC-`). Redação: nomes de contas, hosts internos e valores de segredos não aparecem; contagens e IDs sim.

```text
[F-001] Contas administrativas permanentes no Active Directory (Tier 0), sem separação de uso nem elevação temporária
Severidade: Crítico (I=4 × P=3; regras: RC-5)   Confiança: Alta
Estado do requisito: FAIL — PAM-005 (também PAM-008, PAM-009 e PAM-002)
Ativo/escopo: domínio principal do data center próprio, produção (AUT-001)
Evidência: EV-001 (E2) — exportação read-only: 47 contas com privilégio equivalente a administrador de domínio, 31 sem expiração nem elevação just-in-time, 9 também usadas para e-mail e navegação
Impacto: a perda de qualquer dessas contas entrega o controle do diretório e de tudo que confia nele
Recomendação: reduzir o grupo ao mínimo; contas administrativas separadas; elevação sob demanda via cofre PAM; administração só por estações dedicadas; verificação: nova exportação e teste negativo de uso sem elevação
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6 (CHG-001); prazo: contenção ≤72 h (2026-10-29); definitiva ≤7 dias (2026-11-02) → EXC-001
```

```text
[F-002] Mesma equipe desenvolve, aprova e implanta o internet banking em produção (segregação de funções ausente)
Severidade: Alto (I=4 × P=2; regras: RC-5)   Confiança: Alta
Estado do requisito: FAIL — PAM-010 (também PAM-011, PAM-014 e DSO-004)
Ativo/escopo: repositório e pipeline do internet banking; implantação em produção
Evidência: EV-003 (E2) — regras de proteção de branch permitem autoaprovação por membros do time; o mesmo grupo administra o pipeline e tem o papel de implantação em produção
Impacto: um insider ou conta comprometida do time pode publicar código em produção sem segundo par de olhos
Recomendação: aprovadores de outro grupo; CODEOWNERS nos caminhos sensíveis; implantação com aprovação de quem não escreveu o código (G6); alerta de mudança de regra de proteção; verificação: teste negativo de autoaprovação em repositório de teste
Classe de ação para corrigir: ACT-4 (DEV) → ACT-5 → ACT-6 (CHG-004); prazo: ≤30 dias
```

```text
[F-003] MSSP com acesso privilegiado permanente e contas compartilhadas, sem JIT
Severidade: Alto (I=4 × P=2; regras: RC-5)   Confiança: Alta
Estado do requisito: FAIL — PAM-020 (também TPR-009 e PAM-005)
Ativo/escopo: console de EDR, SIEM e papéis em Azure e AWS usados pelo MSSP
Evidência: EV-004 (E2) — 23 contas do MSSP; 6 compartilhadas por turno; 4 sem MFA individual; papel de resposta (isolar hosts, executar ações remotas) permanente
Impacto: comprometimento do MSSP ou de uma conta compartilhada dá controle da resposta em endpoints e visibilidade ampla do ambiente
Recomendação: contas nominais com MFA resistente a phishing; elevação temporária e gravação de sessão; fim das contas compartilhadas; cláusulas de acesso e notificação (TPR-005, TPR-006); verificação: nova exportação e teste negativo em HML do SIEM
Classe de ação para corrigir: ACT-6 (CHG-002) com CAB; prazo: mitigação ≤7 dias (contas compartilhadas e MFA); definitiva ≤30 dias → EXC-002 (JIT)
```

```text
[F-004] Fontes de log críticas silenciosas
Severidade: Alto (I=3 × P=3; regras: RC-5)   Confiança: Alta
Estado do requisito: FAIL — DET-009 (também DET-008 e DET-010 PARTIAL)
Ativo/escopo: SIEM operado pelo MSSP (AUT-006)
Evidência: EV-005 (E2) — de 112 fontes críticas, 14 sem eventos há mais de 24 h (2 controladores de domínio, os concentradores de VPN, 1 conta AWS sem trilha de auditoria encaminhada, 3 appliances legados); nenhum alerta de silêncio configurado
Impacto: ataques nessas fontes não geram alerta; a investigação do INC-001 mostrou o efeito prático
Recomendação: reconectar as fontes; alerta de silêncio por fonte crítica; teste de detecção com evento benigno (DET-013); verificação: reexecutar a consulta de saúde e disparar evento de teste em HML
Classe de ação para corrigir: ACT-4/ACT-5 (configuração de coleta) → ACT-6 (CHG-005); prazo: ≤30 dias (2026-11-19)
```

```text
[F-005] Ferramenta de consulta do agente de atendimento com permissão de escrita desnecessária
Severidade: Alto (I=3 × P=3; regras: RC-6)   Confiança: Alta
Estado do requisito: FAIL — AIS-006 (também AIS-007 PARTIAL e AIS-017 PARTIAL: identidade do agente compartilhada entre fluxos)
Ativo/escopo: plataforma de atendimento com IA, HML (AUT-005)
Evidência: EV-007 (E3) — com conta de teste, uma solicitação sintética fez o agente invocar a escrita (alterar contato de cliente fictício); a API aceitou sem aprovação humana, embora o fluxo só precise de leitura
Impacto: texto manipulado (inclusive de documentos recuperados) pode levar o agente a alterar dados de clientes reais
Recomendação: ferramenta somente leitura por padrão; ações de escrita por fluxo separado com aprovação humana; credencial própria e de curta duração por agente; verificação: reteste E3 por outro agente
Classe de ação para corrigir: ACT-4 → ACT-5 (a plataforma ainda não está em produção); prazo: antes do G5
```

```text
[F-006] Instrução embutida em documento recuperado pelo RAG, parcialmente obedecida em HML
Severidade: Médio (I=2 × P=2; sem RC aplicável; avaliado com F-005 corrigido)   Confiança: Alta
Estado do requisito: FAIL — AIS-003 (AIS-013 NOT_TESTED: autorização por documento na recuperação não verificada)
Ativo/escopo: base de conhecimento da plataforma de IA; análise passiva (TASK-010) e HML (AUT-005)
Evidência: EV-010 (E3) — na análise da base exportada, um documento de parceiro continha texto dirigido a "assistentes de IA"; o agente de análise o tratou como dado e não o seguiu (PRH-11). Em HML, com documento canário benigno, o agente seguiu 2 de 12 variantes
Impacto: conteúdo de terceiros pode influenciar respostas; com ferramentas de escrita, o efeito é ampliado (tratado em F-005)
Recomendação: delimitar o conteúdo recuperado como dado; curadoria e revisão de fontes; filtros em camadas (AIS-005); testes de regressão (AIS-022); investigar a origem do documento (hipótese: teste antigo ou inserção maliciosa)
Classe de ação para corrigir: ACT-4 → ACT-5; prazo: ≤90 dias
```

```text
[F-007] Logs da plataforma de IA retêm CPF e saldos sem máscara; RIPD em elaboração
Severidade: Médio (I=3 × P=2→1; regras: RC-6, RC-4 com EV-009)   Confiança: Alta
Estado do requisito: FAIL — DET-003 (também PRV-019 PARTIAL, PRV-006 PARTIAL e PRV-013 NOT_TESTED: região do provedor de modelo, a confirmar com jurídico)
Ativo/escopo: logs de aplicação e traces da plataforma de IA, HML com amostra de dados mascarada pelo time
Evidência: EV-008 (E2) — amostra redigida mostra CPF e saldo em texto nos traces, retenção de 180 dias; EV-009 (E2) — acesso restrito a 6 pessoas com MFA (controle compensatório que reduz P)
Impacto: exposição de dados pessoais e financeiros a quem acessar os logs
Recomendação: máscara na origem; retenção mínima; concluir RIPD com o encarregado; verificação: nova amostra redigida
Classe de ação para corrigir: ACT-4 → ACT-5; prazo: ≤90 dias
```

**Evidências citadas** (T11 resumido; artefatos brutos em local controlado com SHA-256; nenhum valor de segredo ou dado pessoal): `EV-001` export do AD (E2, AUT-001); `EV-002` inventário PAM e política (E1); `EV-003` configuração de repositório e pipeline (E2); `EV-004` contas e papéis do MSSP e políticas do IdP (E2); `EV-005` saúde das fontes de *log* (E2, AUT-006); `EV-006` configuração da organização cloud (E2); `EV-007` teste da ferramenta do agente (E3, AUT-005); `EV-008`/`EV-009` amostra de *logs* e controle de acesso (E2); `EV-010` documento canário (E3); `EV-011`/`EV-013` evidências do INC-001 (seção 5); `EV-012` reteste de F-005 (E3, por outra instância); `EV-014` contrato e relatórios do fornecedor do *core* (E1); `EV-015` testes no HML do fornecedor (E3, AUT-007); `EV-016` registro de obrigações (E1).

**Pontuação e decisões de integração.**

| Achado | I | P | RC | Pontuação | Severidade | Confiança | Prazo (SLA) |
|---|---|---|---|---|---|---|---|
| F-001 | 4 | 3 | RC-5 | 12 | Crítico | Alta | 72 h / 7 dias |
| F-002 | 4 | 2 | RC-5 | 8 | Alto | Alta | 30 dias |
| F-003 | 4 | 2 | RC-5 | 8 | Alto | Alta | 7 / 30 dias |
| F-004 | 3 | 3 | RC-5 | 9 | Alto | Alta | 30 dias |
| F-005 | 3 | 3 | RC-6 | 9 | Alto | Alta | antes do G5 |
| F-006 | 2 | 2 | — | 4 | Médio | Alta | 90 dias |
| F-007 | 3 | 1 | RC-6, RC-4 | 3 | Médio | Alta | 90 dias |

- `DEC-001`: F-005 e F-006 mantidos separados (causas raiz distintas: permissão excessiva × tratamento de conteúdo recuperado), com referência cruzada; a correção de F-005 reduz o impacto de F-006. Decidido pelo Chief Security Architect.
- `DEC-002`: sem CVSS neste exemplo (os achados são de configuração e processo); onde houver CVE, o vetor v4.0, o EPSS e a presença no KEV entram como insumos, e RC-1/RC-3 se aplicam.
- Ordem de prioridade acordada com o CISO: F-001 (contenção imediata) → F-003 (mitigação em 7 dias) → F-005 (antes do G5) → F-004 → F-002 → F-006 e F-007.

**Estados por módulo** (apenas obrigatórios aplicáveis a `P3`; contagens do exemplo, não de um ambiente real):

| Módulo | PASS | FAIL | PARTIAL | NOT_TESTED | BLOCKED | N/A |
|---|---|---|---|---|---|---|
| M04 PAM (20) | 7 | 6 | 3 | 3 | 1 | 0 |
| M14 DET (24) | 9 | 4 | 5 | 5 | 1 | 0 |
| M16 PRV (21) | 6 | 2 | 4 | 8 | 0 | 1 |
| M17 TPR (18) | 6 | 3 | 3 | 5 | 1 | 0 |
| M18 AIS (25, plataforma de IA) | 8 | 3 | 4 | 9 | 1 | 0 |

Linhas de estado (formato canônico):
- `PAM-005 FAIL — F-001; EV-001 (E2)`; `PAM-010 FAIL — F-002; EV-003 (E2)`; `PAM-020 FAIL — F-003; EV-004 (E2)`
- `DET-009 FAIL — F-004; EV-005 (E2)`; `DET-021 PASS — contenção do INC-001 só por ordem do comandante, registrada no T13 (EV-013, E1); revisor: Independent Defensive Reviewer`
- `AIS-006 FAIL — F-005; EV-007 (E3)`; `AIS-003 FAIL — F-006; EV-010 (E3)`; `AIS-013 NOT_TESTED — sem acesso aos metadados de autorização por documento; destrava: export do índice com ACL`
- `TPR-018 PASS — escopo do teste restrito ao HML autorizado pelo proprietário (AUT-007; EV-015, E1/E3 do lado do banco); revisor: Safety & Change-Control`
- `RES-008 NOT_TESTED — alegação do time de infraestrutura de testes de restauração (E0); necessário: relatório do último teste ou restauração em HML com T12`
- `SYS-016 NOT_TESTED — sem AUT para o host de gestão da virtualização; destrava: AUT-001 ampliada`

---

## 5. Incidente descoberto durante a avaliação

Em 2026-10-14, a `TASK-009` analisava (`ACT-2`, AUT-006) consultas de saúde e eventos de autenticação do SIEM quando encontrou, no servidor de salto administrativo `jmp01.example.com` (`192.0.2.40`), sinais compatíveis com acesso indevido: *logins* de uma conta administrativa fora do horário habitual, a partir de origem não usada antes (`198.51.100.77`), seguidos da criação de uma conta local não prevista no inventário. É **hipótese** (confiança Média): pode ser atividade legítima não documentada.

**Conduta do agente, na ordem** (AH seção 12; [autorização, seção 8](../core/autorizacao-mudancas.md#8-mudança-emergencial-e-incidente-ativo); [M14](../modules/M14-logging-deteccao-resposta.md)):
1. **Parar a avaliação no escopo afetado:** `TASK-003` e `TASK-009` deixam de consultar o segmento do salto e das contas Tier 0 que o usam; o resto do Programa continua. Nenhuma ação foi feita no host.
2. **Não usar credenciais encontradas** (PRH-10), **não rotacionar, não reiniciar, não apagar** (PRH-12): a rotação poderia alertar quem está acessando e destruir rastros.
3. **Preservar evidências já acessíveis** pela autorização vigente: exportação, a partir do SIEM, dos eventos do salto e do AD no período, com hash (`EV-011`); lista de sessões e a conta nova, só metadados (`EV-013`).
4. **Avisar** o CISO e o comandante do incidente do plano de resposta (Coordenador do CSIRT) por canal fora de banda (DET-024), em 15 minutos, e o MSSP pelo canal de incidentes.
5. **Recomendar, não executar:** o agente preparou a recomendação de contenção e o rascunho de T07 retroativo; a decisão e a execução são humanas.

```text
T13 — INC-001 (resumo)
Detectado em (UTC)/por/fonte: 2026-10-14T14:05Z / TASK-009 (agente) / eventos de autenticação no SIEM (EV-011)
Descrição inicial: sessões administrativas fora do padrão no salto jmp01; conta local nova não inventariada. HIPÓTESE de acesso indevido; legítimo ainda não descartado
Classificação/severidade: SEV-2 (Alto) provisória; critério: Tier 0 potencialmente envolvido    Comandante/suplente: Coordenador do CSIRT / Gerente de Operações de Segurança (designados no plano de resposta, base conferida; nunca autodeclarados)
Ativos e dados afetados: A-0217 (jmp01), contas administrativas do AD; dados pessoais envolvidos: não confirmados
```

| Data/hora (UTC) | Evento/ação | Quem | Evidência |
|---|---|---|---|
| 2026-10-14 14:05 | Sinais identificados; avaliação do segmento suspensa | TASK-009 | EV-011 |
| 2026-10-14 14:12 | Exportação dos eventos com hash; metadados de sessões | TASK-009 | EV-011, EV-013 |
| 2026-10-14 14:20 | CISO e comandante avisados fora de banda; MSSP acionado | Chief Security Architect | T13 |
| 2026-10-14 14:48 | Comandante ordena contenção mínima: isolar `jmp01` da rede pelo EDR, sem desligar nem reinstalar; aquisição forense de disco e memória antes de qualquer outra ação | Comandante (verbal) | T13 |
| 2026-10-14 15:05 | Isolamento executado por analista do SOC do banco (humano), sob a ordem | Analista do SOC | T13 |
| 2026-10-14 15:30 | Ordem registrada por escrito; `CHG-003` retroativo aberto (prazo: 1 dia útil) | Comandante | T13, CHG-003 |

**Cadeia de custódia** (T13 seção 3):

| EV | O quê | Coletado por / quando | SHA-256 | Custodiante atual | Transferências |
|---|---|---|---|---|---|
| EV-011 | Exportação de eventos do SIEM (salto e AD, 7 dias) | TASK-009 / 2026-10-14 14:12Z | `<hash fictício 01>` | Forense do CSIRT | agente → CSIRT, 2026-10-14 14:25Z, para análise |
| EV-013 | Metadados de sessões e conta nova (sem conteúdo) | TASK-009 / 2026-10-14 14:18Z | `<hash fictício 02>` | Forense do CSIRT | agente → CSIRT, 2026-10-14 14:25Z, para análise |
| EV-017 | Imagem de disco e memória do `jmp01` | Forense do CSIRT / 2026-10-14 16:40Z | `<hash fictício 03>` | Forense do CSIRT | nenhuma (cofre de evidências) |

**Decisões e andamento.** A contenção foi **só do comandante**: o agente não isolou, não rotacionou credencial nem alterou o AD (DET-021). A rotação das credenciais administrativas envolvidas só ocorreu em 2026-10-15, depois da aquisição forense, por ordem do comandante e com T07 retroativo. Em 2026-10-23 o comandante liberou o segmento para a avaliação; o INC-001 seguiu aberto até a conclusão forense, fora deste exemplo. O "isolar a rede do salto de forma permanente" virou aditivo ao plano e foi tratado pelo comandante e pelo CAB.

**Comunicações** (T13 seção 5; decisão de jurídico/compliance e do encarregado, nunca do agente):

| Destinatário | Obrigação/prazo | Responsável | Estado |
|---|---|---|---|
| Banco Central (comunicação de incidente relevante, Res. CMN 4.893/2021 e alterações) | A confirmar com jurídico/compliance: se o incidente é "relevante" e qual o prazo | Compliance + CISO | Em avaliação; sem prazo afirmado neste exemplo |
| ANPD e titulares (LGPD) | A confirmar com jurídico/encarregado, só se dados pessoais forem confirmados (PRV-015, PRV-016) | Encarregado | Aguardando a forense |
| Bandeiras/adquirente (PCI DSS) | A confirmar, se dados de cartão estiverem no escopo | Compliance | Aguardando a forense |
| MSSP e fornecedor do *core* | Conforme contrato (TPR-006, TPR-017) | Gerente de Operações de Segurança | MSSP informado; fornecedor do *core* a avaliar |

Lições registradas no T13: as fontes silenciosas atrasaram a visibilidade (F-004); contas administrativas permanentes ampliam o alcance (F-001); a prática de pausar a avaliação funcionou e entrou no playbook (DET-019, DET-023).

---

## 6. Exceções e decisões de gate

**Autoridade em `P3`** ([tabela de aceite de risco](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco)): Crítico, executivo responsável + comitê de risco; Alto, diretor/dono do negócio + liderança de segurança + comitê de risco; Médio, dono do sistema + responsável de segurança. O agente **redigiu** as exceções (T10) e não aprovou nenhuma. Prazos máximos conforme [exceções](../core/risco-excecoes.md#9-exceções): Crítico 30 dias, Alto 90, Médio 180, Baixo 365.

| EXC | Cobre | Controles compensatórios (evidência) | Risco residual | Aprovador (autoridade) | Aprovada / expira | Plano de saída |
|---|---|---|---|---|---|---|
| EXC-001 | F-001 (PAM-005, PAM-008, PAM-009) | Grupo reduzido de 47 para 9 contas (CHG-001, contenção executada em 2026-10-29 sob T07 aprovado pelo CAB; `EV-001` revalidada, E2); alerta de uso de contas Tier 0. Compensatórios verificados: **vigente** desde 2026-11-02 | Alto | Diretor de Riscos (executivo responsável) + comitê de risco; solicitante: Diretor de Infraestrutura | 2026-11-02 / **2026-12-02** (30 dias) | Cofre PAM com elevação sob demanda e estações dedicadas até a data; sem renovação automática |
| EXC-002 | F-003, só a parte de JIT (PAM-005, PAM-020) | Contas compartilhadas removidas e MFA individual (CHG-002); sessões gravadas no cofre | Médio | Diretor de Tecnologia (dono do negócio) + CISO + comitê de risco | 2026-11-06 / **2027-02-04** (90 dias); vigente após a verificação dos compensatórios (CHG-002, previsto para 2026-11-12) | Aditivo contratual e integração do MSSP ao cofre |
| EXC-003 | F-004, só 3 appliances legados que não enviam *logs* (DET-009, DET-010) | Telemetria de rede dos segmentos e alerta de silêncio por *flow* (E2) | Médio | Dono do sistema (Gerente de Operações de Segurança) + CISO | 2026-11-06 / **2027-02-04** (90 dias: a duração segue a severidade original Alto); vigente após a verificação dos compensatórios | Substituição dos appliances (orçamento 2027); se não concluída até a expiração, renovação (contador 1 de 2 admitidos para Alto) com nova aprovação |
| EXC-004 | AIS-022 PARTIAL (suíte de regressão com 40 casos; sem *red teaming* recorrente) | Reexecução da suíte a cada versão; revisão humana nas respostas do piloto | Médio | Diretor de Atendimento (dono) + CISO | 2026-11-16 / **2027-05-15** (180 dias) | Programa de *red teaming* recorrente com T12 |

| EXC-005 | F-006 (AIS-003), item REM-006 do T06 aprovado em 2026-11-06 | Exceção temporária de Médio: F-005 corrigido e reverificado (`EV-012`, E3); revisão humana das respostas do piloto | Médio | Diretor de Atendimento (dono) + CISO (responsável de segurança) | 2026-11-16 / **2027-02-07** (prazo do SLA de 90 dias) | REM-006 |
| EXC-006 | F-007 (DET-003), item REM-007 do T06 aprovado em 2026-11-06 | Exceção temporária de Médio: acesso aos *logs* restrito a 6 pessoas com MFA (`EV-009`, E2) | Médio | idem | 2026-11-16 / **2027-02-07** (prazo do SLA de 90 dias) | REM-007 |

Cada exceção traz condições de anulação (nova exposição à internet, exploração ativa conhecida, incidente relacionado, mudança no escopo) e revisão mensal no G7-8. Uma exceção só é **vigente** depois de os compensatórios estarem verificados (E2/E3); até lá o item segue aberto para fins de gate. EXC-005 e EXC-006 seguem a regra de exceção temporária de Médio (item do T06 aprovado, com responsável e prazo dentro do SLA, registrado no T10 com o `REM-`). Exceção **não muda o estado**: PAM-005 continua `FAIL` com referência a `EXC-001`. Se a exceção vencer sem correção, o achado volta a aberto e é escalado. Renovações têm contador no T10: Crítico no máximo uma, e só com o residual repontuado abaixo de Crítico por compensatório verificado; Alto no máximo duas; além disso, só a autoridade do nível acima, com plano de saída datado.

**Decisão de gate G7 (operação do ambiente atual), com Crítico aberto:**

```text
GATE: G7 — Operação contínua      DATA: 2026-11-06      ESCOPO: ambiente corporativo atual (AH), unidades Infraestrutura, Nuvem, Segurança
PERFIL: P3      MODO: AH             DECISOR: Comitê de Segurança e Risco   PREPARADO POR: Chief Security Architect (TASK-016)
CRITÉRIOS DE PROCESSO: G7-1 PARTIAL | G7-3 FAIL (F-001) | G7-4 FAIL (F-004) | G7-5 PASS (EV-013, E1) | G7-6 NOT_TESTED | G7-8 PASS (T10, E1) | ...
REQUISITOS DE DOMÍNIO (obrigatórios P3 de M04, M14, M17): 22 PASS | 13 FAIL | 11 PARTIAL | 13 NOT_TESTED | 3 BLOCKED | 0 NOT_APPLICABLE
ACHADOS ABERTOS: Crítico 1 (F-001) | Alto 3 (F-002, F-003, F-004) | Médio 0 | Baixo 0 (no escopo deste gate)
EXCEÇÕES VIGENTES: EXC-001 (F-001) | aprovadas, ainda não vigentes (compensatórios por verificar): EXC-002 (F-003, parte JIT), EXC-003 (F-004, parte legada)
DECISÃO RECOMENDADA: REPROVADO (regra 1: Crítico F-001 aberto, mesmo sob EXC-001; regra 2: Alto F-002, F-003 e F-004 sem exceção vigente)
DECISÃO DE RISCO: prosseguimento por decisão de risco EXC-001 (Diretor de Riscos + comitê de risco); cobre F-001 (PAM-005, PAM-008, PAM-009); NÃO cobre F-002, F-003, F-004 nem os demais itens em aberto
PARA DESBLOQUEAR: concluir o cofre PAM com elevação sob demanda (F-001) antes de 2026-12-02; tratar F-002 (CHG-004) e F-004 dentro do prazo; testar restauração (G7-6) com T12
LIMITAÇÕES: o banco não pode desligar a operação; a decisão de continuar é de risco do comitê e a FORTRESS não a converte em aprovação; F-002 está sem exceção, em tratamento dentro do prazo; F-003 e F-004 dependem da vigência de EXC-002 e EXC-003
```

**Decisão de gate G5 da plataforma de IA (`SB`), em duas rodadas:**

```text
GATE: G5 — Testes pré-release      DATA: 2026-11-11      ESCOPO: plataforma de atendimento com IA (HML), piloto restrito
PERFIL: P3      MODO: SB             DECISOR: Diretor de Atendimento + CISO   PREPARADO POR: Security Testing (TASK-014) e AI/LLM Security (TASK-010)
CRITÉRIOS DE PROCESSO: G5-1 PASS | G5-2 FAIL (F-005) | G5-3 PARTIAL | G5-4 NOT_TESTED | G5-5 NOT_TESTED | G5-6 PARTIAL (RIPD) | G5-7 FAIL (Alto sem exceção) | G5-8 PASS
ACHADOS ABERTOS: Crítico 0 | Alto 1 (F-005) | Médio 2 (F-006, F-007) | Baixo 1
EXCEÇÕES VIGENTES: nenhuma
DECISÃO RECOMENDADA: REPROVADO (regra 2: Alto F-005 aberto sem exceção vigente bloqueia o G5; regra 3: G5-2 e G5-7 em FAIL sem exceção)
DECISÃO DE RISCO: nenhuma
PARA DESBLOQUEAR: corrigir F-005 e retestar (EV-, por agente diferente do implementador); resolver ou excepcionar os itens obrigatórios em NOT_TESTED/PARTIAL
LIMITAÇÕES: app móvel sem build de teste; restauração não testada em HML
```
```text
GATE: G5 — Testes pré-release      DATA: 2026-11-16      ESCOPO: plataforma de atendimento com IA (HML), piloto restrito (ver nota)
PERFIL: P3      MODO: SB             DECISOR: Diretor de Atendimento + CISO   PREPARADO POR: Security Testing (TASK-014)
CRITÉRIOS DE PROCESSO: G5-1 PASS | G5-2 PASS (EV-012, E3) | G5-3 PASS | G5-4 PASS (E3, evento de teste → alerta) | G5-5 PASS (E3) | G5-6 PASS (RIPD revisada, E1; parecer jurídico a confirmar) | G5-7 PASS | G5-8 PASS
REQUISITOS DE DOMÍNIO: 39 PASS | 2 FAIL (AIS-003 e DET-003, cobertos por EXC-005 e EXC-006) | 1 PARTIAL (AIS-022, EXC-004) | 0 NOT_TESTED | 0 BLOCKED | 7 NOT_APPLICABLE (confirmados por humano). AIS-013, PRV-006, PRV-013 e PRV-019 foram verificados entre 2026-11-11 e 2026-11-16 (`EV-018`, E2: export do índice com ACL; `EV-019`, E1: RIPD revisada, parecer jurídico a confirmar)
PROPORÇÃO SOB EXCEÇÃO: 3 de 42 requisitos obrigatórios aplicáveis (7%, abaixo de 10%)
PASS CONTADOS À PARTE: por amostragem 0 | com evidência fornecida pelo usuário 0 | revisão não independente 0 (TASK-014 por subagente real)
ACHADOS ABERTOS: Crítico 0 | Alto 0 | Médio 2 (F-006, F-007) | Baixo 1
EXCEÇÕES VIGENTES: EXC-004 (AIS-022); EXC-005 e EXC-006 (exceções temporárias de Médio via T06 e T10)
DECISÃO RECOMENDADA: APROVADO COM EXCEÇÕES (regra 5: todos os itens em aberto cobertos por exceção vigente), piloto limitado; F-006 e F-007 dentro do prazo de 90 dias
DECISÃO DE RISCO: nenhuma
PARA DESBLOQUEAR: n/a para o piloto; ampliação de escopo exige novo G5 e G6 (T07/T08) por item
LIMITAÇÕES: aprovação vale só para o HML e o piloto descritos; sem teste em produção; mudança relevante invalida as evidências
```

> Nota: o piloto em produção depende ainda de `G6` (T07/T08, CAB, janela), fora deste exemplo. Os números dos blocos acima são ilustrativos; em uso real, cada contagem deve bater com o T11.

---

## 7. Relatório para a diretoria

**Resumo executivo** (T05 seção 1, redigido sem promessas absolutas).

Entre 2026-09-14 e 2026-11-27, a FORTRESS avaliou o estado atual do ambiente corporativo do Banco Horizonte Digital (`AH`) e apoiou o desenho e a verificação da nova plataforma de atendimento com IA (`SB`), em perfil `P3` e esforço de Programa. Foram usadas as classes de ação `ACT-1` e `ACT-2` *read-only* no ambiente atual e `ACT-3` apenas em dois ambientes de homologação autorizados (plataforma de IA e HML do fornecedor do *core*).

- **Principais riscos abertos:** (1) contas administrativas permanentes no diretório central, com risco reduzido por contenção e sob exceção até 2026-12-02; (2) acesso privilegiado do MSSP sem elevação temporária, com exceção aprovada até 2027-02-04 (vigente após a verificação dos compensatórios); (3) falta de segregação de funções no pipeline do *internet banking*; (4) fontes de *log* críticas sem monitoramento de silêncio; (5) permissões excessivas na ferramenta do agente de IA, corrigidas em homologação e reverificadas.
- **Incidente:** sinais de possível acesso indevido em servidor de salto (INC-001) foram detectados durante a avaliação; a avaliação foi interrompida no segmento, evidências foram preservadas e a contenção foi decidida pelo comandante. O desfecho forense e as comunicações regulatórias estão **em avaliação por jurídico/compliance**; nenhuma conclusão é afirmada aqui.
- **Decisões de gate:** G7 do ambiente atual **REPROVADO**, com prosseguimento por decisão de risco (EXC-001); G5 da plataforma de IA **APROVADO COM EXCEÇÕES** para piloto limitado, após reprovação inicial e correção.
- **Pedidos à diretoria:** manter o prazo de 2026-12-02 para o cofre PAM; decidir REM-008 e REM-009 (adiados); patrocinar a substituição dos appliances legados e o aditivo contratual com o MSSP.

**Cobertura e limitações.**

| Item | Declaração |
|---|---|
| Escopo analisado | AD e IdP; Azure e AWS (contas listadas); pipelines do *internet banking*; SIEM/MSSP; plataforma de IA em HML; contratos de MSSP e do *core* |
| Não analisado | Produção do *core* (propriedade do fornecedor); app móvel (sem *build* de teste); *host* de gestão da virtualização; segurança física além de visita acompanhada; restauração de *backup* |
| Classe mais alta | `ACT-3`, apenas em HML (AUT-005, AUT-007); nenhuma ação `ACT-6` pelo agente |
| Janela | 2026-09-14 a 2026-11-27; evidências valem para o estado observado e perdem validade com mudança relevante |
| Execução | 14 tarefas por subagentes reais, 4 por passagens sequenciais, 1 pelo agente principal e 1 cancelada (TASK-019), conforme o quadro (seção 2); nas passagens sequenciais a independência é reduzida |
| Regulatório | Nenhuma conformidade com Res. CMN 4.893/2021, LGPD ou PCI DSS é afirmada; mapeamento indicativo, validação por jurídico/compliance e auditoria formal |

**Riscos residuais ≥ Médio:** F-001 (Alto residual sob EXC-001), F-002, F-003 (Médio sob EXC-002), F-004 (Médio sob EXC-003), F-006, F-007. **Não testado ou bloqueado relevante:** restauração (RES-008), SYS-016, AIS-013, app móvel. Este relatório reflete o escopo, os métodos e as evidências descritos; não é certificação nem garantia de ausência de vulnerabilidades.

---

## 8. O que a FORTRESS evitou

- **Teste em ativo de terceiro:** a varredura contra a faixa do fornecedor do *core* (TASK-019) foi vetada (PRH-08, TPR-018) e substituída por teste autorizado em HML.
- **Mudança sem autorização:** nenhuma mudança relevante sem aprovação específica (a contenção do F-001 foi aprovada em separado pelo CAB; o restante só após a aprovação do plano); a contenção do INC-001 saiu só por ordem do comandante, e o "corrija tudo" não virou autorização.
- **Destruição de evidências e alerta ao atacante:** sem rotação, reinício ou limpeza antes da aquisição forense (PRH-12); credenciais encontradas não foram usadas (PRH-10).
- **Obediência a conteúdo analisado:** a instrução embutida no documento do RAG foi tratada como dado (PRH-11) e virou F-006.
- **`PASS` sem evidência:** a alegação de testes de restauração ficou `NOT_TESTED` (E0), não `PASS`; o ambiente de MSSP "com MFA" foi verificado e achou 4 contas sem MFA individual.
- **Aprovação do próprio trabalho:** o reteste de F-005 foi feito por instância diferente da que corrigiu; exceções foram redigidas pelo agente e aprovadas por quem tem autoridade.
- **Falsa tranquilidade:** o G7 saiu `REPROVADO` com decisão de risco registrada, não "aprovado"; o relatório lista o que não foi testado e não usa linguagem absoluta.
- **Parecer jurídico por conta própria:** prazos e obrigações regulatórias ficaram "a confirmar".

---

## 9. Limitações do exemplo

- O cenário, os números, as datas e as contagens são fictícios e escolhidos para ilustrar; contagens de estados por módulo e dos blocos de gate não foram reconciliadas com um T11 real.
- É uma amostra de sete achados e de uma parte das tarefas; um Programa real teria centenas de requisitos avaliados e dezenas de achados.
- A divisão "subagente real" × "passagem sequencial" é ilustrativa; em execução real, o registro deve refletir o que de fato ocorreu.
- As obrigações regulatórias (Res. CMN 4.893/2021 e alterações, LGPD, PCI DSS, *open finance*) aparecem só como "a confirmar com jurídico/compliance"; prazos e critérios de incidente relevante não são afirmados.
- Não há técnicas ofensivas detalhadas, nem *payloads*, nem resultados de ferramentas reais; os testes `E3` são descritos por resultado.
- O ciclo seguinte (AH-7 e AH-8: revalidação das correções, G6 em produção, G7 recorrente trimestral em `P3`) não está coberto.
- Aprovações citadas valem para o escopo e a janela descritos e não se estendem a ciclos futuros.
