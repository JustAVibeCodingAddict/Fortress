# M11 — Cloud, containers, Kubernetes e infraestrutura como código

| Campo | Valor |
|---|---|
| ID | M11 |
| Código de requisitos | CLD |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Cloud & Infrastructure Security |
| Autor | Subagente Cloud & Infrastructure Security — instância Cloud/Kubernetes/IaC (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Segurança de contas/assinaturas/projetos cloud, IAM de cloud e de workloads, serverless, containers, Kubernetes e IaC em nuvem pública, privada ou híbrida. |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), M03, M04, M07, M08, M09, M10, M12, M13, M14, M15 |

## Sumário

1. [Objetivo e escopo](#1-objetivo-e-escopo)
2. [Ameaças e riscos cobertos](#2-ameaças-e-riscos-cobertos)
3. [Critérios de aplicabilidade](#3-critérios-de-aplicabilidade)
4. [Requisitos obrigatórios](#4-requisitos-obrigatórios)
5. [Recomendações condicionais](#5-recomendações-condicionais)
6. [Procedimentos passo a passo](#6-procedimentos-passo-a-passo)
7. [Ferramentas de verificação possíveis](#7-ferramentas-de-verificação-possíveis)
8. [Evidências esperadas](#8-evidências-esperadas)
9. [Critérios PASS/FAIL](#9-critérios-passfail)
10. [Exceções e escalonamento](#10-exceções-e-escalonamento)
11. [Riscos de implementação e rollback](#11-riscos-de-implementação-e-rollback)
12. [Exemplos seguros e anti-padrões](#12-exemplos-seguros-e-anti-padrões)
13. [Exemplo de atuação do agente](#13-exemplo-de-atuação-do-agente)
14. [Referências oficiais](#14-referências-oficiais)
15. [Relações com outros módulos](#15-relações-com-outros-módulos)
16. [Histórico de alterações](#16-histórico-de-alterações)

## 1. Objetivo e escopo

**Objetivo.** Definir os controles verificáveis para que ambientes em nuvem (AWS, Azure, GCP, nuvem privada ou híbrida), workloads em containers e *serverless*, clusters Kubernetes e a infraestrutura definida como código sejam criados e operados com menor privilégio, exposição mínima, configuração segura por padrão e mudança controlada.

**Cobre:**
- Modelo de responsabilidade compartilhada, organização de contas/assinaturas/projetos (*landing zone*), guardrails preventivos e detectivos, proteção da conta raiz/administrador global.
- IAM de cloud (políticas, *boundaries*, analisadores de acesso), identidade de *workloads* e federação OIDC a partir do CI, proteção de metadados de instância.
- Exposição pública de storage, snapshots, imagens e bancos gerenciados (configuração do recurso); criptografia por padrão no provedor.
- CSPM, habilitação de logs de auditoria do provedor no nível da organização.
- Construções de rede em cloud (VPC/VNet, SG/NSG, *private endpoints*), *serverless* e serviços gerenciados.
- Containers (imagem e *runtime*) e Kubernetes (plano de controle, RBAC, admissão, rede, segredos, nós, multi-tenancy).
- IaC: varredura, *policy as code*, *state*, *plan* aprovado, *drift*, módulos, tags/propriedade.

**Não cobre (módulo dono):**
- Princípios de segmentação, *firewall*, WAF, DNS, TLS e *egress*: M10. Aqui só as construções específicas de cloud.
- Proveniência de imagens base, SBOM, assinatura e verificação de artefatos: M13. Pipelines, *runners*, registries e uso de segredos no CI: M12.
- Cofres, KMS/HSM, ciclo de vida de chaves e rotação de segredos (política): M07. Aqui, a integração com Kubernetes/cloud.
- Contas privilegiadas, PAM, *break-glass*: M04. Ciclo de vida de identidades humanas e SSO: M03.
- Centralização de logs, detecção, anomalias de custo e *cryptomining*, resposta a incidentes: M14.
- Hardening de SO de nós/VMs: M09. *Object storage*, bancos e filas (controle de acesso interno): M08. Backup e DR: M15.
- Isolamento multi-tenant como arquitetura: M02 (aqui só a aplicação em clusters).

**Sistemas abrangidos:** contas cloud de qualquer provedor, VMs, funções, clusters gerenciados ou autogerenciados, repositórios de IaC (Terraform/OpenTofu, CloudFormation, Bicep, Pulumi, Helm, Kustomize, Ansible).

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Comprometimento da conta raiz/administrador global | Credencial do proprietário da conta sem MFA resistente a phishing é usada para criar acesso persistente (ATT&CK: Valid Accounts, Cloud Accounts) | Controle total do ambiente | CLD-002 |
| Privilégio excessivo em IAM de cloud | Política com ação e recurso `*` anexada a função de aplicação; escalada via `iam:PassRole` ou equivalente | Escalada de privilégio, movimento lateral | CLD-004, CLD-005 |
| Credencial de longa duração vazada | Chave de acesso estática de CI publicada em repositório ou log | Acesso persistente à conta | CLD-006 |
| Roubo de credenciais via metadados | SSRF em aplicação consulta o serviço de metadados e obtém credenciais da instância (CWE-918) | Acesso à conta com o papel da instância | CLD-007 |
| Exposição pública de dados | Bucket, snapshot ou imagem de VM compartilhados publicamente; banco com endpoint público | Vazamento de dados | CLD-009 |
| Desabilitação de auditoria | Atacante desliga trilha de auditoria para ocultar ações (ATT&CK: Impair Defenses) | Perda de visibilidade forense | CLD-008 |
| Má configuração não detectada | Ausência de CSPM; regra de rede aberta a `0.0.0.0/0` em porta administrativa | Exposição prolongada | CLD-010, CLD-011 |
| Função serverless superprivilegiada ou injetável | Função com papel amplo processa evento não validado e executa comando (injeção por eventos) | Execução com privilégios da função | CLD-012 |
| Fuga de container | Container `privileged` ou com socket do runtime montado permite acesso ao nó (ATT&CK: Escape to Host) | Comprometimento do nó e do cluster | CLD-013 |
| Imagem vulnerável ou excessiva | Imagem com shell, gerenciador de pacotes e CVE crítica conhecida | Execução remota, movimento lateral | CLD-013, CLD-014 |
| API server exposta ou RBAC frouxo | API do Kubernetes pública com autenticação anônima; aplicação com `cluster-admin` (OWASP Kubernetes Top 10) | Controle do cluster | CLD-015, CLD-016 |
| Workload sem restrição de rede/PSS | Pod comprometido alcança todos os outros pods e o endpoint de metadados | Movimento lateral | CLD-017, CLD-018 |
| Segredos expostos no cluster ou etcd | Secrets em base64 sem criptografia em repouso; etcd acessível sem mTLS | Vazamento de credenciais | CLD-019, CLD-020 |
| Nós e versões fora de suporte | Cluster em versão sem correções de segurança; kubelet com autenticação anônima | Exploração de CVE conhecida | CLD-021 |
| IaC insegura ou adulterada | Módulo de terceiros não fixado; *state* com segredos em bucket público; `apply` sem revisão | Infraestrutura insegura em escala, vazamento | CLD-022 a CLD-025 |
| Inventário e propriedade ausentes | Recurso sem dono e sem tag; ativo órfão exposto | Resposta lenta, ativos esquecidos | CLD-001 |

## 3. Critérios de aplicabilidade

**Aplica-se** quando houver qualquer conta/assinatura/projeto em provedor de nuvem, nuvem privada ou híbrida, containers em execução (inclusive Docker/Compose em VM), cluster Kubernetes (gerenciado ou não), funções *serverless* ou repositório de IaC.

**`NOT_APPLICABLE`** (exige justificativa factual verificável):
- Requisitos de Kubernetes (CLD-015 a CLD-021): não há cluster nem manifestos Kubernetes. Exemplo aceitável: "inventário T02 e busca no repositório confirmam ausência de cluster, Helm charts e manifestos; deploy é em PaaS sem Kubernetes".
- Requisitos de container: nenhum container em execução nem imagem construída.
- Requisitos de IaC: toda infraestrutura é criada manualmente. Isso não é `NOT_APPLICABLE` para o risco; registrar achado de ausência de IaC como recomendação e aplicar CLD-009 a CLD-011 por inspeção direta.
- Nuvem privada/*on-premises* sem cloud pública: requisitos específicos de provedor viram `NOT_APPLICABLE` somente quando o equivalente funcional não existir; caso contrário aplicar o equivalente (ex.: política central do hipervisor, trilha de auditoria da plataforma).

**Profundidade por perfil:**

| Perfil | Profundidade |
|---|---|
| `P1` | Conta única ou poucas contas. Controles fundamentais: MFA e proteção da conta raiz, sem chaves estáticas de CI, sem exposição pública não intencional, auditoria habilitada, IaC varrida se existir, container não-root. Verificação por inspeção (E2). Guardrails organizacionais podem ser reduzidos a uma verificação manual periódica. |
| `P2` | Separação por ambiente, guardrails preventivos na organização, CSPM contínuo, OIDC no CI, admission control em clusters, plan aprovado (G4), *drift* periódico. Controles de comportamento com E3 em homologação. |
| `P3` | *Landing zone* completa, SCPs/políticas de organização testadas, exceções por EXC com prazo, multi-tenancy com isolamento forte, CIS Benchmark em nós, runtime security, revisão independente de IaC crítica, verificação trimestral por E3. |

Premissa de partida sem informação: `P2`.

## 4. Requisitos obrigatórios

#### CLD-001 — Organização de contas, separação por ambiente, responsabilidade compartilhada e propriedade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo uso de provedor de nuvem (pública, privada ou híbrida).
- **Requisito:** Manter inventário de contas/assinaturas/projetos vinculado a uma organização única do provedor (AWS Organizations, Azure Management Groups, GCP Organization), com ambientes `prod` e não-`prod` em contas/assinaturas/projetos distintos (em `P1` com apenas uma conta, registrar a premissa e aplicar separação lógica por rede e IAM), documentar a matriz de responsabilidade compartilhada por tipo de serviço (IaaS, PaaS, SaaS, serverless) e exigir tags/labels de propriedade (`owner`, `env`, `data-class`) em todo recurso provisionado por IaC, com a política de tags aplicada por mecanismo que impeça criar recurso sem tag (AWS SCP com condição `aws:RequestTag`/`aws:TagKeys` ou regra AWS Config `required-tags`; Azure Policy; Org Policy/labels); AWS Tag Policy só padroniza valores e não é *enforcement*.
- **Verificação:** ACT-1: inspecionar o export da hierarquia da organização, a matriz de responsabilidade e a política de tags; ACT-2 (com autorização, credencial read-only): listar recursos sem as tags obrigatórias e contas fora da organização.
- **Evidência:** Export da hierarquia e do inventário T02 (E2); relatório de recursos sem tag com contagem (E2); matriz de responsabilidade (E1).
- **PASS:** Todas as contas estão na organização, `prod` está separado de não-`prod`, a matriz existe e recursos sem tag obrigatória são 0 ou têm EXC aprovada.
- **FAIL:** Conta fora da organização, `prod` compartilhando conta com `dev`/`test` sem EXC, ou matriz ausente. PARTIAL quando a separação existe mas há recursos sem propriedade identificável.
- **Gates:** G1, G4, G7
- **Referências:** NIST CSF 2.0 (ID.AM); CSA CCM v4 (Shared responsibility, IVS); AWS Well-Architected Security Pillar; Azure Cloud Adoption Framework (landing zone); Google Cloud security foundations blueprint

#### CLD-002 — Proteção da conta raiz e do administrador global do tenant
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda conta raiz (AWS), administrador global (Azure/Entra) ou super administrador (GCP/Workspace/Cloud Identity) e equivalentes em nuvem privada.
- **Requisito:** Exigir MFA resistente a phishing (FIDO2/WebAuthn) na conta raiz/global, sem chaves de acesso de longa duração associadas, com e-mail e telefone de recuperação em caixa de grupo controlada, uso restrito a tarefas que exigem a conta raiz e cada uso alertado e registrado; contas de emergência seguem o procedimento de *break-glass* de M04, preferindo, em contas-membro AWS, o gerenciamento centralizado de acesso raiz do AWS Organizations (remoção das credenciais raiz das contas-membro), e o dia a dia usa identidades federadas com privilégio mínimo (ver M03 e M04).
- **Verificação:** ACT-1: inspecionar relatório de credenciais da conta raiz (existência de chaves, MFA, último uso) e a regra de alerta de uso da raiz; ACT-3 (com T12, em conta de teste/sandbox): confirmar que o login raiz sem o segundo fator resistente a phishing é recusado.
- **Evidência:** Relatório de credenciais/export de métodos de autenticação redigido (E2); regra de alerta e teste de disparo (E3 em `P2`/`P3`).
- **PASS:** MFA resistente a phishing ativo, zero chaves na conta raiz, alerta de uso configurado e testado.
- **FAIL:** Raiz sem MFA, com chave de acesso ativa ou sem alerta de uso. PARTIAL quando MFA é TOTP e não FIDO2 (P1: aceitável com EXC e prazo; P2/P3: FAIL).
- **Gates:** G1, G6, G7
- **Referências:** CIS Benchmarks (AWS/Azure/GCP Foundations, seção de IAM); NIST SP 800-63B-4; CISA Zero Trust Maturity Model v2.0 (Identity); AWS root user best practices; Microsoft Entra emergency access guidance

#### CLD-003 — Guardrails preventivos na organização
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com mais de uma conta/assinatura/projeto ou com ambientes `prod` e não-`prod`.
- **Requisito:** Aplicar no nível da organização guardrails preventivos versionados em IaC (AWS SCPs/RCPs, Azure Policy com efeito `Deny` em Management Groups, GCP Organization Policies) que, no mínimo: restrinjam regiões permitidas quando houver requisito de residência, bloqueiem a criação de chaves de acesso de longa duração para usuários, bloqueiem acesso público a storage, impeçam desativar auditoria, GuardDuty/Defender/SCC e os guardrails, e impeçam remoção da conta da organização; implantar primeiro em modo de auditoria/OU de teste e promover por fases. Aplicar guardrail que possa interromper workloads é ⛔ PARE (ACT-6, T07 e T08).
- **Verificação:** ACT-1: inspecionar as políticas e seus anexos (alvo, efeito, exclusões) no repositório de IaC e no export do provedor; ACT-3 (com T12, em conta/assinatura/projeto de teste): tentar uma ação proibida (criar bucket público, desativar a trilha) e confirmar a negação.
- **Evidência:** Export das políticas com alvos (E2); registro do teste negativo com data, conta e mensagem de negação (E3).
- **PASS:** Guardrails mínimos presentes, aplicados às OUs/grupos de produção e negação comprovada em teste.
- **FAIL:** Ausência de guardrail preventivo mínimo ou sem teste de negação. PARTIAL quando guardrails existem apenas como alerta (detectivo) sem efeito `Deny`.
- **Gates:** G1, G4, G6
- **Referências:** AWS Organizations SCP documentation; Azure Policy and Management Groups documentation; GCP Organization Policy Service documentation; NIST SP 800-53 Rev. 5 (AC-6, CM-6); CSA CCM v4 (IAM, IVS)

#### CLD-004 — Menor privilégio em IAM de cloud sem curingas em ações e recursos sensíveis
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda política, papel, *role assignment* ou *binding* de IAM de cloud, de humanos e de workloads.
- **Requisito:** Definir políticas com ações e recursos explícitos; proibir `Action: *`, `Resource: *` combinados e curingas de serviço (`iam:*`, `*:*`, `Owner`/`Contributor`/`roles/owner`/`roles/editor` em escopo de assinatura/projeto/organização para workloads) em ações de IAM, KMS, segredos, storage e logs; condicionar acesso com `Condition`/ABAC (tags, VPC, MFA) quando disponível; exigir papéis separados por ambiente e por função; remover permissões não usadas com base em análise de uso (último acesso).
- **Verificação:** ACT-1: inspecionar políticas anexadas e *bindings* (IaC e export) e executar análise estática de políticas (ex.: Parliament, Cloudsplaining, IAM Recommender, Access Advisor); ACT-2 (com autorização): listar entidades com privilégio administrativo e permissões sem uso há 90 dias.
- **Evidência:** Saída da análise de políticas redigida (E2); lista de entidades administrativas com justificativa e dono (E2).
- **PASS:** Nenhuma política de workload com curinga em ação+recurso sensíveis; administradores listados, justificados e com MFA; permissões sem uso tratadas ou com EXC.
- **FAIL:** Qualquer identidade de workload com administração ampla ou curinga em IAM/KMS/segredos sem EXC. PARTIAL quando há curingas apenas em ações de leitura de recursos não sensíveis, justificados.
- **Gates:** G1, G4, G6, G7
- **Referências:** CIS Benchmarks (cloud Foundations, IAM); NIST SP 800-53 Rev. 5 (AC-6); OWASP Non-Human Identities Top 10 (2025); AWS IAM best practices; Azure RBAC best practices; GCP IAM recommender documentation

#### CLD-005 — Boundaries, analisadores de acesso e prevenção de escalada de privilégio
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Ambientes em que equipes ou pipelines podem criar papéis, políticas ou atribuições de IAM.
- **Requisito:** Impor *permission boundaries* (AWS), *deny assignments*/PIM (Azure) ou IAM Deny/condições (GCP) a quem cria identidades de workload e a papéis de pipeline; restringir `iam:PassRole`, `Microsoft.Authorization/roleAssignments/write`, `iam.serviceAccounts.actAs`, `setIamPolicy` e equivalentes a recursos e papéis nominados; habilitar analisador de acesso externo (IAM Access Analyzer, CIEM do Microsoft Defender for Cloud — o Entra permissions management foi retirado em 2025 —, Policy Analyzer); exigir `ExternalId` ou condição equivalente (`sts:ExternalId`, `aws:SourceAccount`/`aws:SourceArn`) em papéis assumíveis por terceiros (SaaS de monitoramento, MSP), contra *confused deputy* e tratar achados de acesso entre contas/público em até o SLA de [risco-excecoes.md](../core/risco-excecoes.md).
- **Verificação:** ACT-1: inspecionar *boundaries*, restrições nas permissões de escalada e configuração do analisador; ACT-3 (com T12, em conta de teste): com uma identidade de pipeline de teste, tentar criar um papel mais permissivo que o próprio e confirmar a negação.
- **Evidência:** Export de *boundaries*/condições e do analisador com achados abertos (E2); registro do teste negativo (E3).
- **PASS:** Escalada por criação/atribuição de papel negada em teste e achados externos/públicos abertos dentro do SLA.
- **FAIL:** Identidade de pipeline ou desenvolvedor consegue conceder a si mesma privilégio superior, ou analisador ausente. PARTIAL quando a restrição existe sem teste negativo.
- **Gates:** G1, G4, G6
- **Referências:** NIST SP 800-53 Rev. 5 (AC-5, AC-6); MITRE ATT&CK (Privilege Escalation, Cloud Accounts); AWS IAM Access Analyzer documentation; CIS Benchmarks (cloud Foundations)

#### CLD-006 — Identidade de workload e federação OIDC sem credenciais de longa duração
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Pipelines de CI/CD, aplicações em VMs, containers, funções e clusters que acessam APIs do provedor.
- **Requisito:** Autenticar o CI no provedor por federação OIDC (GitHub Actions/GitLab CI com *workload identity federation*; IAM Roles Anywhere é alternativa por certificado X.509, não OIDC) com papel de privilégio mínimo por repositório/ambiente e condição restrita às claims `sub`, `aud` e ao *branch*/ambiente de produção; usar identidade gerenciada do provedor (papel de instância, Managed Identity, Workload Identity, IRSA/EKS Pod Identity) nos workloads; proibir chaves estáticas e *service account keys* exportadas, com credenciais temporárias de curta duração (valor de referência FORTRESS: até 1 hora, ajustável por política documentada para *builds* longos e encadeamento de papéis), e registrar EXC com prazo para qualquer exceção legada. Rotacionar credenciais de workload em produção é ⛔ PARE (ACT-6, T07 e T08). A gestão de segredos em si é de M07 e o uso no CI é de M12.
- **Verificação:** ACT-1: inspecionar *trust policies*/federações (condições `sub`/`aud`) e listar chaves estáticas e *service account keys* ativas; ACT-2 (com autorização): relatório de credenciais por idade e último uso.
- **Evidência:** Export das *trust policies* redigido (E2); relatório de chaves estáticas ativas com 0 ou EXC (E2); execução de CI com `AssumeRole`/token federado sem segredo no repositório (E2).
- **PASS:** CI e workloads usam credenciais temporárias via federação/identidade gerenciada, a condição `sub` restringe repositório e ambiente, e não há chave estática ativa sem EXC; duração das credenciais dentro do valor de referência ou da política documentada.
- **FAIL:** Chave de acesso estática no CI ou em workload sem EXC, ou *trust policy* aceitando qualquer repositório/`sub: *`. PARTIAL quando há federação mas a condição `sub` é ampla.
- **Gates:** G3, G4, G6, G7
- **Referências:** OWASP Non-Human Identities Top 10 (2025); NIST SP 800-53 Rev. 5 (IA-5, AC-6); GitHub Actions OpenID Connect hardening guide; AWS IAM roles for OIDC; GCP Workload Identity Federation; Azure workload identity federation

#### CLD-007 — Proteção do serviço de metadados de instância
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** VMs e nós de cluster em nuvem com serviço de metadados (EC2 IMDS, Azure IMDS, GCE metadata server) e equivalentes em nuvem privada.
- **Requisito:** Exigir IMDSv2 (sessão por token, `HttpTokens=required`) e limite de saltos `HttpPutResponseHopLimit=1` em novas VMs e nós AWS, com proteção equivalente por provedor: Azure (o cabeçalho `Metadata: true` é obrigatório por projeto, não é controle configurável; restringir o acesso de pods e usar Managed Identity/Workload Identity) e GCP (`v1` é o endpoint atual; desabilitar apenas os endpoints legados `v0.1`/`v1beta1` via `disable-legacy-endpoints` e usar Workload Identity); critério objetivo: o pod não obtém credenciais do nó, liberando explicitamente o servidor de metadados do GKE Workload Identity (169.254.169.254) e, sob *default deny* de egresso (CLD-018), o agente do EKS Pod Identity (169.254.170.23); usar identidade de workload por pod em vez do papel do nó (ver CLD-018); aplicar por guardrail (CLD-003) ou política que negue instâncias sem IMDSv2.
- **Verificação:** ACT-1: inspecionar templates de IaC e configuração de instâncias/launch templates/grupos de nós; ACT-2 (com autorização): listar instâncias com IMDSv1 habilitado; ACT-3 (com T12, em ambiente de teste): de um pod de teste, tentar alcançar o endereço de metadados e confirmar o bloqueio.
- **Evidência:** Saída da listagem de instâncias com `HttpTokens` (E2); registro do teste negativo de pod (E3 em `P2`/`P3`).
- **PASS:** Nenhuma instância com IMDSv1 sem EXC e pods que não obtêm credenciais do nó (mantido o acesso legítimo do Workload Identity/Pod Identity).
- **FAIL:** Instância de produção com IMDSv1 ativo, ou pod que alcança credenciais do nó. PARTIAL quando o padrão de novas instâncias é seguro mas há instâncias legadas listadas com plano.
- **Gates:** G4, G6, G7
- **Referências:** AWS EC2 IMDSv2 documentation; Azure Instance Metadata Service documentation; GCP metadata server documentation; MITRE ATT&CK (Cloud Instance Metadata API); CWE-918

#### CLD-008 — Logs de auditoria do provedor habilitados na organização e protegidos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda conta/assinatura/projeto, incluindo contas sem uso aparente e todas as regiões.
- **Requisito:** Habilitar a trilha de eventos de gerenciamento em todas as contas e regiões (AWS CloudTrail em trilha organizacional multirregião, Azure Activity Log e logs de diagnóstico, GCP Cloud Audit Logs Admin Activity e Data Access para serviços sensíveis) e eventos de dados para storage e segredos sensíveis em `P2`/`P3`; entregar a destino de conta separada com versão/imutabilidade e validação de integridade, restringir a quem pode alterar, apagar ou desabilitar a trilha (guardrail de CLD-003) e alertar sobre qualquer alteração na configuração de auditoria. Centralização, retenção, SIEM e detecção são de M14.
- **Verificação:** ACT-1: inspecionar a configuração da trilha, o destino e as políticas de acesso; ACT-2 (com autorização): listar contas/regiões sem trilha ativa e confirmar validação de integridade; ACT-3 (com T12, em conta de teste): tentar desabilitar a trilha com identidade não privilegiada e confirmar a negação e o alerta.
- **Evidência:** Export da configuração das trilhas e do destino (E2); lista de cobertura por conta/região (E2); registro do teste negativo (E3 em `P2`/`P3`).
- **PASS:** Cobertura de 100% das contas e das regiões habilitadas (ou regiões não usadas bloqueadas por guardrail, CLD-003), destino protegido e alteração de auditoria alertada.
- **FAIL:** Conta ou região sem auditoria, destino gravável pela própria conta de workload, ou ausência de alerta de desativação. PARTIAL quando há trilha mas sem proteção de integridade ou sem eventos de dados em recursos sensíveis (`P2`/`P3`).
- **Gates:** G1, G4, G7
- **Referências:** CIS Benchmarks (cloud Foundations, Logging); NIST SP 800-53 Rev. 5 (AU-2, AU-9, AU-12); NIST SP 800-92; CSA CCM v4 (LOG); MITRE ATT&CK (Impair Defenses)

#### CLD-009 — Sem exposição pública não intencional e criptografia por padrão
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Storage de objetos/arquivos/blocos, snapshots, imagens de VM e de container, bancos e filas gerenciados, chaves de API e endpoints de serviços gerenciados.
- **Requisito:** Bloquear acesso público no nível da conta/organização (S3 Block Public Access, Azure `allowBlobPublicAccess=false`, GCP `storage.publicAccessPrevention`/`iam.allowedPolicyMemberDomains`), manter snapshots, AMIs/imagens e registries privados, exigir que bancos e caches gerenciados não tenham endpoint público (acesso por *private endpoint*/VPC), habilitar criptografia em repouso e em trânsito por padrão (chaves gerenciadas pelo provedor em `P1`; chaves gerenciadas pelo cliente em KMS para dados classificados em `P2`/`P3`, ver M07) e manter lista de exposições públicas intencionais com dono e justificativa (ex.: *bucket* de site estático). Configuração interna de bancos e storage é de M08.
- **Verificação:** ACT-1: inspecionar configurações em IaC e a política de organização; ACT-2 (com autorização, credencial read-only): listar recursos com acesso público, snapshots/imagens compartilhados e bancos com endpoint público; ACT-3 (com T12): tentar leitura anônima de um objeto de teste e confirmar a negação.
- **Evidência:** Saída de listagem de exposições (CSPM/CLI) redigida (E2); lista de exposições intencionais aprovadas (E1); teste anônimo negativo (E3 em `P2`/`P3`).
- **PASS:** Nenhum recurso público fora da lista aprovada, bloqueio ativo na organização e criptografia habilitada em 100% dos recursos de dados.
- **FAIL:** Qualquer bucket, snapshot, imagem ou banco acessível publicamente sem aprovação, ou recurso de dados sem criptografia. Exposição de dados reais é severidade `Crítico` provável e aciona M14 (incidente suspeito).
- **Gates:** G1, G4, G6, G7
- **Referências:** CIS Benchmarks (cloud Foundations, Storage); OWASP Cloud-Native Application Security Top 10; NIST SP 800-53 Rev. 5 (SC-28, AC-3); CSA CCM v4 (DSP, CEK); MITRE ATT&CK (Data from Cloud Storage)

#### CLD-010 — CSPM contínuo e tratamento de achados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda conta/assinatura/projeto em produção; em `P1`, execução periódica manual é aceita.
- **Requisito:** Executar avaliação de postura contra um *benchmark* nomeado (CIS Foundations do provedor ou padrão equivalente) com cobertura de todas as contas, por serviço nativo (AWS Security Hub/Config, Microsoft Defender for Cloud/Azure Policy, GCP Security Command Center) ou ferramenta de código aberto (Prowler, ScoutSuite, Steampipe); em `P1` mensalmente, em `P2`/`P3` de forma contínua com alerta; atribuir dono por achado e tratar `Crítico`/`Alto` nos SLAs de [risco-excecoes.md](../core/risco-excecoes.md), com EXC para o que não for corrigido.
- **Verificação:** ACT-1: inspecionar configuração do CSPM, contas cobertas e *benchmark*; ACT-2 (com autorização, credencial read-only): executar varredura de postura e comparar com o relatório do CSPM.
- **Evidência:** Relatório da última avaliação com data e escopo (E2); painel/lista de achados abertos com dono e idade (E2).
- **PASS:** 100% das contas cobertas, avaliação dentro da frequência do perfil e nenhum `Crítico`/`Alto` fora do SLA sem EXC.
- **FAIL:** Contas sem cobertura, avaliação vencida, ou `Crítico`/`Alto` fora do SLA sem EXC. PARTIAL quando a cobertura é parcial com plano datado.
- **Gates:** G1, G7
- **Referências:** NIST CSF 2.0 (ID.RA, DE.CM); CIS Benchmarks (cloud Foundations); CSA CCM v4 (AIS, CCC); NIST SP 800-53 Rev. 5 (CA-7, RA-5)

#### CLD-011 — Construções de rede em cloud: grupos de segurança, *private endpoints* e sub-redes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** VPC/VNet, grupos de segurança/NSG/regras de firewall do provedor, gateways e conectividade a serviços gerenciados.
- **Requisito:** Proibir regras de entrada `0.0.0.0/0` (e `::/0`) para portas administrativas (SSH 22, RDP 3389, bancos, `kubelet` 10250, etcd 2379-2380, painéis) e reduzir regras de grupo de segurança padrão a negar tudo; manter workloads e bancos em sub-redes privadas, expor serviços por balanceador/WAF (M10), usar *private endpoints*/PrivateLink/Private Service Connect para serviços gerenciados em `P2`/`P3`, habilitar logs de fluxo (VPC Flow Logs/NSG flow logs) em sub-redes de produção e administrar acesso por sessão gerenciada (SSM/Bastion/IAP) sem portas abertas. Alterar regras de rede em produção que possam cortar tráfego é ⛔ PARE (ACT-6, T07 e T08). Princípios de segmentação e egress são de M10.
- **Verificação:** ACT-1: inspecionar IaC e regras de rede; ACT-2 (com autorização): listar regras com origem aberta em portas administrativas e recursos com IP público; ACT-3 (com T12, somente homologação): confirmar que a porta administrativa de uma VM de teste não é alcançável pela internet.
- **Evidência:** Listagem de regras abertas e de IPs públicos (E2); teste de alcance negativo (E3 em `P2`/`P3`).
- **PASS:** Nenhuma porta administrativa ou de dados aberta à internet sem EXC e serviços de dados sem IP público.
- **FAIL:** Porta administrativa ou de banco aberta a `0.0.0.0/0` sem EXC. PARTIAL quando a regra aberta está restrita a faixa de escritório documentada mas sem alternativa de acesso gerenciado.
- **Gates:** G1, G4, G6, G7
- **Referências:** CIS Benchmarks (cloud Foundations, Networking); NIST SP 800-53 Rev. 5 (SC-7); CSA CCM v4 (IVS); AWS VPC security best practices; Azure network security best practices

#### CLD-012 — *Serverless* e serviços gerenciados: permissões por função, segredos e eventos não confiáveis
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Funções (Lambda, Azure Functions, Cloud Functions/Run), *workflows*, *containers* gerenciados sem servidor e serviços PaaS que processam eventos.
- **Requisito:** Atribuir a cada função um papel próprio com permissões somente para os recursos que acessa (sem papel compartilhado entre funções de domínios distintos); obter segredos do cofre/serviço de segredos em tempo de execução, nunca em variáveis de ambiente em texto claro versionadas no IaC; tratar todo campo de evento (fila, objeto, HTTP, e-mail) como entrada não confiável com validação de esquema antes do uso (injeção por eventos, ver M05 e M06); definir limite de concorrência, tempo e memória; restringir *triggers* e invocação por identidade (autenticação no gateway) e manter *runtimes* em versão suportada.
- **Verificação:** ACT-1: inspecionar IaC de funções (papéis, variáveis, *triggers*, autenticação) e o código do manipulador de eventos; ACT-3 (com T12, em homologação): invocar a função com evento malformado de teste e confirmar rejeição e ausência de acesso a recursos fora do escopo.
- **Evidência:** Export das políticas por função e do mapa de segredos (E2); registro do teste de evento malformado (E3 em `P2`/`P3`).
- **PASS:** Papel por função com menor privilégio, sem segredos em texto claro, eventos validados e invocação autenticada.
- **FAIL:** Papel compartilhado administrativo, segredo em variável de ambiente versionada, ou *trigger* público sem autenticação não justificado. PARTIAL quando a validação de evento existe só em parte das funções.
- **Gates:** G2, G4, G6
- **Referências:** OWASP Serverless Top 10; OWASP Cloud-Native Application Security Top 10; NIST SP 800-53 Rev. 5 (AC-6, SI-10); AWS Well-Architected Serverless Lens; CIS Benchmarks (cloud Foundations)

#### CLD-013 — Imagens de container mínimas e execução sem privilégios
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda imagem construída ou implantada pela organização, inclusive Docker/Compose em VM.
- **Requisito:** Construir imagens a partir de base mínima (distroless, *scratch* ou equivalente com shell e gerenciador de pacotes removidos quando viável), com *build* multiestágio e sem ferramentas de *build*; executar como usuário não-root (UID ≥ 1000, `USER` explícito), com sistema de arquivos raiz somente leitura, `allowPrivilegeEscalation: false`, todas as *capabilities* removidas (`drop: ["ALL"]`, adicionando só as necessárias), perfil `seccomp` `RuntimeDefault`, sem `privileged`, sem `hostPID`/`hostNetwork`/`hostIPC`, sem montagem do socket do runtime (`/var/run/docker.sock`) e sem `hostPath` gravável; fixar a imagem por *digest* em produção. Proveniência da imagem base é de M13; controle de registries é de M12.
- **Verificação:** ACT-1: inspecionar Dockerfiles, manifestos e configuração de runtime; ACT-2: varrer a configuração das imagens e dos manifestos (Trivy config, Dockle, Polaris, kubescape); ACT-3 (com T12, em homologação): tentar gravar no sistema de arquivos raiz e escalar privilégio no container de teste e confirmar a negação.
- **Evidência:** Saída da varredura de configuração (E2); registro do teste negativo (E3 em `P2`/`P3`).
- **PASS:** Imagens de produção rodam como não-root, com rootfs somente leitura, sem `privileged`, sem socket montado e com *capabilities* removidas, ou com EXC.
- **FAIL:** Container de produção `privileged`, como root sem EXC, ou com socket do runtime montado. PARTIAL quando rootfs é gravável com justificativa técnica e diretórios temporários específicos.
- **Gates:** G3, G4, G6
- **Referências:** NIST SP 800-190; CIS Docker Benchmark; Docker security documentation; Kubernetes Pod Security Standards (restricted); OWASP Docker Security Cheat Sheet

#### CLD-014 — Varredura de imagens e de configuração no build e no registry
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda imagem de container promovida a homologação ou produção.
- **Requisito:** Varrer cada imagem por vulnerabilidades conhecidas e por segredos embutidos no *build* (Trivy, Grype, Clair ou equivalente) e aplicar o limiar de bloqueio de promoção e a cadência de revarredura contínua definidos em SCM-003 e SCM-017 (M13, donos do limiar e da cadência) e em G3-3 de [gates.md](../core/gates.md), sem valores próprios aqui; reconstruir imagens afetadas; manter *tags* imutáveis em produção.
- **Verificação:** ACT-1: inspecionar a etapa de varredura no pipeline, o limiar de bloqueio e a configuração do registry; ACT-2: executar varredura local de uma imagem de produção e comparar com o relatório do pipeline.
- **Evidência:** Relatório da varredura por imagem com data e versão da base (E2); registro de bloqueio de promoção ou de EXC (E2).
- **PASS:** Etapa de varredura obrigatória, limiar de SCM-003 aplicado, varredura contínua dentro da cadência de SCM-017 e nenhuma imagem de produção acima do limiar sem EXC.
- **FAIL:** Imagem em produção sem varredura recente, ou acima do limiar de SCM-003 sem EXC. PARTIAL quando a varredura existe mas é apenas informativa (sem bloqueio).
- **Gates:** G3, G6, G7
- **Referências:** NIST SP 800-190; CISA Known Exploited Vulnerabilities Catalog; OWASP Docker Security Cheat Sheet; CIS Controls v8.1 (7); NIST SP 800-53 Rev. 5 (RA-5)

#### CLD-015 — API server do Kubernetes privado e autenticado
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Clusters Kubernetes gerenciados (EKS, AKS, GKE) ou autogerenciados.
- **Requisito:** Restringir a autenticação anônima (`--anonymous-auth=false` quando o controle da flag é do operador; em K8s ≥ 1.31 preferir `AuthenticationConfiguration` com anônimo limitado a `/healthz`, `/livez`, `/readyz`; em gerenciado, o que o provedor expõe), aceitando apenas os *bindings* padrão de descoberta/saúde (`system:public-info-viewer`, `system:discovery`) e proibindo qualquer outro *binding* para `system:anonymous`/`system:unauthenticated`, exigir autenticação por IdP corporativo (OIDC) ou identidade do provedor com MFA para humanos, restringir o endpoint do API server a rede privada ou a faixas autorizadas (endpoint público somente com lista de CIDRs de origem, aprovada por EXC em `P3`), usar TLS e `authorization-mode=Node,RBAC`, proibir `AlwaysAllow`, e impedir acesso de contas compartilhadas e de *tokens* estáticos de longa duração.
- **Verificação:** ACT-1: inspecionar configuração do cluster (IaC, console, `kube-apiserver` flags quando autogerenciado) e *bindings* anônimos; ACT-2 (com autorização escrita e credencial de leitura): `kubectl auth can-i --list --as=system:anonymous` e verificar o acesso ao endpoint sem credenciais com no máximo 3 requisições a partir de rede externa de teste e confirmar `401`/`403` ou inacessibilidade.
- **Evidência:** Export da configuração do endpoint e dos métodos de autenticação (E2); resultado do teste sem credenciais (E3 em `P2`/`P3`).
- **PASS:** Endpoint privado ou restrito por CIDR, anônimo limitado aos *bindings* padrão de saúde/descoberta, autenticação por IdP e RBAC ativo.
- **FAIL:** API server acessível da internet sem restrição de origem, acesso anônimo além dos *bindings* padrão de saúde/descoberta, ou `AlwaysAllow`. PARTIAL quando o endpoint é público restrito por CIDR amplo (ex.: `/8`).
- **Gates:** G1, G4, G6, G7
- **Referências:** CIS Kubernetes Benchmark (Control Plane Configuration); OWASP Kubernetes Top 10; NIST SP 800-190; Kubernetes documentation (Controlling Access to the Kubernetes API); NIST SP 800-53 Rev. 5 (AC-3, IA-2)

#### CLD-016 — RBAC mínimo e tokens de *service account*
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo cluster Kubernetes.
- **Requisito:** Conceder papéis por *namespace* com `Role`/`RoleBinding`, restringir `ClusterRoleBinding` a administradores nominados via grupo do IdP, proibir `cluster-admin` para aplicações e *service accounts* de workload, proibir curingas (`*`) em `verbs`, `resources` e `apiGroups`, bloquear os verbos `escalate`, `bind`, `impersonate` e o acesso a `secrets` e `pods/exec` salvo justificativa, criar *service account* dedicada por aplicação e definir `automountServiceAccountToken: false` em pods e SAs que não chamam a API do cluster; usar tokens projetados de curta duração (*bound service account tokens*).
- **Verificação:** ACT-1: analisar *exports* de `ClusterRoleBinding`/`RoleBinding` fornecidos pelo usuário com `rbac-tool`, KubiScan ou kubescape; ACT-2 (com autorização escrita, `AUT-`, e credencial de leitura): consulta direta ao cluster, inclusive `kubectl auth can-i --list`; ACT-3 (com T12, em homologação): com a *service account* de uma aplicação de teste, tentar listar `secrets` do cluster e confirmar a negação.
- **Evidência:** Lista de *bindings* privilegiados com dono e justificativa (E2); relatório de curingas e de pods com `automountServiceAccountToken` ativo desnecessário (E2); teste negativo (E3 em `P2`/`P3`).
- **PASS:** Nenhuma aplicação com `cluster-admin` ou curingas, *automount* desligado onde não necessário e administradores nominados.
- **FAIL:** Aplicação ou *service account* padrão com `cluster-admin`, ou papéis com curingas sem EXC. PARTIAL quando há papéis amplos apenas em *namespaces* de plataforma, documentados.
- **Gates:** G1, G4, G6, G7
- **Referências:** CIS Kubernetes Benchmark (RBAC and Service Accounts); OWASP Kubernetes Top 10; Kubernetes documentation (RBAC Good Practices); NIST SP 800-53 Rev. 5 (AC-6)

#### CLD-017 — Pod Security Standards `restricted` com admission control
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo cluster Kubernetes.
- **Requisito:** Aplicar Pod Security Admission com perfil `restricted` (`enforce`) nos *namespaces* de aplicação, `baseline` no mínimo em *namespaces* de plataforma com EXC para o que exigir `privileged`; em `P2`/`P3`, instalar controlador de admissão por política (OPA Gatekeeper ou Kyverno) com regras que exijam: imagens de registries autorizados (ver M12), *digest* nos *namespaces* de produção (*tag* não `latest` apenas em não produção), `resources.limits`, não-root, rootfs somente leitura, ausência de `hostPath`/`hostNetwork`/`privileged` e rótulos de propriedade; implantar as políticas primeiro em modo `audit`/`warn` e só então `enforce`. Passar para `enforce` em cluster de produção é ⛔ PARE (ACT-6, T07 e T08).
- **Verificação:** ACT-1: inspecionar rótulos `pod-security.kubernetes.io/*` dos *namespaces* e as políticas de admissão; ACT-3 (com T12, em homologação): tentar criar pod `privileged` e pod com `hostPath` e confirmar a rejeição pelo admission control.
- **Evidência:** Export dos rótulos de *namespace* e das políticas (E2); registro das criações negadas com mensagem de rejeição (E3).
- **PASS:** `restricted` em `enforce` nos *namespaces* de aplicação (ou EXC) e rejeição comprovada de pods inseguros; em `P2`/`P3`, políticas de admissão em `enforce`.
- **FAIL:** *Namespaces* de aplicação sem PSS ou em `privileged` sem EXC. PARTIAL quando o PSS está em `warn`/`audit` e ainda não em `enforce`, com data de transição.
- **Gates:** G4, G6, G7
- **Referências:** Kubernetes Pod Security Standards; CIS Kubernetes Benchmark (Pod Security); NIST SP 800-190; OPA Gatekeeper documentation; Kyverno documentation; OWASP Kubernetes Top 10

#### CLD-018 — NetworkPolicy com *default deny*
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Clusters cujo CNI suporta NetworkPolicy (Calico, Cilium, e equivalentes gerenciados); se o CNI não suportar, a lacuna é um achado.
- **Requisito:** Aplicar NetworkPolicy *default deny* de ingresso e egresso em cada *namespace* de aplicação, com liberações explícitas por rótulo (DNS, observabilidade, dependências nominais), bloquear egress dos pods para o endereço de metadados do nó (ver CLD-007) e para a API do cluster quando desnecessário, e testar a política antes da ativação em produção. Ativar *default deny* em produção pode interromper tráfego e é ⛔ PARE (ACT-6, T07 e T08): validar em homologação com fluxo de dados mapeado (T02) e aplicar por *namespace* com *rollback* preparado. Princípios de segmentação são de M10.
- **Verificação:** ACT-1: listar NetworkPolicies por *namespace* e identificar *namespaces* sem política; ACT-3 (com T12, em homologação): de um pod de teste, tentar conexão a um serviço não autorizado em outro *namespace* e confirmar o bloqueio, e confirmar que a conexão autorizada funciona.
- **Evidência:** Lista de *namespaces* e políticas (E2); resultado do teste positivo e negativo de conectividade (E3).
- **PASS:** Todo *namespace* de aplicação com *default deny* e conexão não autorizada bloqueada sem quebrar os fluxos autorizados.
- **FAIL:** *Namespace* de aplicação sem NetworkPolicy ou CNI sem suporte, sem EXC. PARTIAL quando só há *default deny* de ingresso, sem egresso, com plano.
- **Gates:** G4, G6, G7
- **Referências:** Kubernetes documentation (Network Policies); CIS Kubernetes Benchmark (Policies); NIST SP 800-190; NIST SP 800-207; OWASP Kubernetes Top 10

#### CLD-019 — *Secrets* do Kubernetes criptografados em repouso e segredos externos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo cluster Kubernetes que armazena `Secret`.
- **Requisito:** Habilitar criptografia em repouso dos recursos `secrets` no etcd com provedor KMS (envelope encryption com chave do KMS do provedor ou HSM), nunca `identity` nem apenas base64; em `P2`/`P3`, obter segredos de aplicação de cofre externo (External Secrets Operator, Secrets Store CSI Driver com Vault, AWS Secrets Manager, Azure Key Vault ou GCP Secret Manager) em vez de manifestos versionados; proibir `Secret` em Git sem criptografia (SOPS/Sealed Secrets aceitos para P1); restringir RBAC de leitura de `secrets` (CLD-016). Gestão de cofres e rotação são de M07.
- **Verificação:** ACT-1: inspecionar a configuração de criptografia (`EncryptionConfiguration` ou opção do cluster gerenciado) e buscar `Secret` em texto claro nos repositórios (secret scanning); ACT-2 (com autorização): confirmar por consulta de configuração que a criptografia KMS está ativa.
- **Evidência:** Export da configuração de criptografia em repouso (E2); resultado do *secret scanning* dos manifestos (E2).
- **PASS:** Criptografia KMS ativa, nenhum `Secret` em texto claro no repositório e RBAC de leitura restrito.
- **FAIL:** Criptografia desabilitada ou `identity`, ou `Secret` em texto claro versionado. PARTIAL quando a criptografia está ativa mas segredos de aplicação ainda são manifestos versionados criptografados (P2/P3).
- **Gates:** G3, G4, G6, G7
- **Referências:** Kubernetes documentation (Encrypting Confidential Data at Rest; Good practices for Kubernetes Secrets); CIS Kubernetes Benchmark (Secrets Management); OWASP Kubernetes Top 10; NIST SP 800-57 Part 1 Rev. 5

#### CLD-020 — Proteção do etcd e *audit logging* do Kubernetes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo cluster; em clusters gerenciados, verificar o que o provedor expõe e registrar o que é de responsabilidade do provedor.
- **Requisito:** Em clusters autogerenciados, exigir mTLS (`--client-cert-auth`, `--peer-client-cert-auth`), acesso ao etcd restrito ao API server por rede e firewall, permissões de arquivos de dados e certificados restritas (700/600) e *backups* do etcd criptografados (ver M15); em todos, habilitar o *audit logging* da API com política que registre ao menos `Metadata` para todas as requisições, exigindo nível `Metadata` para `secrets`, `configmaps`, `serviceaccounts/token` e `tokenreviews` (os níveis `Request`/`RequestResponse` gravariam valores de segredos e *tokens* emitidos) e reservando `Request`/`RequestResponse` apenas a objetos RBAC (`pods/exec` em `Metadata` ou `Request`), com envio a destino central protegido (M14). Em clusters gerenciados, habilitar os logs de plano de controle (`audit`, `authenticator`) do provedor.
- **Verificação:** ACT-1: inspecionar flags e configuração do etcd e a política de auditoria; ACT-1: confirmar que nenhuma regra `Request`/`RequestResponse` da política casa `secrets`, `configmaps`, `serviceaccounts/token` ou `tokenreviews`; ACT-2 (com autorização escrita): em cluster gerenciado, usar o relatório CIS do provedor ou kubescape/Polaris pela API com RBAC de leitura e confirmar a entrega de logs ao destino central; kube-bench em nós vivos cria Job/pod privilegiado (`hostPID`, `hostPath`) e exige T12/T07 (e T08 em produção, ⛔ PARE) ou execução fora de produção.
- **Evidência:** Relatório CIS do provedor, kubescape/Polaris ou saída do kube-bench em ambiente não produtivo (itens etcd e audit) (E2); política de auditoria e prova de entrega de eventos (E2).
- **PASS:** etcd com mTLS e acesso restrito, auditoria ativa com política mínima e eventos chegando ao destino central.
- **FAIL:** etcd acessível sem mTLS ou por rede ampla, ou auditoria desabilitada. PARTIAL quando a auditoria está ativa sem política para `secrets`/RBAC. FAIL quando a política grava corpo de `secrets` ou de `serviceaccounts/token` (`Request`/`RequestResponse`).
- **Gates:** G4, G6, G7
- **Referências:** CIS Kubernetes Benchmark (etcd, Control Plane Configuration, Logging); Kubernetes documentation (Auditing; Operating etcd clusters); NIST SP 800-53 Rev. 5 (AU-2, SC-8); OWASP Kubernetes Top 10

#### CLD-021 — Versões suportadas e *hardening* de nós conforme CIS Kubernetes Benchmark
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo cluster e todo nó (gerenciado ou autogerenciado); *hardening* de SO do nó segue M09.
- **Requisito:** Manter o cluster e os nós em versão menor do Kubernetes dentro da janela de suporte do projeto ou do provedor (as 3 versões menores mais recentes; confirmar a política vigente) e planejar a atualização antes do fim do suporte anunciado (fora de suporte é FAIL, com EXC no prazo máximo por severidade de [risco-excecoes.md](../core/risco-excecoes.md)), com correções de segurança aplicadas por atualização de imagem de nó (nós imutáveis ou *node image upgrade*) no SLA de [risco-excecoes.md](../core/risco-excecoes.md); configurar o `kubelet` com `--anonymous-auth=false`, `--authorization-mode=Webhook`, `--read-only-port=0`, `protect-kernel-defaults` e certificados rotativos; avaliar nós contra o CIS Kubernetes Benchmark (ou perfil do provedor) e tratar achados `FAIL`. Atualizar versão em produção é ⛔ PARE (ACT-6, T07 e T08).
- **Verificação:** ACT-1: inspecionar a versão do cluster, dos nós e o plano de atualização; ACT-2 (com autorização escrita): usar o relatório CIS do provedor ou kubescape/Polaris pela API (kube-bench em nós vivos implanta Job privilegiado: exige T12/T07, e T08 em produção, ou execução fora de produção) e comparar a versão com a matriz de suporte do provedor.
- **Evidência:** Relatório CIS do provedor, kubescape/Polaris ou kube-bench fora de produção (E2); versão do cluster e data de fim de suporte (E2).
- **PASS:** Versão em suporte, kubelet sem acesso anônimo e achados `FAIL` do benchmark tratados ou com EXC.
- **FAIL:** Cluster em versão fora de suporte sem plano datado, ou kubelet com acesso anônimo/porta somente leitura aberta. PARTIAL quando a versão está em suporte mas o fim do suporte ocorre sem plano de atualização datado e aprovado.
- **Gates:** G6, G7
- **Referências:** CIS Kubernetes Benchmark (Worker Node Security Configuration); Kubernetes documentation (Release and Version Skew policy); NIST SP 800-190; NIST SP 800-40 Rev. 4; NIST SP 800-53 Rev. 5 (SI-2, CM-6)

#### CLD-022 — Varredura de IaC e *policy as code* como gate
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo repositório com IaC (Terraform/OpenTofu, CloudFormation, Bicep, Pulumi, Helm, Kustomize, manifestos Kubernetes, Dockerfiles).
- **Requisito:** Executar varredura estática de IaC no PR e no pipeline (Checkov, KICS, Trivy config — que incorporou o tfsec — ou equivalente; terrascan e kube-hunter sem manutenção ativa são legados: confirmar o estado antes de recomendar) com limiar de bloqueio para `Crítico`/`Alto`, avaliar o `plan` renderizado contra *policy as code* (OPA/Conftest, Sentinel, Kyverno CLI, Azure Policy, regras do Checkov) que codifique ao menos CLD-003, CLD-009, CLD-011 e CLD-013, versionar as políticas e tratar supressões conforme TST-011 (M20, dono do mecanismo): falso positivo = justificativa versionada, revisor e expiração no repositório (estado `FALSO_POSITIVO`, [risco-excecoes.md](../core/risco-excecoes.md) §7); não conformidade real não corrigida = EXC (T10) com autoridade e prazos de [risco-excecoes.md](../core/risco-excecoes.md), referenciada na supressão (`#checkov:skip` com ID), e rodar a mesma política no admission control quando houver cluster (CLD-017).
- **Verificação:** ACT-1: inspecionar a configuração do pipeline, as políticas e o histórico de bloqueios; ACT-2: executar a varredura localmente sobre o repositório e comparar com o resultado do pipeline; ACT-3 (com T12, em ramo de teste): introduzir recurso inseguro de teste (bucket público) e confirmar que o PR é bloqueado.
- **Evidência:** Relatório da varredura com versão das regras (E2); PR de teste bloqueado (E3 em `P2`/`P3`).
- **PASS:** Varredura obrigatória no pipeline, limiar aplicado, políticas versionadas e supressões com justificativa/expiração (falso positivo) ou EXC (não conformidade real).
- **FAIL:** IaC mesclada sem varredura, limiar apenas informativo ou supressões sem justificativa nem EXC. PARTIAL quando a varredura roda mas não bloqueia, ou cobre só parte dos repositórios.
- **Gates:** G3, G4
- **Referências:** NIST SP 800-204D; OWASP Top 10 CI/CD Security Risks (2022); CIS Controls v8.1 (4); NIST SP 800-53 Rev. 5 (CM-3, CM-6); Terraform/OpenTofu documentation; Open Policy Agent documentation

#### CLD-023 — *State* de IaC protegido
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Terraform/OpenTofu, Pulumi e ferramentas com *state* (o *state* contém atributos sensíveis e segredos em texto claro).
- **Requisito:** Armazenar o *state* em *backend* remoto com criptografia em repouso (chave gerenciada em KMS em `P2`/`P3`), bloqueio de *state* (`lock`; no S3 aceitar `use_lockfile = true`, Terraform ≥ 1.10, pois o *lock* por DynamoDB foi depreciado na 1.11), versionamento e *backup*, acesso de leitura e escrita restrito ao papel do pipeline e a administradores nominados, sem acesso público e sem *state* em repositório Git ou em estações de trabalho, e acesso ao *state* registrado em auditoria; marcar atributos sensíveis (`sensitive = true`) e preferir *write-only*/efêmeros ou cofre para evitar segredos no *state*.
- **Verificação:** ACT-1: inspecionar a configuração do *backend*, a política do bucket/contêiner e as permissões; ACT-2 (com autorização): confirmar ausência de acesso público e de arquivos `*.tfstate` no repositório (varredura de Git); ACT-3 (com T12, em `P2`/`P3`, ambiente de teste): leitura do *bucket*/contêiner de *state* por identidade não autorizada deve ser negada.
- **Evidência:** Export da configuração do *backend* e da política de acesso (E2); resultado da busca de `*.tfstate` em Git (E2); teste negativo de leitura por identidade não autorizada (E3 em `P2`/`P3`).
- **PASS:** *Backend* remoto criptografado com *lock* (`dynamodb_table` ou `use_lockfile`), versionado, acesso restrito (negação testada em `P2`/`P3`) e nenhum *state* em Git.
- **FAIL:** *State* local ou em Git, bucket público/amplo, ou sem criptografia. PARTIAL quando falta o *lock* ou o versionamento.
- **Gates:** G3, G4, G6
- **Referências:** Terraform/OpenTofu documentation (State, Backends, Sensitive Data in State); NIST SP 800-53 Rev. 5 (SC-28, AC-3); OWASP Top 10 CI/CD Security Risks (2022); CIS Controls v8.1 (3)

#### CLD-024 — *Plan* revisado e aprovado, módulos confiáveis e *apply* controlado
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda mudança de infraestrutura via IaC em ambientes além do desenvolvimento.
- **Requisito:** Gerar o `plan` no PR, revisar o resultado (criações, destruições, substituições e alterações de IAM/rede) e exigir aprovação por pessoa diferente do autor em `P2`/`P3` antes de qualquer `apply` em homologação/produção (G4 e G6, [T07](../templates/T07-aprovacao-mudanca.md) para produção); aplicar `terraform apply` em produção somente pelo pipeline com o `plan` aprovado e identidade de privilégio mínimo (CLD-006), nunca por estação local; fixar versões de provedores e módulos (`.terraform.lock.hcl`, versão exata ou *digest*), aceitar módulos apenas de origem confiável (registry interno ou publicador verificado) e revisar mudanças de versão; proibir `-auto-approve` fora de desenvolvimento. `terraform apply` em produção é ⛔ PARE (ACT-6, T07 e T08).
- **Verificação:** ACT-1: inspecionar a proteção de ramo, o pipeline de `plan`/`apply`, os registros de aprovação e os arquivos de bloqueio de versão; ACT-3 (com T12, em homologação): confirmar a negação por simulação de permissão (*policy simulator*/`--dry-run`) ou por mudança inócua previamente revisada e aprovada, com critério de parada explícito (qualquer `apply` efetivo sem plano interrompe o teste e é tratado como achado e mudança não planejada).
- **Evidência:** `plan` anexado à aprovação do PR (E2); lista de módulos com origem e versão (E2); registro do `apply` negado (E3 em `P2`/`P3`).
- **PASS:** `apply` em produção só via pipeline com `plan` aprovado, módulos e provedores fixados e origem confiável.
- **FAIL:** `apply` manual em produção, ausência de aprovação do `plan`, ou módulos sem versão fixada. Em `P1` sem segundo aprovador e com decisão registrada: PASS com limitação declarada; em `P2`/`P3` sem segundo aprovador: FAIL. PARTIAL quando a aprovação existe mas o `plan` aprovado não é o aplicado.
- **Gates:** G4, G6
- **Referências:** NIST SP 800-53 Rev. 5 (CM-3, CM-5); NIST SP 800-204D; OWASP Top 10 CI/CD Security Risks (2022); Terraform/OpenTofu documentation (Dependency Lock File, Modules); CIS Controls v8.1 (4)

#### CLD-025 — Sem segredos em IaC e detecção de *drift*
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo repositório de IaC e todo ambiente gerenciado por IaC.
- **Requisito:** Proibir segredos, chaves e senhas em arquivos de IaC, `tfvars`, *values* de Helm e variáveis de pipeline não protegidas, referenciando cofre (data sources para Secrets Manager/Key Vault/Secret Manager, ver M07) e aplicando *secret scanning* no repositório e no histórico; detectar *drift* entre o estado desejado e o real por `plan` agendado (mínimo semanal em `P2`/`P3`, mensal em `P1`) ou por serviço do provedor (AWS Config, Azure Policy, ferramentas de *drift*), abrir tarefa para cada divergência e tratar mudanças manuais não autorizadas como possível incidente (M14). Anomalias de custo e *cryptomining*: ver M14.
- **Verificação:** ACT-2: executar localmente *secret scanning* (gitleaks, trufflehog (com verificação ativa desligada, ex.: `--no-verification`; a validade é confirmada pelo dono do segredo — PRH-10) ou nativo) no repositório e histórico e inspecionar o agendamento de *drift*; ACT-2 (com autorização, credencial read-only): executar `plan` somente leitura e listar divergências.
- **Evidência:** Resultado do *secret scanning* sem segredos ativos (E2); relatório de *drift* com data e disposição por item (E2).
- **PASS:** Nenhum segredo ativo em IaC ou histórico e *drift* verificado na frequência do perfil, com divergências tratadas.
- **FAIL:** Segredo ativo em IaC (revogar e rotacionar, tratar como vazamento por M07), *drift* nunca verificado ou divergências não tratadas. PARTIAL quando há segredos já revogados no histórico, com limpeza planejada.
- **Gates:** G3, G4, G7
- **Referências:** OWASP Top 10 CI/CD Security Risks (2022); NIST SP 800-53 Rev. 5 (CM-2, CM-6, IA-5); CIS Controls v8.1 (4); Terraform/OpenTofu documentation (Sensitive Data in State); CSA CCM v4 (CCC)

## 5. Recomendações condicionais

#### CLD-C01 — Segurança de *runtime* em clusters (Falco ou equivalente)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Clusters de produção `P3`, ou `P2` com dados sensíveis, multi-tenancy ou exigência de detecção em *runtime*.
- **Requisito:** Implantar sensor de *runtime* (Falco, Tetragon, ou o recurso nativo Defender for Containers/GuardDuty EKS/Container Threat Detection) com regras para execução de shell em container, escrita em diretórios sensíveis, abertura de conexão inesperada e leitura de *tokens* de *service account*, enviando alertas para M14, com revisão de falsos positivos antes de ações automáticas e sem bloqueio automático em produção sem EXC.
- **Verificação:** ACT-1: inspecionar a implantação e as regras; ACT-3 (com T12, em homologação): executar um comando inócuo de shell no container de teste e confirmar o alerta.
- **Evidência:** Configuração e lista de regras (E2); alerta recebido no destino central (E3).
- **PASS:** Sensor ativo em todos os nós de produção e alerta de teste recebido.
- **FAIL:** Sensor ausente ou sem destino de alerta. PARTIAL quando cobre parte dos nós.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-190; MITRE ATT&CK for Containers; Falco documentation; CNCF Cloud Native Security Whitepaper

#### CLD-C02 — Multi-tenancy em clusters
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Cluster compartilhado entre equipes, clientes ou ambientes de confiança diferentes.
- **Requisito:** Isolar *tenants* por *namespace* com `ResourceQuota`, `LimitRange`, RBAC por *namespace*, NetworkPolicy *default deny* (CLD-018) e PSS `restricted`; para tenants não confiáveis (clientes), usar clusters ou pools de nós dedicados com `taints`/`tolerations`, ou *sandbox* de runtime (gVisor, Kata) e impedir compartilhamento de nó com cargas privilegiadas; a arquitetura de isolamento é definida em M02.
- **Verificação:** ACT-1: inspecionar quotas, políticas e agendamento por tenant; ACT-3 (com T12, em homologação): de um pod do tenant A, tentar acessar serviço e recurso do tenant B e confirmar a negação.
- **Evidência:** Export de quotas, políticas e *taints* (E2); teste negativo entre tenants (E3).
- **PASS:** Isolamento comprovado por teste negativo e quotas aplicadas.
- **FAIL:** Acesso entre tenants ou ausência de quota. PARTIAL quando o isolamento é só lógico para tenants que exigem isolamento forte.
- **Gates:** G1, G6, G7
- **Referências:** Kubernetes documentation (Multi-tenancy); NIST SP 800-190; CSA CCM v4 (IVS); CNCF Cloud Native Security Whitepaper

#### CLD-C03 — Verificação de assinatura de imagens na admissão
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Existência de pipeline que assina imagens (ver M13) e clusters de produção. Este requisito é a implementação em *clusters* de SCM-015 (M13): quando SCM-015 se aplica (P2/P3), é obrigatório e não pode ser dispensado por decisão registrada.
- **Requisito:** Configurar admission control (Kyverno `verifyImages`, Gatekeeper com *external data*, Sigstore policy-controller ou Binary Authorization/Azure Policy/ECR signing) para aceitar em produção apenas imagens assinadas pela identidade do pipeline autorizado, em modo `audit` antes de `enforce`. Geração e política de assinatura são de M13.
- **Verificação:** ACT-1: inspecionar a política de verificação; ACT-3 (com T12, em homologação): implantar imagem não assinada de teste e confirmar a rejeição.
- **Evidência:** Política de verificação (E2); rejeição de imagem não assinada (E3).
- **PASS:** Imagem não assinada rejeitada em produção.
- **FAIL:** Imagem não assinada admitida. PARTIAL quando a política está em `audit`.
- **Gates:** G3, G6
- **Referências:** SLSA v1.2; Sigstore documentation; Kyverno documentation; NIST SP 800-204D

#### CLD-C04 — Multi-nuvem ou nuvem privada: guardrails equivalentes
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Uso de mais de um provedor, nuvem privada (OpenStack, VMware, Proxmox) ou híbrida.
- **Requisito:** Documentar para cada plataforma o equivalente de CLD-002, CLD-003, CLD-008 e CLD-009 (conta administrativa, política central, trilha de auditoria, exposição pública), usar CSPM com cobertura de todos os provedores ou uma ferramenta por provedor, e manter um mapeamento único de controles por plataforma; lacunas sem equivalente viram achado ou EXC.
- **Verificação:** ACT-1: inspecionar o mapeamento de controles e a cobertura do CSPM por plataforma.
- **Evidência:** Matriz de equivalência de controles por plataforma (E1); cobertura do CSPM (E2).
- **PASS:** Todos os controles base com equivalente verificado em cada plataforma.
- **FAIL:** Plataforma sem equivalente nem EXC. PARTIAL quando há equivalente documentado mas não verificado.
- **Gates:** G1, G7
- **Referências:** CSA CCM v4; NIST SP 800-53 Rev. 5 (CM-6); NIST SP 800-207; CIS Benchmarks (por plataforma)

#### CLD-C05 — Recursos de computação efêmeros e imutáveis, sem acesso interativo
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Fleet de VMs ou nós em `prod` gerida por IaC.
- **Requisito:** Substituir VMs e nós por reimplantação de imagem endurecida em vez de alteração manual, proibir SSH direto e acesso interativo permanente em produção (acesso por SSM/Bastion/IAP temporário com aprovação, ver M04), manter nós de cluster em imagem otimizada para containers e registrar a identidade da imagem implantada.
- **Verificação:** ACT-1: inspecionar a política de acesso a VMs, o pipeline de imagem e a ausência de portas de gestão abertas.
- **Evidência:** Configuração de acesso por sessão gerenciada (E2); registro de substituição de imagem (E2).
- **PASS:** Alterações em produção só por reimplantação e sem acesso interativo permanente.
- **FAIL:** SSH permanente aberto ou alterações manuais recorrentes. PARTIAL quando há acesso temporário sem aprovação registrada.
- **Gates:** G4, G6
- **Referências:** NIST SP 800-190; CIS Controls v8.1 (4); NIST SP 800-53 Rev. 5 (CM-2, CM-7); AWS Well-Architected Security Pillar

#### CLD-C06 — Redução de *blast radius* e quotas de custo em contas de workload
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com várias equipes ou contas de sandbox e desenvolvimento.
- **Requisito:** Aplicar limites de serviço e quotas (orçamentos com alerta, limites de região e de tipos de instância caros ou de GPU) nas contas de desenvolvimento e sandbox por guardrail de CLD-003, de modo a limitar impacto de credencial comprometida; a detecção de anomalia de custo e de *cryptomining* é de M14.
- **Verificação:** ACT-1: inspecionar orçamentos, quotas e restrições de tipo/região; ACT-2 (com autorização): listar contas sem orçamento definido.
- **Evidência:** Export de orçamentos e restrições (E2).
- **PASS:** Contas de desenvolvimento e sandbox com orçamento, alerta e restrições.
- **FAIL:** Conta sem orçamento nem restrições. PARTIAL quando só há alerta sem restrição.
- **Gates:** G1, G7
- **Referências:** AWS Well-Architected Security Pillar; Azure Cloud Adoption Framework (governance); NIST CSF 2.0 (PR.PS)

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Definir escopo e perfil** (ACT-0). Registrar provedores, ambientes, serviços, tipo de cluster e perfil `P1`/`P2`/`P3` em [T01](../templates/T01-intake-projeto.md); sem informação, assumir `P2`. Artefato: T01.
2. **Mapear ativos e fluxos** (ACT-0/ACT-1). Preencher [T02](../templates/T02-inventario-ativos.md) com contas, clusters, identidades de workload, dados e fluxos; se o desenho envolver fronteiras de confiança novas, acionar M02 e [T03](../templates/T03-modelo-ameacas.md). Artefato: T02/T03.
3. **Desenhar a *landing zone*** (ACT-0). Organização, contas por ambiente, guardrails (CLD-001, CLD-003), auditoria na organização (CLD-008), conta raiz protegida (CLD-002). Artefato: desenho e IaC da base.
4. **Escrever IaC com políticas** (ACT-4). Criar módulos com padrões seguros (CLD-004 a CLD-007, CLD-009, CLD-011), tags de propriedade, *state* remoto protegido (CLD-023) e OIDC para o CI (CLD-006). Artefato: repositório IaC no ramo de trabalho.
5. **Ligar a varredura ao pipeline** (ACT-4). Varredura de IaC e imagens, *policy as code* e bloqueio de PR (CLD-014, CLD-022, CLD-024). Artefato: pipeline e relatório de teste do bloqueio.
6. **Containers e Kubernetes** (ACT-4). Imagem mínima e não-root (CLD-013), cluster com API privado, RBAC, PSS, NetworkPolicy e criptografia de `secrets` (CLD-015 a CLD-020), versão em suporte e nós endurecidos (CLD-021). Artefato: manifestos/Helm e política de admissão em modo `audit`.
7. **Validar em homologação** (ACT-5 e ACT-3 com [T12](../templates/T12-autorizacao-regras-engajamento.md)). Executar os testes negativos dos requisitos (guardrail, escalada, metadados, pod inseguro, NetworkPolicy). Plano em [T09](../templates/T09-plano-testes.md); evidências em [T11](../templates/T11-relatorio-evidencias.md). ⛔ PARE: não prosseguir para produção sem aprovação do responsável técnico e do `plan`.
8. **Promover a produção** (ACT-6). Gerar `plan`, aprovar via [T07](../templates/T07-aprovacao-mudanca.md) com [T08](../templates/T08-plano-rollback.md); ⛔ PARE antes de qualquer `terraform apply`, aplicação de SCP/política, `default deny` ou `enforce` de PSS em produção. Alterar em fases (OU/*namespace* de menor impacto primeiro). Gate G4/G6.
9. **Operar** (ACT-1/ACT-2). Habilitar CSPM, *drift*, varredura contínua de imagens e atualização de versões (CLD-010, CLD-014, CLD-021, CLD-025); gate G7.

### 6.2 Assess & Harden

1. **Autorizar o escopo** (ACT-0). Registrar proprietário e contas/clusters/repositórios no escopo ([T12](../templates/T12-autorizacao-regras-engajamento.md) para qualquer consulta a alvos em execução). ⛔ PARE: nenhuma listagem com credencial, mesmo *read-only* (ACT-2), antes da autorização registrada; considerar também as políticas de teste do provedor.
2. **Descobrir por análise passiva** (ACT-1). Ler IaC, manifestos, diagramas, exports de política e relatórios de CSPM fornecidos; preencher [T02](../templates/T02-inventario-ativos.md). Estados iniciais: `NOT_TESTED` para tudo não observado (E0 não conta como `PASS`).
3. **Coletar configuração *read-only*** (ACT-2, com autorização). Executar Prowler/ScoutSuite/Steampipe/CSPM do provedor e kubescape/Polaris pela API com RBAC de leitura e taxa baixa (kube-bench em nós vivos cria Job privilegiado e exige T12/T07, e T08 em produção, ou execução fora de produção; em produção usar o relatório CIS do provedor); registrar data, versão da ferramenta, escopo e exclusões; **não** executar ações de escrita, *exploit* ou varredura ativa de rede.
4. **Avaliar requisitos** (ACT-1/ACT-2). Marcar `PASS`/`FAIL`/`PARTIAL`/`NOT_TESTED`/`BLOCKED`/`NOT_APPLICABLE` por CLD-nnn com a força de evidência; criar achados `F-` em [T05](../templates/T05-relatorio-auditoria.md) com severidade por [risco-excecoes.md](../core/risco-excecoes.md). Exposição pública de dados reais ou credencial vazada = escalonar de imediato para M14 (incidente suspeito).
5. **Priorizar e planejar** (ACT-0). Ordenar por risco (raiz sem MFA, chaves estáticas, exposição pública, `cluster-admin` de aplicação, IMDSv1, auditoria desligada primeiro); montar [T06](../templates/T06-plano-remediacao.md) com dono, janela, *rollback* e dependências. ⛔ PARE: aguardar aprovação do plano.
6. **Testar controles de comportamento** (ACT-3, somente com T12, preferir conta/cluster de teste). Executar os testes negativos descritos nos requisitos; interromper por qualquer critério de parada do T12.
7. **Corrigir em fases** (ACT-4/ACT-5 antes de ACT-6). Aplicar em dev, homologação e depois produção por [T07](../templates/T07-aprovacao-mudanca.md)/[T08](../templates/T08-plano-rollback.md). ⛔ PARE antes de: SCP/política `Deny` em produção, NetworkPolicy *default deny*, PSS `enforce`, `terraform apply`, rotação de credenciais de workload, atualização de versão de cluster. Observar com modo `audit`/`warn` e métricas de erro antes de impor.
8. **Revalidar** (ACT-1/ACT-2/ACT-3). Reexecutar as verificações dos requisitos corrigidos, registrar [T11](../templates/T11-relatorio-evidencias.md), fechar achados e registrar [T10](../templates/T10-registro-excecoes.md) para o que restar. Gate G7 e relatório final.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| CSPM e auditoria de postura cloud | Prowler, ScoutSuite, Steampipe, AWS Security Hub/Config, Microsoft Defender for Cloud/Azure Policy, GCP Security Command Center | ACT-2 | Exigem credencial de leitura: somente com autorização registrada; geram dados sensíveis (redigir); cobertura depende de contas e regiões habilitadas. |
| Análise estática de políticas IAM | Parliament, Cloudsplaining, IAM Access Analyzer, IAM Recommender, PMapper | ACT-1/ACT-2 | Estática: não prova ausência de escalada em runtime; falsos positivos em políticas com condições. |
| Benchmark de Kubernetes | kubescape, Polaris (API, RBAC de leitura), relatório CIS do provedor; kube-bench (CIS) | ACT-2 (kube-bench em nós vivos: ACT-6 com T07/T08, ou fora de produção) | kube-bench implanta Job/pod privilegiado (`hostPID`, `hostPath`) e é mudança no cluster; kube-hunter está sem manutenção ativa (confirmar) e o modo ativo é ACT-3. |
| Auditoria de RBAC | `kubectl auth can-i`, rbac-tool, KubiScan | ACT-1 (*exports* do usuário) / ACT-2 (consulta direta, com `AUT-`) | Leitura de bindings; verificar permissões necessárias do auditor. |
| Varredura de imagens e configuração | Trivy, Grype, Dockle, Clair, scanners do registry | ACT-1/ACT-2 | Dependem da base de vulnerabilidades atualizada; não detectam falhas de lógica. |
| Varredura de IaC | Checkov, KICS, Trivy config (incorpora o tfsec); terrascan legado | ACT-1 | Análise estática; valores resolvidos só no `plan`; regras variam por versão. |
| Policy as code | OPA/Conftest, Sentinel, Kyverno CLI, Gatekeeper, Azure Policy | ACT-1/ACT-4 | Testar políticas com casos positivos e negativos antes do `enforce`. |
| Segredos em repositórios | gitleaks, trufflehog (com verificação ativa desligada, ex.: `--no-verification`; a validade é confirmada pelo dono do segredo — PRH-10) | ACT-2 (execução local pelo agente; ACT-1 se o relatório for fornecido) | Cobrir histórico; tratar achados como vazamento (M07). |
| Drift | `terraform plan`/`tofu plan`, AWS Config, driftctl-like, GitOps (Argo CD/Flux) | ACT-2 | `plan` exige credencial de leitura e acesso ao *state*. |
| Runtime em containers | Falco, Tetragon, Defender for Containers, GuardDuty EKS | ACT-1/ACT-4 | Ajuste de regras para falsos positivos; impacto de desempenho. |
| Teste de comportamento | `kubectl run` com pod de teste, CLI do provedor em conta de teste | ACT-3 | Somente com T12, ambiente de teste, dados e contas de teste. |

O agente deve confirmar a disponibilidade e a autorização antes de usar qualquer ferramenta; não instalar nem executar nada fora do escopo.

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Hierarquia da organização, inventário e matriz de responsabilidade | E1/E2 | Export da organização e T02 | Redigir IDs de conta se o relatório for compartilhado fora da equipe |
| Relatório de credenciais da raiz e lista de chaves estáticas | E2 | Relatório do provedor (ACT-2) | Nunca incluir valores de chaves; só IDs parciais e datas |
| Políticas e *trust policies* IAM | E2 | Export/IaC | Mascarar ARNs/IDs externos sensíveis |
| Configuração de trilha de auditoria e destino | E2 | CLI/console/IaC | Não incluir identificadores de chaves de criptografia completos |
| Saída de CSPM/Prowler/Steampipe | E2 | Execução read-only | Remover dados de recursos de clientes e nomes sensíveis |
| Lista de exposições públicas e aprovações | E2/E1 | CSPM + registro de decisões | Sem conteúdo dos objetos |
| Teste negativo (guardrail, escalada, metadados, pod, NetworkPolicy, `apply`) | E3 | Teste com T12 em ambiente de teste | Registrar data UTC, ambiente, comando, resultado; sem payload armado |
| Saída de kube-bench/kubescape/Polaris | E2 | Execução read-only | Incluir versão do benchmark e do cluster |
| Relatório de varredura de imagens | E2 | Pipeline/registry | Versão da base de vulnerabilidades e digest da imagem |
| Relatório de varredura de IaC e política | E2 | Pipeline | Versão das regras e commit |
| `plan` aprovado e registro de aprovação | E2 | PR/pipeline | Cuidar para o `plan` não conter segredos (valores sensíveis mascarados) |
| Configuração do *backend* de *state* | E2 | IaC e console | Não anexar o *state* |
| Registro de *drift* e disposição | E2 | Execução agendada | Sem segredos; referenciar recursos por ID |

## 9. Critérios PASS/FAIL

**Agregação do domínio:**
- `PASS` do módulo quando todos os requisitos obrigatórios aplicáveis ao perfil estão `PASS` (ou `NOT_APPLICABLE` justificado) com a força de evidência exigida.
- `PARTIAL` em qualquer requisito OBRIGATÓRIO reprova o gate, conforme [gates.md](../core/gates.md) §2. `NOT_TESTED` e `BLOCKED` nunca viram `PASS`; mantêm o gate em `BLOQUEADO` ou `APROVADO COM EXCEÇÕES` conforme [gates.md](../core/gates.md).
- Não há média: pela regra 3 de [gates.md](../core/gates.md) §2, qualquer requisito OBRIGATÓRIO em `FAIL`/`PARTIAL` reprova o gate aplicável, em qualquer perfil e severidade, salvo exceção vigente; a lista CLD-002, CLD-004, CLD-006, CLD-008, CLD-009, CLD-015, CLD-016 e CLD-023 é apenas destaque.
- Gates de referência: G1 (descoberta e arquitetura), G3 (build, imagens e IaC), G4 (IaC), G6 (deploy/mudança em produção), G7 (operação).

**Falhas que tipicamente são `Crítico`/`Alto` (orientação, não substituto da pontuação):**
- Conta raiz sem MFA ou com chave de acesso ativa (CLD-002).
- Chave de acesso de longa duração com privilégio administrativo exposta (CLD-006) ou política `*:*` anexada a workload exposto (CLD-004).
- Bucket, snapshot ou banco com dados reais acessível publicamente (CLD-009).
- Auditoria da organização desabilitada ou apagável pela conta de workload (CLD-008).
- API server do Kubernetes aberto à internet sem restrição ou com acesso anônimo (CLD-015); aplicação com `cluster-admin` (CLD-016).
- Container `privileged` ou com socket do runtime montado em produção (CLD-013).
- IMDSv1 em instância exposta a SSRF (CLD-007).
- `Secrets` do Kubernetes sem criptografia em repositório ou etcd acessível sem mTLS (CLD-019, CLD-020).
- `apply` manual em produção sem revisão de `plan` ou *state* público (CLD-023, CLD-024).
- Segredo ativo em IaC (CLD-025).

## 10. Exceções e escalonamento

**Podem ser excepcionadas (com [T10](../templates/T10-registro-excecoes.md), prazo e controles compensatórios):**
- Exposição pública intencional (site estático, repositório de pacotes público) com dados não sensíveis: compensar com inventário, bloqueio de escrita pública, WAF/CDN e monitoramento de acesso.
- Container que exige `root` ou *capability* específica (ferramenta legada, CNI, agentes de nó): compensar com *namespace* isolado, NetworkPolicy, `seccomp`, `readOnlyRootFilesystem` quando possível e monitoramento por *runtime*.
- Chave estática legada que não suporta federação: compensar com escopo mínimo por condição de IP/recurso, rotação ≤ 90 dias, alerta de uso e prazo de migração.
- Cluster temporariamente fora de suporte: compensar com isolamento de rede, sem dados sensíveis e plano de atualização datado, dentro do prazo máximo da EXC por severidade em [risco-excecoes.md](../core/risco-excecoes.md).
- Endpoint público do API server por limitação de acesso privado: compensar com lista de CIDRs, MFA no IdP, auditoria e alerta de uso anônimo.

**Não podem ser excepcionados:**
- Ausência de MFA na conta raiz/global e acesso público a dados classificados sem aprovação do proprietário dos dados.
- Desligar a auditoria da organização.
- `terraform apply` em produção sem aprovação registrada.
- Segredos de produção em repositório sem rotação imediata.
- Qualquer ação da lista "sempre proibido" de [autorizacao-mudancas.md](../core/autorizacao-mudancas.md).

**Quem aprova:** conforme a tabela da seção 8 de [risco-excecoes.md](../core/risco-excecoes.md) (severidade residual × perfil), sem redefinição local; prazos e duração conforme as seções 4 a 9 do mesmo arquivo.

**Quando escalar:** exposição pública de dados reais, credencial de produção vazada, desabilitação inesperada de auditoria, criação de recursos desconhecidos (possível *cryptomining*) ou *drift* não autorizado: escalar imediatamente para M14 e abrir [T13](../templates/T13-registro-incidente.md); não corrigir sem preservar evidências.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| SCP/Azure Policy `Deny`/Org Policy em produção | Bloqueia criação ou operação legítima (inclusive pipelines e *break-glass*); SCP mal escrita pode isolar contas | Aplicar primeiro em OU de teste e em modo auditoria; excluir papéis de emergência por condição; ⛔ PARE com T07 | Desanexar a política (conta de gestão com papel de emergência testado); IaC com a versão anterior |
| NetworkPolicy *default deny* | Interrompe DNS, métricas, *health checks* e dependências | Mapear fluxos, aplicar por *namespace*, liberar DNS e observabilidade antes; ⛔ PARE | Remover a política *default deny* do *namespace* (manifesto de reversão pronto) |
| PSS `restricted`/Kyverno/Gatekeeper `enforce` | Pods deixam de iniciar; atualizações de *deployment* falham | Rodar em `warn`/`audit`, corrigir manifestos, exceções por *namespace* | Voltar rótulo para `warn`/`audit` ou desativar a política |
| IMDSv2 obrigatório | Agentes e SDKs antigos perdem credenciais | Atualizar SDKs, medir uso de IMDSv1 por métrica antes, aplicar por lote | Reabilitar `HttpTokens=optional` na instância/launch template |
| Migrar chaves estáticas para OIDC/identidade gerenciada | Pipelines falham por *trust policy*/condição incorreta | Testar em ramo de homologação, manter chave antiga até validação, ⛔ PARE na rotação em produção | Reativar a chave temporariamente (com EXC) e corrigir condição |
| Criptografia KMS de `secrets` do Kubernetes | Perda de acesso aos segredos se a chave for desabilitada ou apagada | Backup do etcd, permissão de chave para o API server, proteção contra exclusão da chave | Restaurar chave/backup; reverter `EncryptionConfiguration` com provedor `identity` somente como último recurso e rotacionar |
| Atualização de versão de cluster/nós | Incompatibilidade de APIs removidas, indisponibilidade | Verificar *deprecations*, usar PodDisruptionBudgets, atualizar homologação primeiro | Reverter pool de nós ao anterior; restaurar a partir de backup (M15) |
| Rotacionar credenciais de workload | Falha de autenticação em cascata | Rotação dupla (novo e antigo válidos por janela), ⛔ PARE com T07 e T08 | Restaurar a credencial antiga durante a janela e investigar |
| `terraform apply` em produção | Destruição ou substituição de recursos com dados | Revisar `plan`, `prevent_destroy`, backup antes, janela aprovada, ⛔ PARE | Reaplicar a versão anterior do código; restaurar dados do backup (M15) |
| Varredura de IaC bloqueante | Bloqueia entregas por falsos positivos | Iniciar em modo informativo por 1–2 sprints, depois bloquear `Crítico`/`Alto`, supressão conforme CLD-022 (justificativa para falso positivo; EXC para não conformidade real) | Voltar para modo informativo temporariamente com EXC (T10) |
| Bloquear exposição pública em organização | Quebra sites estáticos e integrações públicas legítimas | Inventariar exposições, aprovar a lista de exceções antes | Remover o bloqueio para a conta específica com EXC |

## 12. Exemplos seguros e anti-padrões

**Faça / Não faça:**

| Faça | Não faça |
|---|---|
| Federar o CI por OIDC com condição `sub` do repositório e ambiente | Gravar `AWS_ACCESS_KEY_ID` de longa duração em variável do CI |
| Política IAM com ações e recursos nominais e condições | `"Action": "*", "Resource": "*"` anexado à função da aplicação |
| Bloquear acesso público na organização e liberar por EXC | Controlar acesso público bucket a bucket |
| `automountServiceAccountToken: false` em pods que não usam a API | Usar a *service account* `default` com `cluster-admin` |
| `terraform apply` somente pelo pipeline com `plan` aprovado | `terraform apply -auto-approve` na estação do desenvolvedor em produção |
| *State* em *backend* remoto criptografado, com *lock* e acesso restrito | Commitar `terraform.tfstate` ou deixar o bucket de *state* legível por toda a conta |

**Exemplo — trecho de manifesto seguro (exemplo, adaptar):**

```yaml
# Exemplo: Deployment com contexto de segurança restricted. Imagem fictícia.
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app-exemplo
  namespace: app-exemplo
spec:
  template:
    spec:
      automountServiceAccountToken: false
      securityContext:
        runAsNonRoot: true
        seccompProfile: { type: RuntimeDefault }
      containers:
        - name: app
          image: registry.example.com/app-exemplo@sha256:EXAMPLE_ONLY_DIGEST
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
            capabilities: { drop: ["ALL"] }
          resources:
            limits: { cpu: "500m", memory: "256Mi" }
```

**Exemplo — NetworkPolicy *default deny* (aplicar somente conforme CLD-018, ⛔ PARE em produção):**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-all
  namespace: app-exemplo
spec:
  podSelector: {}
  policyTypes: ["Ingress", "Egress"]
```

**Exemplo — confiança de papel por OIDC (trecho conceitual, IDs fictícios):**

```json
{
  "Condition": {
    "StringEquals": { "token.actions.githubusercontent.com:aud": "sts.amazonaws.com" },
    "StringLike":   { "token.actions.githubusercontent.com:sub": "repo:example-org/example-repo:environment:prod" }
  }
}
```

**Anti-padrões:** conta única para `dev` e `prod`; `cluster-admin` para pipelines; `hostPath: /` e `privileged: true` "para funcionar"; módulos Terraform de terceiros sem versão fixada; `0.0.0.0/0` em SSH "temporariamente"; CSPM em modo apenas leitura sem dono dos achados; desativar um guardrail para "fazer passar" um *deploy* (proibido, ver [autorizacao-mudancas.md](../core/autorizacao-mudancas.md)).

## 13. Exemplo de atuação do agente

> **Usuário:** Revise a segurança da nossa conta AWS e do cluster EKS de produção. Tenho acesso de administrador.
>
> **Agente (ACT-0):** Antes de consultar qualquer ambiente real preciso do escopo. Assumo `P2` (SaaS com clientes), modo `AH`. Informe: contas e regiões no escopo, quem é o proprietário, se o provedor exige aviso de teste, e se aceita credencial somente leitura (não use administrador). Posso começar por ACT-1 com os arquivos que você exportar (IaC, manifestos, relatórios).
>
> **Usuário:** Envio o repositório Terraform e os manifestos do cluster. Autorizo consulta somente leitura nas contas 111122223333 (prod) e 444455556666 (dev) com o papel `ReadOnlyAudit`.
>
> **Agente (conferência de autoridade):** Uma frase no chat não basta como T12. Preciso do [T12](../templates/T12-autorizacao-regras-engajamento.md) preenchido e assinado pelo responsável das contas (nome e cargo, escopo, janela, contatos, critérios de parada), com `AUT-` registrado no canal designado. Confirmo que o autorizante é o responsável pelas contas e não a autodeclaração de quem pede a análise; sem isso, sigo só em ACT-1.
>
> **Agente (ACT-1):** Li o repositório. Resultado preliminar, sem tocar nos ambientes:
> - CLD-022 `PARTIAL`: Checkov existe no pipeline, mas em modo informativo (E2).
> - CLD-023 `FAIL`: backend S3 sem `dynamodb_table` nem `use_lockfile` (sem *lock*) e com `encrypt = false` (E2, configuração lida sem reprodução). Confiança Média.
> - CLD-006 `FAIL`: `AWS_ACCESS_KEY_ID` em variável do CI referenciada no workflow (E2, confiança Média até confirmar em execução). Rotação e migração para OIDC são ⛔ PARE.
> - CLD-016 `FAIL`: o IaC lido contém `ClusterRoleBinding` de `cluster-admin` para a *service account* `ci-deployer` (E2, confiança Média; confirmar em execução).
> - CLD-002, CLD-008, CLD-009, CLD-010, CLD-013, CLD-015, CLD-017 a CLD-021: `NOT_TESTED` (falta ACT-2).
>
> **Agente:** Para continuar preciso do ACT-2 com `ReadOnlyAudit`. Plano: Prowler (CIS AWS) nas duas contas com taxa baixa, listagem de chaves da conta raiz, trilhas do CloudTrail, buckets públicos, IMDSv1, kubescape/Polaris pela API com RBAC de leitura (sem kube-bench em nós de produção, que implanta Job privilegiado e exigiria T07/T08). Nada de escrita nem de teste ativo. Registro isso em [T12](../templates/T12-autorizacao-regras-engajamento.md) com janela e critérios de parada.
>
> ⛔ **PARE.** Confirme o T12 (janela, contatos e exclusões). Após a coleta, produzo [T05](../templates/T05-relatorio-auditoria.md), [T06](../templates/T06-plano-remediacao.md) e [T11](../templates/T11-relatorio-evidencias.md). Qualquer correção (ativar o *lock*, mudar o `ClusterRoleBinding`, trocar a chave do CI) só inicia após aprovação do plano T06 e, em produção, de T07/T08.

## 14. Referências oficiais

- NIST Cybersecurity Framework 2.0 (CSWP 29) — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Funções ID, PR e DE como taxonomia de cobertura de CLD-001 e CLD-010.
- NIST SP 800-53 Rev. 5 — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Controles AC, AU, CM, SC citados por requisito.
- NIST SP 800-207 Zero Trust Architecture — NIST — https://csrc.nist.gov/pubs/sp/800/207/final — registro: REF-008. Base de NetworkPolicy e identidade de workload (CLD-006, CLD-018).
- NIST SP 800-190 Application Container Security Guide — NIST — https://csrc.nist.gov/pubs/sp/800/190/final — registro: REF-019. Base de CLD-013, CLD-014, CLD-017 e CLD-C01.
- NIST SP 800-204D (CI/CD supply chain) — NIST — https://csrc.nist.gov/pubs/sp/800/204/d/final — registro: REF-020. Base de CLD-022, CLD-024 e CLD-C03.
- NIST SP 800-40 Rev. 4 (patch management) — NIST — https://csrc.nist.gov/pubs/sp/800/40/r4/final — registro: REF-012. Atualização de nós e versões (CLD-021).
- NIST SP 800-57 Part 1 (gestão de chaves) — NIST — https://csrc.nist.gov/pubs/sp/800/57/pt1/r6/ipd — registro: REF-014. Chaves KMS para criptografia de `secrets` (CLD-019).
- NIST SP 800-92 (log management) — NIST — https://csrc.nist.gov/pubs/sp/800/92/r1/ipd — registro: REF-016. Logs de auditoria (CLD-008, CLD-020).
- OWASP Top 10 CI/CD Security Risks — OWASP — https://owasp.org/www-project-top-10-ci-cd-security-risks/ — registro: REF-042. Riscos de pipeline e IaC (CLD-022 a CLD-025).
- OWASP Kubernetes Top 10 — OWASP — https://kubernetes-top10.owasp.org/ — registro: REF-043. Riscos de Kubernetes (CLD-015 a CLD-021).
- OWASP Non-Human Identities Top 10 (2025) — OWASP — https://owasp.org/www-project-non-human-identities-top-10/2025/ — registro: REF-044. Identidades de workload (CLD-004, CLD-006).
- OWASP Cheat Sheet Series (Docker Security, Kubernetes Security) — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Apoio a CLD-013.
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Mapeamento de CLD-014, CLD-022 a CLD-025.
- CIS Benchmarks (AWS/Azure/GCP Foundations, Kubernetes, Docker) — CIS — https://www.cisecurity.org/cis-benchmarks — registro: REF-047. Referência de CLD-002, CLD-008, CLD-010, CLD-015 a CLD-021.
- MITRE ATT&CK (Cloud, Containers) — MITRE — https://attack.mitre.org/ — registro: REF-048. Técnicas de ameaça da seção 2.
- CSA Cloud Controls Matrix v4.x — Cloud Security Alliance — https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1 — registro: REF-056. Mapeamento indicativo de domínios de cloud.
- SLSA v1.2 — OpenSSF — https://slsa.dev/spec/v1.2/ — registro: REF-058. Proveniência de artefatos (CLD-C03, dono M13).
- Sigstore — OpenSSF — https://www.sigstore.dev/ — registro: REF-061. Assinatura de imagens (CLD-C03).
- CISA Known Exploited Vulnerabilities Catalog — CISA — https://www.cisa.gov/known-exploited-vulnerabilities — registro: REF-063. Limiar de bloqueio de imagem (CLD-014).
- CISA Zero Trust Maturity Model 2.0 — CISA — https://www.cisa.gov/zero-trust-maturity-model — registro: REF-066. Pilares de identidade e rede (CLD-002).
- Kubernetes documentation (RBAC, Pod Security Standards, Network Policies, Secrets, Auditing, etcd) — Kubernetes/CNCF — https://kubernetes.io/docs/ — registro: REF-121. Base de CLD-015 a CLD-021.
- AWS documentation (Organizations/SCP, IAM, IMDSv2, CloudTrail, Well-Architected Security Pillar) — Amazon Web Services — https://docs.aws.amazon.com/ — registro: REF-122. Equivalentes AWS dos requisitos CLD-001 a CLD-012.
- Azure documentation (Management Groups, Azure Policy, Entra, Defender for Cloud, Cloud Adoption Framework) — Microsoft — https://learn.microsoft.com/azure/ — registro: REF-122. Equivalentes Azure.
- Google Cloud documentation (Organization Policy, IAM, Workload Identity Federation, Security Command Center, security foundations) — Google — https://cloud.google.com/docs — registro: REF-122. Equivalentes GCP.
- Terraform / OpenTofu documentation (State, Backends, Dependency Lock File) — HashiCorp / OpenTofu — https://developer.hashicorp.com/terraform/docs ; https://opentofu.org/docs/ — registro: REF-123. Base de CLD-023 a CLD-025.
- Open Policy Agent, Kyverno e Falco documentation — CNCF — https://www.openpolicyagent.org/docs/ ; https://kyverno.io/docs/ ; https://falco.org/docs/ — registro: REF-096. Policy as code e runtime (CLD-017, CLD-022, CLD-C01).
- GitHub Actions OIDC hardening guide — GitHub — https://docs.github.com/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect — registro: REF-124. Federação do CI (CLD-006).

Mapeamentos a normas são indicativos e não declaram conformidade nem certificação.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M02 — Modelagem de ameaças e arquitetura | Dono do isolamento multi-tenant e Zero Trust; M11 aplica em contas e clusters | CLD-001, CLD-C02 |
| M03 — Identidade e autorização | Dono de SSO/federação e ciclo de vida de identidades; M11 cobre IAM de cloud e de workload | CLD-002, CLD-004, CLD-006, CLD-015 |
| M04 — PAM e *insider risk* | Dono de contas privilegiadas e *break-glass*; M11 aplica à raiz/global admin | CLD-002, CLD-005, CLD-C05 |
| M05/M06 — Aplicações e APIs | SSRF e injeção em código/eventos; M11 cobre a proteção de metadados e funções | CLD-007, CLD-012 |
| M07 — Dados, criptografia e segredos | Dono de KMS, cofres e rotação; M11 integra com cloud e Kubernetes | CLD-006, CLD-009, CLD-019, CLD-025 |
| M08 — Bancos e armazenamento | Dono do *hardening* interno de dados; M11 cobre exposição e criptografia no recurso cloud | CLD-009 |
| M09 — SO e endpoints | Dono de *hardening* de SO de VMs e nós | CLD-021 |
| M10 — Redes, DNS, TLS | Dono de segmentação e egress; M11 cobre construções cloud e NetworkPolicy | CLD-011, CLD-018 |
| M12 — DevSecOps e CI/CD | Dono de pipelines, *runners*, registries e segredos no CI | CLD-006, CLD-014, CLD-022, CLD-024 |
| M13 — Cadeia de suprimentos | Dono de proveniência de imagem base, SBOM e assinatura | CLD-014, CLD-017, CLD-C03 |
| M14 — *Logging* e detecção | Dono da centralização, detecção, resposta e anomalias de custo | CLD-008, CLD-020, CLD-025, CLD-C01, CLD-C06 |
| M15 — *Backup* e resiliência | Dono de backup do etcd, de *state* e de dados | CLD-020, CLD-023 |
| M17 — Terceiros | Provedores de nuvem e MSP como terceiros; responsabilidade compartilhada | CLD-001 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Cloud & Infrastructure Security — instância Cloud/Kubernetes/IaC (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-001 a RC-019, RC-079, RC-081, RC-082, RC-084) |
