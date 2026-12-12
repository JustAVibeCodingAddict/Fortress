# Padrão de Módulos e Vocabulário Canônico da FORTRESS

| Campo | Valor |
|---|---|
| ID | CORE-PM |
| Versão | 1.0.0-rc.1 |
| Proprietário lógico | Chief Security Architect (agente principal) |
| Última atualização | 2026-12-05 |
| Escopo | Contrato editorial e técnico obrigatório para todos os módulos, templates e exemplos |
| Dependências | [evidencias-estados.md](evidencias-estados.md), [autorizacao-mudancas.md](autorizacao-mudancas.md), [risco-excecoes.md](risco-excecoes.md), [gates.md](gates.md), [triagem-perfis.md](triagem-perfis.md) |

## Sumário
1. [Propósito](#1-propósito)
2. [Convenções gerais](#2-convenções-gerais)
3. [Vocabulário canônico](#3-vocabulário-canônico)
4. [Catálogo de módulos](#4-catálogo-de-módulos)
5. [Mapa de fronteiras de tópicos](#5-mapa-de-fronteiras-de-tópicos)
6. [Estrutura obrigatória de um módulo](#6-estrutura-obrigatória-de-um-módulo)
7. [Formato de requisito](#7-formato-de-requisito)
8. [Regras de escrita](#8-regras-de-escrita)
9. [Regras de segurança para exemplos](#9-regras-de-segurança-para-exemplos)
10. [Citação de referências](#10-citação-de-referências)
11. [Autoverificação do autor](#11-autoverificação-do-autor)
12. [Histórico de alterações](#12-histórico-de-alterações)

---

## 1. Propósito

Este documento é o **contrato** que mantém os 20 módulos consistentes entre si, mesmo quando escritos por agentes diferentes em paralelo. Ele define vocabulário, identificadores, estrutura, formato de requisito e fronteiras de tópicos. Em caso de conflito entre um módulo e este documento, **este documento prevalece** até que o agente principal registre uma decisão em contrário no registro de decisões do projeto (`docs/build/DECISOES_PREMISSAS.md` no repositório).

As definições completas e as regras operacionais ficam nos demais arquivos de `core/`. Este arquivo traz o resumo canônico necessário para escrever módulos sem ambiguidade.

## 2. Convenções gerais

- **Idioma:** português do Brasil. Termos técnicos consagrados podem permanecer em inglês (ex.: *pipeline*, *rollback*, *token*, *gate*). Identificadores, estados e códigos são sempre em ASCII maiúsculo (ex.: `PASS`, `ACT-3`, `IAM-004`).
- **Verbos normativos:** "DEVE"/"É obrigatório" só aparecem em requisitos `OBRIGATÓRIO`. Recomendações usam "recomenda-se"/"deveria". Exemplos são rotulados como exemplos.
- **Datas:** ISO-8601 (`2026-12-05`), horários em UTC quando registrados em evidência.
- **Nomes de arquivo:** ASCII, minúsculas, hífens, sem acentos.
- **Links internos:** sempre relativos (ex.: `../core/gates.md`, `M07-dados-criptografia-chaves-segredos.md`).
- **Escopo (DEC-038):** a FORTRESS trata de segurança técnica. Não escreva requisitos que dependam de interpretar lei, regulamento ou contrato (bases legais, direitos de titulares, prazos legais, notificação a autoridades, conformidade regulatória). Frameworks técnicos de segurança (NIST, OWASP, CIS, ISO/IEC 27001/27002, CSA, SLSA) continuam válidos como referência de controles, sem alegar conformidade.
- **Proporcionalidade:** controles fundamentais nunca são removidos por porte do projeto; o porte altera profundidade, frequência e formalidade, não a existência do controle.

## 3. Vocabulário canônico

### 3.1 Modos operacionais
| Código | Nome | Uso | Detalhes |
|---|---|---|---|
| `SB` | Secure Build | Sistema, componente ou funcionalidade nova | [modo-secure-build.md](modo-secure-build.md) |
| `AH` | Assess & Harden | Sistema existente: descobrir, avaliar, priorizar, planejar, aprovar, corrigir, revalidar | [modo-assess-harden.md](modo-assess-harden.md) |

Uma funcionalidade nova em sistema existente usa `SB` para o que é novo e `AH` para as partes existentes tocadas pela mudança.

### 3.2 Perfis de garantia
| Perfil | Nome | Critério resumido (regra do máximo: qualquer critério eleva o perfil) |
|---|---|---|
| `P1` | Essencial | Baixa sensibilidade, poucos usuários, impacto limitado; dados pessoais apenas básicos (ex.: e-mail de login) |
| `P2` | Padrão | Produção com clientes, SaaS, dados pessoais relevantes, pagamentos via terceiros, dados B2B, criticidade de negócio |
| `P3` | Elevado | Setores regulados (financeiro, saúde, governo, infraestrutura crítica), dados sensíveis em escala, alvo de alto valor, grande empresa, dano severo em caso de comprometimento |

Sem informação suficiente: assumir `P2` e registrar a premissa; qualquer indício de `P3` eleva para `P3`. Requisitos obrigatórios listam os perfis aos quais se aplicam. **Todo requisito marcado para `P1` é controle fundamental e vale também para `P2` e `P3`.** Detalhes: [triagem-perfis.md](triagem-perfis.md).

### 3.3 Classes de ação (autorização)
| Classe | Nome | Exemplo | Pré-requisito mínimo |
|---|---|---|---|
| `ACT-0` | Orientação | Explicar, recomendar, redigir requisitos | Nenhum |
| `ACT-1` | Análise passiva | Ler código, configs, documentação, logs exportados; OSINT passivo de ativos próprios | Escopo registrado (G0) e premissa de direito de uso |
| `ACT-2` | Teste não intrusivo | SAST/SCA local, consultas *read-only* de configuração, checagem TLS/cabeçalhos com poucas requisições | Autorização registrada do proprietário para alvos em execução (T12 formal em `P3`); nunca ativos de terceiros |
| `ACT-3` | Teste intrusivo autorizado | DAST ativo, testes de autorização com contas de teste, *fuzzing*, PoC não destrutiva, varredura ativa | `T12` aprovado (escopo, janela, contatos, critérios de parada); preferir não-produção |
| `ACT-4` | Mudança em desenvolvimento | Alterar código/config em *branch* ou ambiente dev, sem acionar *deploy* nem sistemas remotos | Tarefa no escopo; em `AH`, plano aprovado; revisão via G2 |
| `ACT-5` | Mudança em homologação | *Deploy*/config em *staging* | Aprovação do responsável técnico; plano de teste; *rollback* |
| `ACT-6` | Mudança em produção | Qualquer alteração em produção | `T07` aprovado por pessoa autorizada (diferente de quem implementa em `P2`/`P3`), janela, plano de impacto, *backup* quando aplicável, `T08`, critérios de parada |

**Sempre proibido**, mesmo com pedido do usuário: as proibições absolutas PRH-01 a PRH-12 (lista completa em [autorizacao-mudancas.md](autorizacao-mudancas.md#4-proibições-absolutas)). A classe de ação é definida pelo **efeito** (ex.: *push* que dispara *deploy* é `ACT-6`), não pelo local de onde o comando sai.

### 3.4 Estados de verificação
| Estado | Significado | Regra |
|---|---|---|
| `PASS` | Verificado, com evidência registrada | Exige força de evidência adequada (3.5) |
| `FAIL` | Falha confirmada | Gera achado (`F-`) com severidade |
| `PARTIAL` | Implementado parcialmente | Descrever a lacuna; trata-se como falha para fins de gate |
| `NOT_TESTED` | Não testado | **Nunca** vira `PASS` por inferência |
| `NOT_APPLICABLE` | Não aplicável | Exige justificativa factual verificável |
| `BLOCKED` | Verificação impedida por dependência ou falta de acesso | Registrar o bloqueio e o que o removeria |

### 3.5 Força de evidência
| Nível | Nome | Suficiente para `PASS`? |
|---|---|---|
| `E0` | Alegação não verificada ("o usuário disse") | Nunca. Estado permanece `NOT_TESTED` |
| `E1` | Documental (política, diagrama, procedimento) | Apenas para requisitos documentais |
| `E2` | Inspeção técnica (config/código/saída de ferramenta observados) | Requisitos técnicos |
| `E3` | Verificação comportamental (teste positivo **e** negativo) | Controles de comportamento (autenticação, autorização, bloqueio de rede, restauração) em `P2`/`P3` |

Detalhes: [evidencias-estados.md](evidencias-estados.md).

### 3.6 Severidade e confiança de achados
- **Severidade:** `Crítico`, `Alto`, `Médio`, `Baixo`, `Informativo`. Calculada por impacto × probabilidade com fatores de contexto; CVSS é insumo, não o risco completo. Detalhes: [risco-excecoes.md](risco-excecoes.md).
- **Confiança:** `Alta` (reproduzido com evidência), `Média` (indícios fortes, não reproduzido), `Baixa` (hipótese). Achado de confiança `Baixa` é apresentado como hipótese, nunca como fato.

### 3.7 Gates de segurança
| Gate | Nome |
|---|---|
| `G0` | Intake, escopo e autorização |
| `G1` | Descoberta e arquitetura |
| `G2` | *Pull request* / alteração de código |
| `G3` | *Build* e dependências |
| `G4` | Infraestrutura como código |
| `G5` | Testes pré-*release* |
| `G6` | *Deploy* e mudança em produção |
| `G7` | Operação contínua |

Decisões de gate: `APROVADO`, `APROVADO COM EXCEÇÕES`, `REPROVADO`, `BLOQUEADO`. Detalhes: [gates.md](gates.md).

### 3.8 Identificadores de artefatos
| Prefixo | Artefato | Template |
|---|---|---|
| `F-NNN` | Achado | [T05](../templates/T05-relatorio-auditoria.md) |
| `R-NNN` | Risco | [T04](../templates/T04-registro-riscos.md) |
| `EV-NNN` | Evidência | [T11](../templates/T11-relatorio-evidencias.md) |
| `EXC-NNN` | Exceção | [T10](../templates/T10-registro-excecoes.md) |
| `CHG-NNN` | Mudança | [T07](../templates/T07-aprovacao-mudanca.md) |
| `RB-NNN` | Plano de *rollback* | [T08](../templates/T08-plano-rollback.md) |
| `AUT-NNN` | Autorização / regras de engajamento | [T12](../templates/T12-autorizacao-regras-engajamento.md) |
| `TP-NNN` | Plano de testes | [T09](../templates/T09-plano-testes.md) |
| `INC-NNN` | Incidente | [T13](../templates/T13-registro-incidente.md) |
| `TASK-NNN` | Tarefa delegada a agente | [T14](../templates/T14-delegacao-quadro-tarefas.md) |
| `DEC-NNN` | Decisão de integração/conflito entre agentes | [AGENT_ORCHESTRATION.md](../AGENT_ORCHESTRATION.md#9-integração-e-resolução-de-conflitos) |

IDs locais usados dentro dos templates (não precisam ser únicos entre artefatos): `A-` ativo e `FD-` fluxo de dados e `ID-` identidade ([T02](../templates/T02-inventario-ativos.md)); `TH-` ameaça e `AB-` caso de abuso ([T03](../templates/T03-modelo-ameacas.md)); `REM-` item de remediação ([T06](../templates/T06-plano-remediacao.md)); `TC-` caso de teste ([T09](../templates/T09-plano-testes.md)).

### 3.9 Templates
| ID | Arquivo |
|---|---|
| T01 | [templates/T01-intake-projeto.md](../templates/T01-intake-projeto.md) |
| T02 | [templates/T02-inventario-ativos.md](../templates/T02-inventario-ativos.md) |
| T03 | [templates/T03-modelo-ameacas.md](../templates/T03-modelo-ameacas.md) |
| T04 | [templates/T04-registro-riscos.md](../templates/T04-registro-riscos.md) |
| T05 | [templates/T05-relatorio-auditoria.md](../templates/T05-relatorio-auditoria.md) |
| T06 | [templates/T06-plano-remediacao.md](../templates/T06-plano-remediacao.md) |
| T07 | [templates/T07-aprovacao-mudanca.md](../templates/T07-aprovacao-mudanca.md) |
| T08 | [templates/T08-plano-rollback.md](../templates/T08-plano-rollback.md) |
| T09 | [templates/T09-plano-testes.md](../templates/T09-plano-testes.md) |
| T10 | [templates/T10-registro-excecoes.md](../templates/T10-registro-excecoes.md) |
| T11 | [templates/T11-relatorio-evidencias.md](../templates/T11-relatorio-evidencias.md) |
| T12 | [templates/T12-autorizacao-regras-engajamento.md](../templates/T12-autorizacao-regras-engajamento.md) |
| T13 | [templates/T13-registro-incidente.md](../templates/T13-registro-incidente.md) |
| T14 | [templates/T14-delegacao-quadro-tarefas.md](../templates/T14-delegacao-quadro-tarefas.md) |

## 4. Catálogo de módulos

| ID | Código | Arquivo | Título | Papel proprietário |
|---|---|---|---|---|
| M01 | `GOV` | [M01-governanca-risco-politicas.md](../modules/M01-governanca-risco-politicas.md) | Governança, gestão de risco e políticas | Data Protection & Governance |
| M02 | `TMA` | [M02-modelagem-ameacas-arquitetura.md](../modules/M02-modelagem-ameacas-arquitetura.md) | Modelagem de ameaças e arquitetura segura | Threat Modeling |
| M03 | `IAM` | [M03-identidade-autenticacao-autorizacao.md](../modules/M03-identidade-autenticacao-autorizacao.md) | Identidade, autenticação, autorização, sessões e MFA | API & Identity Security |
| M04 | `PAM` | [M04-pam-sod-insider-risk.md](../modules/M04-pam-sod-insider-risk.md) | PAM, contas privilegiadas, segregação de funções e *insider risk* | Enterprise & Insider Risk |
| M05 | `APP` | [M05-aplicacoes-logica-negocio.md](../modules/M05-aplicacoes-logica-negocio.md) | Segurança de aplicações e lógica de negócio | Application Security |
| M06 | `API` | [M06-apis-integracoes.md](../modules/M06-apis-integracoes.md) | Segurança de APIs e integrações | API & Identity Security |
| M07 | `DAT` | [M07-dados-criptografia-chaves-segredos.md](../modules/M07-dados-criptografia-chaves-segredos.md) | Segurança de dados, criptografia, chaves e segredos | Data Security |
| M08 | `DBS` | [M08-bancos-caches-filas-armazenamento.md](../modules/M08-bancos-caches-filas-armazenamento.md) | Bancos de dados, caches, filas e armazenamento | Data Security |
| M09 | `SYS` | [M09-sistemas-operacionais-endpoints.md](../modules/M09-sistemas-operacionais-endpoints.md) | Sistemas operacionais, endpoints, *hardening* e *patching* | Cloud & Infrastructure Security |
| M10 | `NET` | [M10-redes-dns-tls-segmentacao.md](../modules/M10-redes-dns-tls-segmentacao.md) | Redes, DNS, TLS, segmentação e perímetro | Cloud & Infrastructure Security |
| M11 | `CLD` | [M11-cloud-containers-kubernetes-iac.md](../modules/M11-cloud-containers-kubernetes-iac.md) | Cloud, containers, Kubernetes e infraestrutura como código | Cloud & Infrastructure Security |
| M12 | `DSO` | [M12-devsecops-cicd-repositorios.md](../modules/M12-devsecops-cicd-repositorios.md) | DevSecOps, CI/CD, repositórios e artefatos | DevSecOps & Supply Chain |
| M13 | `SCM` | [M13-cadeia-suprimentos-dependencias.md](../modules/M13-cadeia-suprimentos-dependencias.md) | Cadeia de suprimentos de software e dependências | DevSecOps & Supply Chain |
| M14 | `DET` | [M14-logging-deteccao-resposta.md](../modules/M14-logging-deteccao-resposta.md) | *Logging*, monitoramento, detecção e resposta a incidentes | Detection, Incident Response & Resilience |
| M15 | `RES` | [M15-backup-continuidade-resiliencia.md](../modules/M15-backup-continuidade-resiliencia.md) | *Backup*, continuidade, resiliência e recuperação | Detection, Incident Response & Resilience |
| M16 | `PRV` | [M16-privacidade-protecao-dados.md](../modules/M16-privacidade-protecao-dados.md) | Privacidade e proteção de dados | Data Protection & Governance |
| M17 | `TPR` | [M17-terceiros-fornecedores.md](../modules/M17-terceiros-fornecedores.md) | Segurança de terceiros e fornecedores | Enterprise & Insider Risk |
| M18 | `AIS` | [M18-ia-llm-agentes.md](../modules/M18-ia-llm-agentes.md) | Segurança de IA/LLM e agentes | AI/LLM & Agent Security |
| M19 | `PHY` | [M19-seguranca-fisica.md](../modules/M19-seguranca-fisica.md) | Segurança física relevante à infraestrutura | Enterprise & Insider Risk |
| M20 | `TST` | [M20-testes-validacao-auditoria.md](../modules/M20-testes-validacao-auditoria.md) | Testes, validação, auditoria e evidências | Security Testing & Verification |

## 5. Mapa de fronteiras de tópicos

Cada tópico tem **um único módulo dono**, que contém os requisitos. Os demais módulos **referenciam** o ID do requisito do dono em vez de reescrevê-lo. Se um módulo precisar de um aspecto específico do seu domínio, escreve um requisito que **complementa** (não repete) o do dono e cita a relação.

| Tópico | Dono | Referenciam |
|---|---|---|
| Políticas, papéis e responsabilidades, programa de segurança, métricas, conscientização e treinamento, política de divulgação de vulnerabilidades (VDP, `security.txt`), processo e responsabilidade do inventário de ativos | GOV | todos |
| Método de pontuação de risco, severidades, SLAs e exceções (definidos em `core/risco-excecoes.md`) | core | GOV aplica no nível organizacional |
| Modelagem de ameaças, diagramas de fluxo de dados, fronteiras de confiança, revisão de arquitetura, princípios de Zero Trust, defesa em profundidade, compartimentalização, *fail secure*, *secure by default*, arquitetura de isolamento multi-tenant | TMA | todos |
| Ciclo de vida de identidades (*joiner/mover/leaver*), autenticação, senhas, MFA, *passkeys*/FIDO2, SSO/federação (OIDC/SAML), emissão de *tokens*, sessões, modelo de autorização (RBAC/ABAC/ReBAC), recuperação de conta, defesa contra *credential stuffing*, identidades não humanas (visão geral), revisão periódica de acessos | IAM | API, PAM, CLD, AIS |
| Contas privilegiadas, PAM, acesso *just-in-time*, *break-glass*, estações de acesso privilegiado (PAW), *tiering* de diretório (ex.: AD), segregação de funções, *insider risk*, triagem de pessoal | PAM | IAM, DET, TPR |
| Codificação segura, validação de entrada, *encoding* de saída, injeções, XSS, CSRF, SSRF em código, desserialização, *upload* de arquivos, lógica de negócio, condições de corrida, cabeçalhos HTTP de segurança (exceto HSTS), segurança de clientes web/mobile/desktop, tratamento de erros | APP | API, AIS |
| Inventário de APIs, autorização por objeto/função/propriedade em APIs, validação de esquema, *rate limiting* e consumo de recursos, *gateways*, *webhooks*, GraphQL, gRPC, CORS, consumo seguro de APIs de terceiros, autenticação serviço-a-serviço, validação de *tokens* no servidor de recursos | API | IAM, APP, NET |
| Classificação e inventário de dados, criptografia em repouso e em trânsito (política), seleção de algoritmos, agilidade criptográfica e preparação pós-quântica, KMS/HSM, ciclo de vida de chaves, gestão de segredos (cofres, rotação, resposta a vazamento), tokenização, mascaramento, DLP, descarte e sanitização de mídia | DAT | todos |
| *Hardening* e controle de acesso de bancos relacionais e NoSQL, caches, filas e *streams*, *object storage*, compartilhamentos de arquivos, motores de busca, *data lakes*/*warehouses*; isolamento multi-tenant no armazenamento | DBS | DAT, CLD |
| *Hardening* de SO, servidores, estações, virtualização, EDR, MDM, *patching* de SO e *firmware*, IoT/embarcados, *secure boot*, sincronização de tempo | SYS | CLD, PAM |
| Segmentação e microssegmentação, *firewalls*, WAF, mitigação de DDoS, DNS (DNSSEC, registrador, *subdomain takeover*, CAA), autenticação de e-mail (SPF/DKIM/DMARC/MTA-STS), configuração TLS, HSTS e ciclo de vida de certificados, VPN/ZTNA, controle de saída (*egress*), redes sem fio, dispositivos de rede, superfície de ataque externa | NET | CLD, API, APP |
| Organização de contas cloud (*landing zone*), IAM de cloud e identidade de *workloads*, CSPM, serviços gerenciados, *serverless*, metadados de instância (ex.: IMDSv2), containers (imagem e *runtime*), Kubernetes, IaC (*scanning*, *state*, *drift*, *policy as code*), habilitação de logs de auditoria do provedor | CLD | NET, DSO, SCM, DET |
| SDLC seguro (SSDF), segurança de repositórios, *branch protection*, revisão de código obrigatória, *secret scanning* em repositórios, pipelines CI/CD, *runners*, uso de segredos no CI, ações/plugins de pipeline, acesso a *registries* de artefatos, separação de ambientes, integração de testes no pipeline | DSO | SCM, TST, DAT |
| Dependências OSS e de terceiros, SCA, *lockfiles*, *registries* privados/*proxies*, *dependency confusion*, *typosquatting*/*slopsquatting*, SBOM, VEX, proveniência (SLSA), assinatura e verificação de artefatos, origem e confiança de imagens base | SCM | DSO, CLD, AIS |
| Requisitos de *log*, proteção e retenção de *logs*, centralização/SIEM, engenharia de detecção (ATT&CK), monitoramento, inteligência de ameaças, resposta a incidentes, forense e preservação de evidências de incidente, comunicação de incidentes | DET | todos |
| *Backup*, restauração, RPO/RTO, análise de impacto no negócio (BIA), BCP/DRP, alta disponibilidade, resiliência a *ransomware*, exercícios de continuidade | RES | DET, DAT, TPR |
| Bases legais, minimização, finalidade, direitos dos titulares, registro de operações de tratamento, RIPD/DPIA, retenção de dados pessoais, transferências internacionais, consentimento e *cookies*, modelagem de ameaças de privacidade (LINDDUN), notificação de incidentes de privacidade | PRV | GOV, DAT, DET, AIS |
| Inventário e classificação de fornecedores, *due diligence*, cláusulas contratuais, subprocessadores, aplicações conectadas (consentimento OAuth de terceiros), acesso de MSP/MSSP, monitoramento contínuo, concentração e plano de saída | TPR | PRV, PAM, SCM, RES |
| Aplicações LLM, agentes, *prompt injection* direta e indireta, excesso de agência, permissões de ferramentas e servidores MCP, isolamento/*sandbox* de agentes, RAG e autorização de documentos, cadeia de suprimentos de modelos, avaliação e *red teaming* de IA, governança de IA, segurança de código gerado por IA | AIS | APP, API, SCM, PRV |
| Segurança física de instalações, *datacenters*, salas técnicas, controles ambientais, descarte físico de equipamentos | PHY | DAT, SYS, RES |
| Estratégia e programa de testes (SAST, DAST, IAST, SCA, *fuzzing*, *pentest*, *red/purple team*), programa de varredura contínua de vulnerabilidades e verificação de correções, dados de teste, reteste, auditoria e independência, gestão de evidências de teste | TST | todos |

Os estados, a força de evidência e o registro de evidências são definidos em `core/evidencias-estados.md`; o módulo TST define o **programa** de testes e auditoria que os aplica.

## 6. Estrutura obrigatória de um módulo

Todo módulo usa exatamente estes títulos de nível 2, nesta ordem (o validador `tools/validate_fortress.py` verifica):

```markdown
# MNN — Título do módulo

| Campo | Valor |
|---|---|
| ID | MNN |
| Código de requisitos | XXX |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: <papel> |
| Autor | <agente autor> |
| Revisor independente | <preenchido na integração> |
| Última atualização | AAAA-MM-DD |
| Escopo | <uma frase> |
| Dependências | <core/ e módulos> |

## Sumário
(lista de links para as seções)

## 1. Objetivo e escopo
## 2. Ameaças e riscos cobertos
## 3. Critérios de aplicabilidade
## 4. Requisitos obrigatórios
## 5. Recomendações condicionais
## 6. Procedimentos passo a passo
### 6.1 Secure Build
### 6.2 Assess & Harden
## 7. Ferramentas de verificação possíveis
## 8. Evidências esperadas
## 9. Critérios PASS/FAIL
## 10. Exceções e escalonamento
## 11. Riscos de implementação e rollback
## 12. Exemplos seguros e anti-padrões
## 13. Exemplo de atuação do agente
## 14. Referências oficiais
## 15. Relações com outros módulos
## 16. Histórico de alterações
```

Orientações por seção:

1. **Objetivo e escopo:** o que o módulo cobre, o que **não** cobre (com o módulo dono do tópico excluído) e tipos de sistema abrangidos.
2. **Ameaças e riscos cobertos:** tabela `Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam`. Use técnicas do MITRE ATT&CK/ATLAS, categorias STRIDE, CWE ou OWASP quando aplicável, citando o nome (IDs apenas quando houver certeza).
3. **Critérios de aplicabilidade:** quando o módulo se aplica, quando é `NOT_APPLICABLE` (com exemplo de justificativa aceitável) e como os perfis `P1`/`P2`/`P3` alteram a profundidade.
4. **Requisitos obrigatórios:** blocos no formato da seção 7, IDs `XXX-001` em diante, sem lacunas na numeração.
5. **Recomendações condicionais:** blocos no formato da seção 7, IDs `XXX-C01` em diante, com a condição de disparo no campo `Aplicabilidade`.
6. **Procedimentos passo a passo:** passos numerados para `SB` (6.1) e `AH` (6.2). Cada passo indica a classe de ação (`ACT-n`), o artefato produzido (template) e os **pontos de parada** marcados com `⛔ PARE` quando exigirem autorização humana.
7. **Ferramentas de verificação possíveis:** tabela `Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites`. Ferramentas são exemplos; o agente deve verificar disponibilidade e não pode instalar/executar nada fora do escopo autorizado.
8. **Evidências esperadas:** tabela `Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação`.
9. **Critérios PASS/FAIL:** regra de agregação do módulo (como o resultado dos requisitos compõe o resultado do domínio) e lista de falhas que **tipicamente** são `Crítico`/`Alto` neste domínio (orientação, não substituto da pontuação).
10. **Exceções e escalonamento:** o que pode ser excepcionado e com quais controles compensatórios, o que não pode, quem aprova (papel), quando escalar e para quem.
11. **Riscos de implementação e rollback:** tabela `Mudança | Risco operacional | Mitigação | Estratégia de rollback`.
12. **Exemplos seguros e anti-padrões:** pares "faça/não faça", com trechos curtos de código ou configuração quando úteis.
13. **Exemplo de atuação do agente:** um diálogo curto mostrando triagem, estados honestos, artefatos produzidos e um ponto de parada para autorização.
14. **Referências oficiais:** lista no formato da seção 10.
15. **Relações com outros módulos:** tabela `Módulo | Relação | Requisitos relacionados`.
16. **Histórico de alterações:** tabela `Versão | Data | Autor | Mudança`.

Extensão esperada: 450 a 900 linhas por módulo; 12 a 30 requisitos obrigatórios e 4 a 12 recomendações condicionais, conforme a amplitude do domínio. Qualidade e testabilidade valem mais que volume.

## 7. Formato de requisito

Cada requisito é um título de nível 4 seguido de campos em lista. **Cada campo ocupa uma linha** (linhas longas são permitidas); sublistas são permitidas se indentadas com dois espaços. Os nomes dos campos são fixos:

```markdown
#### IAM-001 — MFA resistente a phishing para acessos administrativos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com contas administrativas, consoles de gestão ou acesso remoto privilegiado.
- **Requisito:** Exigir MFA resistente a phishing (FIDO2/WebAuthn ou certificado em dispositivo gerenciado) para toda autenticação administrativa; proibir fallback para SMS ou voz nessas contas.
- **Verificação:** ACT-1: inspecionar a política do IdP e a lista de métodos habilitados para o grupo administrativo; ACT-3 (com T12, em homologação): tentar autenticar uma conta administrativa de teste apenas com senha e confirmar a recusa.
- **Evidência:** Export redigido da política de acesso condicional (E2); registro do teste negativo com data, ambiente e resultado (E3).
- **PASS:** Todas as contas administrativas exigem método resistente a phishing e o teste negativo foi recusado.
- **FAIL:** Qualquer conta administrativa autentica sem MFA, ou com SMS/voz/OTP como único segundo fator.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-63B-4; CISA Zero Trust Maturity Model v2.0 (Identity); OWASP ASVS 5.0 (Authentication)
```

Regras dos campos:
- **Título:** `#### XXX-NNN — Título` (obrigatório) ou `#### XXX-CNN — Título` (condicional), com travessão "—".
- **Nível:** `OBRIGATÓRIO` (só na seção 4) ou `CONDICIONAL` (só na seção 5).
- **Perfis:** subconjunto de `P1, P2, P3`.
- **Aplicabilidade:** condição objetiva. Em `CONDICIONAL`, é o gatilho que torna a recomendação esperada.
- **Requisito:** frase imperativa, específica e testável. Proibido: "garantir segurança", "usar boas práticas", "adequado" sem critério.
- **Verificação:** método com classe de ação explícita (`ACT-1`, `ACT-2` ou `ACT-3`); quando `ACT-3`, mencionar `T12` e preferência por não-produção.
- **Evidência:** o que é coletado e a força mínima (`E1`–`E3`).
- **PASS / FAIL:** critérios objetivos e mutuamente exclusivos. Quando houver estado intermediário relevante, descrevê-lo no campo `FAIL` como "PARTIAL quando...".
- **Gates:** um ou mais de `G0`–`G7`.
- **Referências:** citações curtas no formato da seção 10, separadas por ponto e vírgula.

**Bom requisito:** "Rejeitar no servidor qualquer requisição cujo `tenant_id` do recurso difira do `tenant_id` da sessão, retornando 404 e registrando evento `authz.denied`."
**Mau requisito:** "Garantir isolamento adequado entre clientes."

Recomendações condicionais (`CONDICIONAL`) que não forem adotadas quando o gatilho estiver presente exigem uma **decisão registrada** com justificativa (no `T04` ou no relatório), não necessariamente uma exceção formal. Requisitos `OBRIGATÓRIO` não atendidos exigem exceção formal (`T10`).

## 8. Regras de escrita

1. Instruções executáveis por um agente de IA: verbo no imperativo, alvo, critério e evidência.
2. Nada de slogans ("segurança em primeiro lugar") nem promessas de invulnerabilidade. Termos como "100% seguro", "à prova de invasão", "impenetrável" ou "blindagem total" só podem aparecer para dizer que a FORTRESS **não** os promete.
3. Separar claramente requisito obrigatório, recomendação e exemplo.
4. Declarar incerteza: quando a eficácia de um controle depende de contexto, dizer de quê.
5. Não duplicar requisitos de outro módulo dono (seção 5): referenciar o ID.
6. Todo procedimento que toque sistemas em execução indica a classe de ação e o ponto de parada.
7. Não reproduzir trechos extensos de normas protegidas por direitos (ex.: ISO/IEC): parafrasear e citar a seção.
8. Usar sumário (seção "Sumário") com links para as 16 seções.
9. Tabelas Markdown simples; evitar HTML.
10. O agente que usa a FORTRESS responde no idioma do usuário; os exemplos de diálogo podem estar em português.

## 9. Regras de segurança para exemplos

- Nunca usar segredos, chaves, *tokens* ou senhas reais. Use `<REDACTED>`, `EXAMPLE_ONLY` ou valores obviamente fictícios.
- Domínios de exemplo: `example.com`, `example.org`, `*.example`. IPs de documentação: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`.
- Dados pessoais de exemplo devem ser fictícios e mínimos.
- Não incluir *payloads* armados, *exploits* funcionais, instruções de evasão de detecção ou de persistência. Testes são descritos pela intenção, pelo sinal esperado e por PoC não destrutiva conceitual.
- Comandos de verificação devem ser de leitura ou estar claramente marcados com a classe de ação e o ambiente (ex.: "ACT-3, somente homologação, com T12").

## 10. Citação de referências

- No campo **Referências** dos requisitos: citação curta, ex.: `NIST CSF 2.0 (PR.AA)`, `OWASP ASVS 5.0 (Authorization)`, `CIS Controls v8.1 (6)`, `NIST SP 800-53 Rev. 5 (AC-6)`. Use identificadores de controle/seção apenas quando tiver certeza; caso contrário cite o documento e o tema.
- Na **seção 14** de cada módulo, cada referência em uma linha: `- <Nome e versão> — <publicador> — <URL oficial> — registro: REF-NNN` seguida de uma frase de aplicação no módulo. O estado de verificação (data, verificado ou não) mora **apenas** no registro central, para não haver versões divergentes entre módulos. Referência ausente do registro: `— registro: ausente (não verificado nesta construção)`.
- O registro consolidado e autoritativo de versões, URLs e datas de verificação é [references/REFERENCIAS.md](../references/REFERENCIAS.md). Divergência entre um módulo e o registro é tratada como defeito a corrigir.
- Nunca alegar conformidade ou certificação: mapeamentos são indicativos.

O catálogo base usado no início da construção (com versões "a confirmar") foi **substituído** pelo registro autoritativo [references/REFERENCIAS.md](../references/REFERENCIAS.md), que traz versão verificada, URL, data e estado de verificação de cada referência, e a lista de divergências encontradas. Não mantenha listas paralelas de versões nos módulos: cite o `REF-NNN`.

## 11. Autoverificação do autor

Antes de entregar um módulo, o autor:
1. Executa `python3 -I tools/validate_fortress.py --module modules/<arquivo>.md` a partir da raiz `FORTRESS/` e corrige todos os erros.
2. Confere que nenhum requisito duplica tópico de outro dono (seção 5).
3. Confere que cada requisito tem verificação com `ACT-n`, evidência com força mínima e critérios PASS/FAIL objetivos.
4. Confere que nenhum exemplo contém segredo, dado pessoal real ou *payload* armado.
5. Lista no retorno ao agente principal: premissas, incertezas, referências não verificadas e conflitos percebidos com outros módulos.

## 12. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-05 | Chief Security Architect | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Chief Security Architect | Catálogo base substituído pelo registro de referências; T12 formal para ACT-2 em P3; aprovador ≠ implementador em ACT-6; IDs locais de templates e DEC-; ACT-4 sem acionar sistemas remotos; proibições remetem à lista PRH completa (templates e revisão REV-A) |
