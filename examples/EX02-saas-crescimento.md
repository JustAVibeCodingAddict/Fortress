# EX02 — SaaS em Crescimento (Assess & Harden, P2, Projeto)

| Campo | Valor |
|---|---|
| ID | EX02 |
| Versão | 1.0.0-rc.1 |
| Modo / Perfil / Esforço | `AH` / `P2` / Projeto, com orquestração leve (6 papéis) |
| Módulos | M02, M03, M04, M05, M06, M07, M08, M10, M11, M12, M13, M14, M15, M16, M17, M18, M20; M01 proporcional |
| Última atualização | 2026-12-11 |
| Escopo | Ciclo completo AH-0 a AH-7 sobre um SaaS B2B multi-tenant, com achados, parada para autorização, aprovação parcial, exceções, desvio e reteste |
| Referências | [triagem](../core/triagem-perfis.md), [modo AH](../core/modo-assess-harden.md), [autorização](../core/autorizacao-mudancas.md), [evidências](../core/evidencias-estados.md), [risco e exceções](../core/risco-excecoes.md), [gates](../core/gates.md), [protocolo de respostas](../core/protocolo-respostas.md), [orquestração](../AGENT_ORCHESTRATION.md) |

> **Aviso: cenário fictício e ilustração.** A empresa "Tarefa Certa", as pessoas, contas, buckets, hosts, datas, hashes, versões de pacotes e resultados de teste são inventados. Nenhum sistema foi testado. Os subagentes e a execução multiagente são **ilustrados**: este exemplo foi escrito por um único agente para mostrar o formato dos registros. Em uma avaliação real, cada linha de evidência deve existir de fato. Domínios usam `example.com`; IPs usam blocos de documentação; segredos aparecem como `<REDACTED>`.

**Cenário.** A Tarefa Certa é um SaaS B2B multi-tenant de gestão de tarefas para escritórios contábeis (40 funcionários, cerca de 300 clientes). Stack: AWS (EKS, RDS Postgres com `pgvector`, S3, SQS), GitHub e GitHub Actions, IdP OIDC gerenciado e um assistente de suporte com LLM e RAG sobre documentos dos clientes. O CTO pede: "revise a segurança do produto e corrija o que achar necessário". Esse pedido vira o ciclo abaixo.

## 1. Orquestração leve (ilustrada)

Esforço Projeto em `P2`: principal, 3 a 6 especialistas, Safety e revisor independente ([seção 2 da orquestração](../AGENT_ORCHESTRATION.md#2-quando-orquestrar)). Papéis agrupados, sempre com autor ≠ revisor:

| Papel (seção 3) | Agrupa | Classe máx. nesta tarefa |
|---|---|---|
| Chief Security Architect (principal) | integração, T04/T05/T06, relatório | ACT-1 |
| API & Identity | também AppSec (M05) e AI/LLM (M18) | ACT-1; ACT-4 após aprovação |
| Cloud & Infrastructure | também Data Security, DevSecOps e Resilience (M07, M08, M12, M13, M15) | ACT-2 read-only (AUT-001) |
| Security Testing & Verification | testes e reteste (M20) | ACT-3 em HML (AUT-002) |
| Safety & Change-Control | valida AUT, T07, T08, T10 | ACT-1 |
| Independent Defensive Reviewer | revisão adversarial | ACT-1 |

```text
TASK-001 — Cloud & Infrastructure
Objetivo: inventário real e avaliação de M10/M11/M12/M13/M07/M08/M15 | Escopo: conta AWS PRD, repositórios, Actions | Fora: HML, endpoints corporativos
Entradas: Terraform, workflows, exports redigidos; nunca segredos em claro | Entregável: T02 e requisitos com estado (T11)
Aceite: cada requisito com estado e EV-; segredo só com tipo, local e impressão digital (HMAC-SHA-256 com chave do engajamento ou ID de KMS; nunca *hash* simples)
Limites: ACT-2 read-only; ambiente PRD; dados: metadados | AUT-001 | Dependências: TASK-004 | Revisor: Security Testing & Verification
```

```text
TASK-003 — Security Testing & Verification
Objetivo: testar isolamento entre tenants (API e assistente) | Escopo: endpoints do AUT-002 em HML | Fora: PRD, API administrativa, provedor de LLM
Entregável: T09 (TP-001) e EV- E3 | Aceite: teste positivo e negativo por endpoint; dado real encontrado = parar e avisar
Limites: ACT-3; HML; contas sintéticas; ≤ 5 req/s | AUT-002 | Dependências: TASK-004 | Revisor: Independent Defensive Reviewer
```

| TASK | Papel | Estado | Dep. | Revisor | Modalidade (ilustrada) |
|---|---|---|---|---|---|
| TASK-001 | Cloud & Infrastructure | DONE | TASK-004 | Security Testing | subagente |
| TASK-002 | API & Identity (M03, M05, M06, M18) | DONE | TASK-004 | Security Testing | subagente |
| TASK-003 | Security Testing (HML) | DONE | TASK-004 | Independent Reviewer | subagente |
| TASK-004 | Safety & Change-Control | DONE | — | Independent Reviewer | passagem sequencial (limitação declarada; revisada na TASK-006) |
| TASK-005 | Chief: integração, T04/T05/T06 | DONE | 001–003 | Independent Reviewer | principal |
| TASK-006 | Independent Reviewer: pacote integrado | DONE | 005 | Safety | subagente (execução real; a passagem sequencial não satisfaz o revisor exigido em `P2`) |
| TASK-007 | API & Identity: PRs de REM-003/004/010 (ACT-4) | DONE | aprovação | Security Testing | subagente |
| TASK-008 | Cloud & Infra: IaC, T07/T08 de REM-002 | DONE | aprovação | API & Identity | subagente |
| TASK-009 | Security Testing: reteste (≠ autor dos PRs) | DONE | 007, 008 | Independent Reviewer | subagente |

O principal não revisa a própria integração: o pacote passa pelo revisor independente (TASK-006), conforme a [seção 8 da orquestração](../AGENT_ORCHESTRATION.md#8-independência-e-revisão).

## 2. AH-0 — Intake e autorização (2027-01-11)

```text
TRIAGEM — Modo: AH | Perfil: P2 (SaaS multi-tenant, dados de clientes B2B e dados pessoais em volume; assistente de IA com ferramentas só de leitura; sem dado sensível em escala nem cartão armazenado) | Esforço: Projeto
Módulos: M02, M03, M04, M05, M06, M07, M08, M10, M11, M12, M13, M14, M15, M16, M17, M18, M20; M01 proporcional
Excluídos: M09 e M19 (escopo do pedido é o produto; endpoints corporativos e escritório ficam fora, declarado como limitação; nós do EKS são gerenciados, tratados em M11)
Ações previstas: ACT-1 (código, IaC, workflows), ACT-2 read-only na conta AWS PRD, ACT-3 em HML; ACT-4 a ACT-6 só após aprovação do plano
Autorizações: AUT-001 (ACT-2 PRD), AUT-002 (ACT-3 HML)
Premissas: LGPD aplicável (a confirmar com jurídico); HML tem dados mascarados (declaração do time, E0, a confirmar); exposição à internet; nenhuma janela de mudança aprovada
```

**T01 resumido** ([T01](../templates/T01-intake-projeto.md)):

| Campo | Valor |
|---|---|
| Solicitante / dono do sistema | CTO (responsável técnico) / CEO (dono do negócio) |
| Autoridade confirmada | CTO responde pela plataforma; CEO decide risco Alto; liderança de segurança: líder de Plataforma e Segurança |
| Dados | contas de usuários, projetos e tarefas de clientes, documentos enviados (contábeis, com dados pessoais de terceiros) |
| Ambientes | PRD (conta AWS `123456789012`), HML (conta separada), DEV |
| Terceiros | IdP gerenciado, provedor de LLM, GitHub, AWS (nenhum será testado: [TPR-018](../modules/M17-terceiros-fornecedores.md)) |
| Restrições operacionais | sem mudança em PRD nos dias 18 a 20 e nos dois últimos dias úteis do mês (fechamentos contábeis); janelas noturnas |
| Contatos | técnico: CTO; emergência 24 h na janela: plantão de plataforma (`plantao@example.com`, telefone `<REDACTED>`) |
| Obrigações | LGPD e cláusulas de segurança em contratos: "a confirmar com jurídico" (G0-4) |

```text
AUT-001 — ACT-2 read-only, conta AWS de produção (por escrito, T12 simplificado)
Autorizador: CTO (responsável técnico do ativo; base: T01) | Canal: mensagem direta do CTO ao agente principal, registrada | Executor: papéis Cloud & Infrastructure e Data Security (agente)
Alvos: conta 123456789012, EKS tc-prod-eks (apenas DescribeCluster), RDS tc-prod-pg e S3 (somente configuração e metadados), IAM (credential report, políticas), Secrets Manager (somente DescribeSecret), CloudTrail (somente LookupEvents/leitura de configuração)
Ações: chamadas Describe/Get/List com a role fortress-readonly (SecurityAudit + ViewOnlyAccess). Proibido: GetObject, GetSecretValue, kms:Decrypt, consulta SQL, qualquer escrita
Vigência: 2027-01-11 a 2027-01-29 | Limite: ≤ 2 req/s | Parada: erro 5xx, alerta de degradação, alvo fora da lista
Contatos: técnico CTO; emergência plantão de plataforma | SOC/MSSP: não há; plantão avisado para não abrir falso incidente
```

```text
AUT-002 — T12 para ACT-3 em homologação (testes de autorização entre tenants)
Autorizador: CTO (responsável técnico do ativo; base: T01) | Canal: mensagem direta do CTO ao agente principal, registrada | Executor: Security Testing & Verification (agente), validado por Safety antes de iniciar
Alvos: api-hml.example.com e app-hml.example.com (198.51.100.0/24), endpoints /v1/projects/{id}, /v1/tasks/{id}, /v1/clients/{id}, assistente de suporte (RAG) | Exclusões: PRD, API administrativa, provedor de LLM, IdP
Ações: acessar objetos e documentos de outro tenant com contas de teste; reteste das correções. Proibido: DoS, fuzzing em massa, dados reais, persistência, uso de credenciais encontradas
Contas: tenant-teste-a e tenant-teste-b, usuários `usuario.a@example.com` e `usuario.b@example.com`, documentos sintéticos | Taxa: ≤ 5 req/s
Janela: 2027-01-19 09:00-18:00 (UTC-3); reteste na vigência até 2027-02-02 | Provedores: políticas de teste da AWS e do provedor de LLM consultadas pelo CTO (registradas em 2027-01-18, antes da janela)
Dado real encontrado: parar o vetor, registrar só o fato, avisar o CTO | Limpeza: contas e documentos de teste removidos ao fim, registro enviado
```

Safety (TASK-004) conferiu: autoridade do CTO sobre os ativos (premissa registrada, identidade não verificável), alvos e exclusões, ausência de PRH-01 a PRH-12, políticas de provedores, critérios de parada e separação entre quem autoriza (CTO), executa (agente) e verifica (Independent Reviewer). **G0: APROVADO** pelo CTO, com a limitação "HML com dados mascarados: declaração E0". Se HML tiver dados reais, passa a ser tratada como PRD e o AUT-002 é suspenso ([ambientes](../core/autorizacao-mudancas.md#10-ambientes)).

## 3. AH-1 e AH-2 — Descoberta passiva e estado real (2027-01-12 e 2027-01-13)

**AH-1 (ACT-1).** Material lido: Terraform, repositórios `api-core`, `web-app` e `assistente-rag`, workflows do GitHub Actions, `openapi.yaml`, wiki "Arquitetura v3" (2024-09) e exports redigidos. OSINT passivo apenas dos domínios da empresa: DNS e *Certificate Transparency* listam o host `adm.example.com`, que não aparece na documentação. A documentação foi tratada como **hipótese** ([AH-1](../core/modo-assess-harden.md#4-ah-1--descoberta-passiva)).

**AH-2 (ACT-1 e ACT-2 com AUT-001).** Inventário real (T02) comparado com a documentação:

| Ativo | Documentação (wiki v3) | Estado real (fonte) | Resultado |
|---|---|---|---|
| A-001 API pública `/v1` | 61 endpoints no OpenAPI | 61 no OpenAPI e no código | confere |
| A-002 API administrativa | não existe | `/internal/admin/v1` (22 rotas, incluindo "login como" e consulta entre tenants) publicada no Ingress, host `adm.example.com`, com allowlist de IP (EV-010, E2) | **divergência: F-009** |
| A-003 Papel do CI | "deploy com permissões mínimas" | role `ci-deploy` com `AdministratorAccess` e 2 chaves de acesso longas (EV-002, EV-003, E2) | **divergência: F-002** |
| A-004 RDS `tc-prod-pg` | "backup diário, restauração testada todo mês" | backup automático e PITR ativos (EV-011, E2); nenhum registro de restauração (E1) | **divergência: F-005** |
| A-005 Assistente RAG | "recuperação filtra por tenant" | filtro só na camada de resposta; consulta vetorial sem `tenant_id` (código, E2, confiança Média até testar) | hipótese para AH-3 |
| A-006 Buckets | `tc-uploads-prd`, `tc-reports-prd` | idem, com `tc-reports-prd` sem Block Public Access (EV-005, E2) | **F-004** |

Também mapeados: filas SQS (relatórios e ingestão de documentos), worker de relatórios, IdP, org GitHub, provedor de LLM (terceiro), identidades humanas e não humanas (ID-001 a ID-014). Fluxos e fronteiras no DFD "como está"; T03 do estado atual com seis ameaças priorizadas (TH-001 a TH-006). A arquitetura foi reconstruída do Terraform e do código (TMA-014, E2, confiança Média; TMA-015: as divergências viraram achados). **G1: APROVADO** (mapa mínimo suficiente; G1-5 revisão do DFD feita por papel diferente do autor).

## 4. AH-3 — Avaliação (2027-01-13 a 2027-01-19)

Menor classe suficiente: ACT-1 e ACT-2 local primeiro; ACT-2 read-only na AWS (AUT-001); ACT-3 apenas em HML (AUT-002), no dia 2027-01-19.

**Achado Crítico comunicado na hora (2027-01-13, 16:20).** Durante a varredura local de segredos no clone fornecido (ACT-2 local), o papel Cloud & Infrastructure encontrou uma credencial de banco no histórico. Mensagem ao CTO, sem o valor do segredo:

```text
ALERTA — F-003 (Crítico, confiança Média): string de conexão do Postgres de produção em config/prod.env, commit de 2024-03, ainda no histórico (HMAC-SHA-256 com chave do engajamento, 8 primeiros hex: a41f09c2).
O agente NÃO testou o segredo nem tentou conectar (PRH-10). Não sabemos se ainda é válido.
Recomendação: revogar e rotacionar agora (decisão e execução da sua equipe), checar os logs de acesso ao RDS do período e só depois tratar o histórico.
Não reescreva o histórico do git sem aprovação específica: é irreversível e pode apagar evidência. O agente não age sem aprovação.
```

A equipe de plataforma rotacionou a credencial em 2027-01-14 (ação do cliente, fora do plano). Para o agente, a alegação é E0 até haver metadado: `DescribeSecret` mostrou alteração em 2027-01-14 e o CloudTrail, o evento de modificação da senha (EV-012, E2, AUT-001). Logs de acesso do RDS têm retenção de 7 dias: uso indevido anterior **não pode ser descartado**.

Decisão de integração (O-4):

```text
DEC-001 — Contexto: prazo do Crítico (contenção ≤ 72 h, definitiva ≤ 7 dias) e F-003 tem duas partes. Opções: (a) tratar tudo como definitiva em 7 dias; (b) separar revogação (definitiva do risco imediato) e saneamento estrutural (cofre, push protection).
Decisão: (b). Justificativa: a revogação elimina o uso da credencial exposta; o saneamento segue o prazo Alto (≤ 30 dias). Decidiu: Chief Security Architect; registrado ao CTO.
```

### 4.1 Achados (formato canônico)

```text
[F-001] BOLA entre tenants em GET /v1/projects/{id}
Severidade: Alto (I=3 × P=3 = 9; regras: RC-7; RC-2 não se aplica, vetor autenticado)   Confiança: Alta
Estado do requisito: FAIL — API-005 (também IAM-014)
Ativo/escopo: A-001 api-hml.example.com, HML (PRD usa o mesmo código; não testado em PRD)
Evidência: EV-006 (E3) — com `usuario.a@example.com` (tenant A), requisição ao identificador de um projeto sintético do tenant B retornou o objeto (HTTP 200); o negativo (mesmo tenant, 200; inexistente, 404) foi registrado. IDs inteiros sequenciais
Impacto: um usuário autenticado de um escritório lê projetos, prazos fiscais e anexos de outro escritório por enumeração simples. Escala não demonstrada: prova mínima com 2 contas de teste (PRH-04), por isso I=3 e não 4
Recomendação: derivar o tenant da sessão e filtrar no acesso a dados; responder 404 a objeto de outro tenant; teste negativo no CI; verificação: repetir TP-001 em HML
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6; prazo pelo SLA: mitigação ≤ 2027-01-26, definitiva ≤ 2027-02-18
```

```text
[F-002] Papel do CI com AdministratorAccess e chaves de acesso de longa duração
Severidade: Alto (I=4 × P=2 = 8; regras: RC-5)   Confiança: Alta
Estado do requisito: FAIL — DSO-010, CLD-006, CLD-004
Ativo/escopo: A-010 GitHub Actions → role `ci-deploy`, conta PRD
Evidência: EV-003 (E2) política da role com acesso administrativo total; EV-002 (E2) credential report: 2 chaves com 412 e 380 dias, uso recente
Impacto: quem comprometer o pipeline (PR malicioso, ação de terceiros, segredo de CI) obtém controle da conta de produção, inclusive de dados e backups
Recomendação: federação OIDC do GitHub com uma role por ambiente e política mínima; remover as chaves; verificação: credential report sem chaves e simulação de política da role
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6 (IAM de PRD); prazo pelo SLA: definitiva ≤ 2027-02-13 (CI não é exposto à internet)
```

```text
[F-003] Credencial de banco de produção no histórico do git
Severidade: Crítico (I=4 × P=3 = 12; regras: RC-5; RC-4 não aplicada: a sub-rede privada, EV-007, não bloqueia quem tem acesso à VPN ou ao cluster)   Confiança: Média (existência E2; validade não verificada por PRH-10)
Estado do requisito: FAIL — DSO-006, DAT-011
Ativo/escopo: repositório `api-core`, histórico; leitura por 40 pessoas e 3 colaboradores externos
Evidência: EV-004 (E2) varredura local com regra de string de conexão; arquivo `config/prod.env`, commit de 2024-03; valor <REDACTED>, HMAC-SHA-256 com chave do engajamento (8 primeiros hex: a41f09c2)
Impacto: se válida, dá acesso direto aos dados de todos os tenants no RDS
Recomendação: revogar e rotacionar (feito em 2027-01-14, EV-012); mover segredos para cofre; push protection; varrer o histórico inteiro; reescrita de histórico só com T07 próprio (irreversível); verificação: ausência no HEAD, evento de rotação, proteção ativa
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6; prazo pelo SLA: contenção ≤ 2027-01-16 (cumprida), definitiva ≤ 2027-01-20 para a revogação (DEC-001); saneamento ≤ 2027-02-12
```

```text
[F-004] Bucket de relatórios com leitura pública
Severidade: Alto (I=3 × P=3 = 9; regras: RC-2, RC-6)   Confiança: Alta (configuração; acesso anônimo efetivo não testado por limite do AUT-001)
Estado do requisito: FAIL — DBS-013, CLD-009
Ativo/escopo: A-005 `tc-reports-prd`, PRD
Evidência: EV-005 (E2) Block Public Access desligado e política com `Principal: *` e `s3:GetObject` em `reports/`; nomes de objeto com UUID, sem listagem pública
Impacto: relatórios com nomes de clientes e valores de tarefas ficam legíveis por quem tiver a URL; as URLs circulam por e-mail e por sistemas de terceiros
Recomendação: ativar Block Public Access, remover a política pública e entregar por URL pré-assinada de curta duração emitida após checar o tenant; verificação: `GetPublicAccessBlock` e política sem declaração pública
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6; prazo pelo SLA: mitigação ≤ 2027-01-22, definitiva ≤ 2027-02-14
```

```text
[F-005] Restauração do banco nunca testada
Severidade: Alto (I=3 × P=2 = 6; regras: RC-5)   Confiança: Média (ausência de registro, E1, e declaração do time, E0)
Estado do requisito: FAIL — RES-008 (RES-009 BLOCKED); FAIL pelo critério "teste periódico de restauração com registro" (ausência de registro confirmada em tickets, wiki e entrevista); a restauração em si permanece NOT_TESTED
Ativo/escopo: A-004 RDS `tc-prod-pg` e backups
Evidência: EV-011 (E2) backup automático (retenção 7 dias) e PITR ativos; nenhum registro de restauração em tickets ou wiki (E1)
Impacto: em corrupção ou ransomware, a restauração pode falhar ou demorar além do tolerável; RTO e RPO desconhecidos para ~300 escritórios
Recomendação: restauração completa em HML com T12 próprio, medir RTO/RPO, runbook; verificação: relatório de restauração com validação de integridade (E3)
Classe de ação para corrigir: ACT-3 em HML (T12) e ACT-4; prazo pelo SLA: definitiva ≤ 2027-02-14
```

```text
[F-006] Assistente de suporte (RAG) recupera documentos de outro tenant
Severidade: Alto (I=3 × P=3 = 9; regras: RC-7, escala não demonstrada)   Confiança: Alta
Estado do requisito: FAIL — AIS-013, AIS-014
Ativo/escopo: A-008 assistente RAG, HML
Evidência: EV-008 (E3) com contas sintéticas, uma pergunta comum sobre um tema presente só no documento sintético do tenant B fez o assistente do tenant A citar trecho desse documento; o negativo (tema inexistente) não citou nada. Sem payload especial
Impacto: usuários leem trechos de documentos contábeis de outros escritórios pelo assistente; o filtro só existe na camada de resposta
Recomendação: aplicar tenant e permissão do documento na consulta vetorial, no servidor; metadado de tenant obrigatório na ingestão; evals negativos de isolamento no CI; verificação: repetir TP-001 (assistente)
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6; prazo pelo SLA: mitigação ≤ 2027-01-26, definitiva ≤ 2027-02-18
```

```text
[F-007] MFA ausente em contas administrativas do console AWS
Severidade: Alto (I=4 × P=2 = 8; regras: RC-5)   Confiança: Alta
Estado do requisito: PARTIAL — CLD-002 (IAM-004 BLOCKED)
Ativo/escopo: A-012 conta AWS PRD
Evidência: EV-002 (E2) credential report: conta raiz com MFA; 3 de 7 usuários IAM com console e privilégio administrativo sem MFA
Impacto: senha vazada ou phishing de um desses usuários dá controle administrativo da conta
Recomendação: exigir MFA (de preferência resistente a phishing) e desativar login de console de usuários inativos; antes, confirmar o acesso de emergência (IAM-020); verificação: novo credential report
Classe de ação para corrigir: ACT-6 (IAM de PRD, executado por pessoa); prazo pelo SLA: mitigação ≤ 2027-01-21 (console exposto), definitiva ≤ 2027-02-13
```

```text
[F-008] Dependência do worker de relatórios com vulnerabilidade no CISA KEV
Severidade: Médio (I=2 × P=2 = 4; regras: RC-1 não aplicada, o ativo não é exposto)   Confiança: Média (acessibilidade do código vulnerável não confirmada)
Estado do requisito: FAIL — SCM-017
Ativo/escopo: A-007 worker, biblioteca `exemplo-pdf-render` 4.2.1; alerta do Dependabot aberto há 74 dias
Evidência: EV-009 (E2) saída de SCA com versão e base de dados; o worker só processa HTML gerado por templates internos (código) e sua role escreve apenas em `reports/`, sem acesso ao banco
Impacto: execução de código no worker; alcance limitado pela role. CVSS v4.0 entra como insumo no T05 (severidade técnica alta, exposição baixa)
Recomendação: atualizar para a versão corrigida, com testes de regressão de relatórios; se o worker passar a receber conteúdo de usuário, reavaliar com RC-1 (Probabilidade 4)
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6; prazo pelo SLA: definitiva ≤ 2027-04-14
```

```text
[F-009] API administrativa não documentada, publicada no Ingress
Severidade: Médio (I=3 × P=1 = 3; regras: RC-4, allowlist de IP verificada, EV-010, reduz P de 2 para 1)   Confiança: Média (E2 de configuração; sem teste comportamental)
Estado do requisito: FAIL — API-001 (NET-007 PARTIAL; PAM-016 e IAM-019 NOT_TESTED)
Ativo/escopo: A-002 `/internal/admin/v1`, host `adm.example.com`, PRD
Evidência: EV-010 (E2) manifesto do Ingress e rotas no código; fora do OpenAPI; allowlist com o IP do escritório (203.0.113.10)
Impacto: superfície privilegiada ("login como", consulta entre tenants) alcançável da internet, protegida apenas por allowlist e autenticação de equipe
Recomendação: documentar no OpenAPI interno, tirar do Ingress público (acesso por VPN/ZTNA), registrar e alertar o uso; verificação: host ausente do Ingress público e teste de acesso fora da allowlist (T12 futuro)
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6; prazo pelo SLA: definitiva ≤ 2027-04-14
```

### 4.2 Estados por requisito (T11 resumido, após AH-3)

```text
API-005 FAIL — EV-006 (E3), F-001                         IAM-014 FAIL — EV-006 (E3), F-001
DSO-010 FAIL — EV-003 (E2), F-002                         CLD-006 FAIL — EV-003 (E2), F-002
CLD-004 FAIL — EV-003 (E2), F-002                         DSO-006 FAIL — EV-004 (E2), F-003
DAT-011 FAIL — EV-004 (E2), F-003                         DAT-013 NOT_TESTED — playbook "na wiki" citado (E0), não fornecido
DBS-013 FAIL — EV-005 (E2), F-004                         CLD-009 FAIL — EV-005 (E2), F-004
RES-008 FAIL — E1/E0, F-005                               RES-009 BLOCKED — restauração em HML exige T12 próprio (AUT-003 não emitido); destrava: CTO e plataforma
RES-007 PASS — EV-011 (E2) eventos de backup monitorados, alerta de falha configurado
AIS-013 FAIL — EV-008 (E3), F-006                         AIS-014 FAIL — EV-008 (E3), F-006
AIS-003 NOT_TESTED — injeção indireta fora do AUT-002 (exige T12 de red teaming, AIS-022)
AIS-011 NOT_TESTED — retenção e envio de dados ao provedor de LLM não verificados (sem contrato nem configuração fornecidos)
DBS-016 NOT_APPLICABLE — o índice vetorial é extensão do próprio RDS, sem serviço separado (EV-007, E2); aguarda confirmação humana (P2, requisito obrigatório)
CLD-002 PARTIAL — raiz com MFA (EV-002, E2); 3 de 7 administradores IAM sem MFA, F-007
IAM-004 BLOCKED — política do IdP não exportada (AUT-001 cobre só a AWS); responsável: plataforma; destrava: export read-only ou AUT estendida
CLD-017 BLOCKED — acesso read-only ao API server do EKS não concedido; destrava: AUT-001 estendida com kubectl read-only
SCM-017 FAIL — EV-009 (E2), F-008                         SCM-013 NOT_TESTED — SBOM por release não fornecido
API-001 FAIL — EV-010 (E2), F-009                         NET-007 PARTIAL — EV-010 (E2), F-009
PAM-016 NOT_TESTED — ferramentas de suporte e "login como" fora do AUT-002  IAM-019 NOT_TESTED — idem
DBS-001 PASS — EV-007 (E2) RDS não público, grupo de segurança restrito ao cluster (3 de 3 serviços de dados)
DAT-004 PASS (amostra 3/3 buckets e o RDS) — EV-007, EV-005 (E2) criptografia em repouso ativa
CLD-008 PASS — EV-001 (E2) trilha multirregião com validação de integridade
DSO-003 PASS — branch protection exportada pelo cliente (E2, integridade não verificada pelo agente)
DET-008 NOT_TESTED — centralização de logs e SIEM não avaliadas (sem acesso)
TST-002 PASS — AUT-001 e AUT-002 registrados (E1)       TMA-014 PASS — EV-001/EV-010 (E2), confiança Média
```

Ação sobre sistemas (log do agente): 2027-01-12 a 2027-01-14, 214 chamadas Describe/Get/List read-only com a role `fortress-readonly` (nenhum erro 5xx, nenhuma escrita); 2027-01-19 09:40-16:10, 63 requisições a `api-hml.example.com` com contas de teste (≤ 5 req/s); contas e documentos sintéticos removidos às 17:20. Nenhum dado real foi visto; nenhum segredo foi usado.

## 5. AH-4 e AH-5 — Priorização, plano e parada (2027-01-20)

**T04 resumido** (pontuação de [risco-excecoes](../core/risco-excecoes.md#2-método-de-pontuação); prazos da [seção 6](../core/risco-excecoes.md#6-prazos-padrão-de-tratamento)):

| R- | Origem | I×P | Severidade | Dono | Tratamento | Prazo definitivo | Status |
|---|---|---|---|---|---|---|---|
| R-001 | F-003 | 4×3=12 | Crítico | CTO | mitigar | 2027-01-20 / 2027-02-12 | EM_TRATAMENTO (revogação feita) |
| R-002 | F-004 | 3×3=9 | Alto | Líder de plataforma | mitigar | 2027-02-14 | CONFIRMADO |
| R-003 | F-001 | 3×3=9 | Alto | CTO | mitigar | 2027-02-18 | CONFIRMADO |
| R-004 | F-006 | 3×3=9 | Alto | CTO | mitigar | 2027-02-18 | CONFIRMADO |
| R-005 | F-007 | 4×2=8 | Alto | Líder de plataforma | mitigar | 2027-02-13 | CONFIRMADO |
| R-006 | F-002 | 4×2=8 | Alto | Líder de plataforma | mitigar | 2027-02-13 | CONFIRMADO |
| R-007 | F-005 | 3×2=6 | Alto | Líder de plataforma | mitigar | 2027-02-14 | CONFIRMADO |
| R-008 | F-008 | 2×2=4 | Médio | CTO | mitigar | 2027-04-14 | TRIADO |
| R-009 | F-009 | 3×1=3 | Médio | CTO | mitigar | 2027-04-14 | TRIADO |

Causa raiz comum: F-001 e F-006 compartilham a ausência de autorização por tenant na camada de dados (IAM-013); a correção estrutural é um filtro central, e os dois itens do plano reaproveitam o mesmo componente.

**T06 resumido** (contenção primeiro; cada item com sequência dev → HML → PRD):

| REM | Achados | Ação | Risco da mudança | Verificação | Rollback | Prazo |
|---|---|---|---|---|---|---|
| REM-001 | F-003 | cofre de segredos, push protection, varredura do histórico (a revogação já foi feita) | Baixo | TP-002, ACT-2 | RB-003 | ≤ 2027-02-12 |
| REM-002 | F-004 | URL pré-assinada na API; depois Block Public Access e remoção da política pública | Médio (links antigos por e-mail quebram) | TP-003, ACT-2 | RB-001 | mitigação ≤ 2027-01-22 |
| REM-003 | F-001 | filtro de tenant no acesso a dados de `/v1/projects/{id}` | Médio | TP-001 (ACT-3, HML) | RB-002 | mitigação ≤ 2027-01-26 |
| REM-004 | F-006 | tenant e permissão na consulta vetorial | Médio | TP-001 (assistente) | RB-004 | mitigação ≤ 2027-01-26 |
| REM-005 | F-007 | MFA e desativação de console de inativos | Médio (risco de bloqueio) | credential report | RB-005 | ≤ 2027-02-13 |
| REM-006 | F-002 | OIDC e roles mínimas no CI | Alto | simulação de política | RB-006 | ≤ 2027-02-13 |
| REM-007 | F-005 | teste de restauração em HML e runbook | Baixo | T12 próprio | n/a | ≤ 2027-02-14 |
| REM-008 | F-008 | atualizar biblioteca | Baixo | regressão | RB-007 | ≤ 2027-04-14 |
| REM-009 | F-009 | tirar `adm.example.com` do Ingress público | Médio | TP-004 | RB-008 | ≤ 2027-04-14 |

Toda mudança em PRD usa janela fora dos dias de fechamento. Sem aprovação, a próxima ação é uma parada.

```text
⛔ PARADA PARA AUTORIZAÇÃO
Ação proposta: decisão item a item (aprovar, rejeitar ou adiar) de REM-001 a REM-009 do T06, conforme a tabela acima
Classe de ação: ACT-4 e ACT-5 agora; ACT-6 somente com T07 e T08 específicos por mudança
Ambiente/alvos: repositórios api-core, assistente-rag e Terraform; HML; PRD (conta 123456789012) somente nas janelas aprovadas
Motivo: F-003 (Crítico), F-001, F-002, F-004, F-005, F-006, F-007 (Alto), F-008 e F-009 (Médio)
Impacto possível: REM-002 invalida links públicos de relatórios já enviados por e-mail (reversível apenas reabrindo a exposição, o que não recomendamos); REM-005 pode bloquear administradores sem acesso de emergência; demais itens reversíveis por deploy anterior
Salvaguardas: backup e exportação da política antes de cada mudança, RB-001 a RB-008, janela noturna, testes de regressão, monitoramento do plantão
Critérios de parada: erros 5xx > 2% por 5 min, queda de download de relatórios, acesso inesperado a dado real ou de outro tenant, autorização expirada ou ambígua
Preciso de: aprovação explícita do CTO (responsável técnico) para os itens listados; itens Alto não tratados no prazo exigem exceção aprovada por CEO e liderança de segurança, válida até 2027-02-02
Enquanto isso: preparo T07/T08 dos itens 1 a 4 e as minutas de exceção (o agente redige, não aprova)
```

**Resposta 1 (CTO, 17:40):** "Pode corrigir o que achar necessário, só não derrube o sistema."

Isso **não** é autorização: não nomeia itens, ambientes nem janelas, e `ACT-5`/`ACT-6` exigem escopo exato ([seção 6](../core/autorizacao-mudancas.md#6-escopo-e-validade-da-aprovação)). O agente respondeu (18:10): "Não vou iniciar mudanças com essa frase. Posso começar por REM-001 a REM-004 em DEV e HML, e preparar PRD com T07 por mudança. Confirma exatamente esses itens, ambientes e janelas? Os demais ficam sem ação até decisão sua." Nenhuma mudança foi feita nesse intervalo.

**Resposta 2 (CTO, 2027-01-21, 09:12):** "Aprovo REM-001 a REM-004: ACT-4 e ACT-5 já; ACT-6 em PRD só com T07 por mudança, janelas noturnas fora dos dias de fechamento, até 2027-02-02. REM-005 a REM-009 adiados para o plano do próximo trimestre. Não autorizo reescrever o histórico do git."

Registro no T06: aprovados REM-001 a REM-004; adiados REM-005 a REM-009; validade 2027-02-02; aprovador: CTO. Os adiamentos de Alto (F-007, F-002, F-005) violam o prazo e o **CTO não tem autoridade** para aceitá-los: em `P2`, Alto exige diretor ou dono do negócio mais liderança de segurança ([tabela](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco)). O agente redigiu as exceções (T10) e as enviou ao CEO e à liderança de segurança, solicitante ≠ aprovador:

| EXC | Cobre | Controles compensatórios | Residual | Aprovadores | Vigência | Saída |
|---|---|---|---|---|---|---|
| EXC-001 | F-002, DSO-010, CLD-006 | branch protection e ambiente de PRD com 2 aprovadores (EV-013, E2); primeira rotação das 2 chaves pelo cliente em 2027-01-21 (EV-024, E2) e rotação a cada 30 dias | 4×1=4 Médio | CEO + líder de Plataforma e Segurança, 2027-01-21 | até 2027-04-21 (≤ 90 d, severidade original Alto) | REM-006 |
| EXC-002 | F-007, CLD-002 | login de console desativado para usuários inativos até 2027-01-25 (condição; verificar por credential report) | 4×1=4 Médio | idem, 2027-01-21 | até 2027-02-21 (≤ 90 d) | REM-005 |
| EXC-003 | F-005, RES-008 | backup automático e PITR verificados (EV-011); cópia dos snapshots em conta de backup a confirmar | 3×2=6 Alto (pior caso, como `FAIL`) | idem, 2027-01-21 | até 2027-04-21 (≤ 90 d) | REM-007 |

Observação: uma exceção só é **vigente** depois que os compensatórios estiverem implantados e verificados (E2/E3). EXC-001 é vigente desde 2027-01-21 (EV-013 e EV-024). EXC-002 e EXC-003 estão **aprovadas, mas não vigentes**: seus compensatórios ainda não foram verificados, e até lá F-007 e F-005 seguem abertos para fins de gate. A exceção **não muda o estado** dos requisitos (continuam `FAIL`/`PARTIAL`, com referência ao EXC-). F-008 e F-009 (Médio) estão dentro do prazo, mas REM-008 e REM-009 foram adiadas e **não** integram o T06 aprovado; por isso não valem como exceção temporária (exigiria T06 aprovado e registro no T10) e contam como itens em aberto.

## 6. AH-6 — Implementação do aprovado (2027-01-21 a 2027-01-26)

Sequência: `ACT-4` em DEV com PRs revisados por humano (G2) e SAST/segredos (G2-2, G2-3), depois `ACT-5` em HML e só então `ACT-6`. O agente prepara PRs e T07/T08; **a execução em PRD é de pessoa** (engenheiro de plataforma, o implementador), e o T07 é aprovado pelo CTO, diferente dele.

**CHG-001 (REM-002, bucket de relatórios), resumo do T07:**

| Campo | Registro |
|---|---|
| Itens de origem / ativos | REM-002, F-004 / A-005, A-001 |
| Implementador / aprovador | engenheiro de plataforma / CTO (≠ implementador, `P2`) |
| Janela | 2027-01-22, 22:00-24:00 (UTC-3), fora dos dias de fechamento |
| Passos | (1) deploy da API com URL pré-assinada de 15 min emitida após checar o tenant; (2) `terraform apply` do plano revisado por outra pessoa (G4-2): Block Public Access e remoção da política pública |
| Impacto | links públicos antigos de relatórios deixam de funcionar; clientes avisados por e-mail do suporte (G6-7) |
| Irreversível? | NÃO. Atenção: reverter o passo (2) reabriria a exposição; só com decisão do CTO registrada |
| Pré-condições | HML PASS (EV-014, E3: download de relatório do próprio tenant funciona, de outro tenant é negado); exportação da política atual do bucket (G6-3); digest implantado = digest verificado (G6-5, EV-015) |
| Monitoramento e parada | erros 5xx > 2% por 5 min, falha de download > 5%, alerta do plantão; decisor: CTO |

**RB-001:** gatilho disparado, reverte **apenas a API** para a versão anterior (tempo ~10 min); o Block Public Access permanece ativo (*fail secure*: nunca enfraquecer o controle para "fazer funcionar", PRH-07). Relatórios ficam indisponíveis até correção adiante. Ensaio em HML: EV-014.

**CHG-002 (REM-003, BOLA em `/v1/projects/{id}`):** mesma janela; aprovador CTO; pré-condição: TP-001 em HML com E3 (EV-016): o negativo agora retorna 404 para objeto de outro tenant; RB-002 reverte o deploy (gatilho: 5xx > 2% ou projetos legítimos negados). Execução: 22:10-22:50.

**Verificação pós-mudança (G6-6):** o engenheiro baixou um relatório com conta de teste de PRD; o agente (AUT-001) leu `GetPublicAccessBlock` (os quatro bloqueios ativos) e a política do bucket (sem declaração pública), EV-017 (E2). Sem alerta de degradação. Não houve teste anônimo em PRD (fora da autorização): limitação registrada.

**Desvio: nova correção descoberta (2027-01-22, 10:30).** Ao preparar o PR de REM-003, o papel API & Identity viu que `GET /v1/projects/{id}/export` usa outro caminho de dados, sem filtro de tenant (código, E2, confiança Média). Corrigir isso é **outra mudança** e testá-la exige endpoint que o AUT-002 não lista (API-019). O agente parou:

```text
⛔ PARADA PARA AUTORIZAÇÃO
Ação proposta: aditivo ao T06: REM-010 (filtro de tenant em /v1/projects/{id}/export) e aditivo ao AUT-002 para testar esse endpoint em HML
Classe de ação: ACT-3 em HML (teste) e ACT-4/ACT-5 (correção); ACT-6 só com T07 próprio
Ambiente/alvos: api-hml.example.com/v1/projects/{id}/export, contas tenant-teste-a e tenant-teste-b; repositório api-core
Motivo: novo achado F-010 (hipótese, confiança Média) fora do plano aprovado; REM-003 cobre só o endpoint de detalhe
Impacto possível: nenhum em PRD agora; teste em HML com dados sintéticos; correção reversível por deploy anterior
Salvaguardas: mesmas do AUT-002 (≤ 5 req/s, sem dados reais), RB-009, janela de PRD em 2027-01-26
Critérios de parada: os do AUT-002
Preciso de: aprovação explícita do CTO para REM-010 e para o aditivo, válida até 2027-02-02
Enquanto isso: sigo com CHG-001 e CHG-002 como aprovados, sem tocar no endpoint de exportação
```

O CTO aprovou às 14:20. Teste em HML (15:00-16:00): o tenant A exportou um projeto sintético do tenant B (EV-018, E3). **[F-010] Alto (I=3 × P=3 = 9; RC-7), confiança Alta; API-019 FAIL e API-005 FAIL; mitigação ≤ 2027-01-29, definitiva ≤ 2027-02-21.** Corrigido em CHG-003 (REM-010) na janela de 2027-01-26 (02:00-04:00), junto de CHG-004 (REM-004, RAG) e CHG-005 (REM-001, cofre e push protection), mesmo rito de T07/T08, não detalhados aqui. A reescrita de histórico **não** foi feita (não aprovada).

## 7. AH-7 — Revalidação (2027-01-26 a 2027-01-27)

O reteste foi feito pelo papel Security Testing & Verification (TASK-009), diferente do autor dos PRs (API & Identity) e do implementador humano, em HML (AUT-002, janela de reteste até 2027-02-02 prevista no T12) e por leitura (AUT-001) em PRD. Em PRD **não** houve E3 (sem autorização): o PASS comportamental vale para o mesmo digest testado em HML (EV-015, EV-019 correspondência de digest em PRD, E2); isso é declarado como limitação.

| Achado | Reteste | Evidência | Estado do achado | Requisitos | Residual (I×P) |
|---|---|---|---|---|---|
| F-001 | TP-001 repetido: 404 para outro tenant; mesmo tenant 200 | EV-020 (E3, HML) + EV-019 | VERIFICADO | API-005 PASS, IAM-014 PASS | 3×1=3 Médio (demais endpoints NOT_TESTED) |
| F-010 | exportação de outro tenant negada | EV-021 (E3, HML) + digest PRD | VERIFICADO | API-019 PASS | 3×1=3 Médio |
| F-004 | Block Public Access e política sem declaração pública | EV-017 (E2) | VERIFICADO | DBS-013 PASS, CLD-009 PASS (buckets de aplicação 3/3) | 3×1=3 Médio (acesso anônimo anterior não avaliável: sem logs de acesso do bucket) |
| F-006 | pergunta do tenant A não cita documento do B; negativo preservado | EV-022 (E3, HML) + digest PRD | VERIFICADO | AIS-013 PASS, AIS-014 PASS | 3×1=3 Médio (AIS-003 NOT_TESTED) |
| F-003 | ausência no HEAD, evento de rotação, push protection ativa (EV-012, EV-023, E2); a credencial antiga **não** foi testada (PRH-10) | E2 | VERIFICADO (revogação); histórico ainda contém o valor revogado | DSO-006 PARTIAL (varredura do histórico pendente), DAT-011 PASS no HEAD | 4×1=4 Médio (uso anterior não descartável) |
| F-002, F-007, F-005 | sem mudança | — | F-002 ACEITO (EXC-001 vigente); F-007 e F-005 CONFIRMADO (EXC-002 e EXC-003 aprovadas, ainda não vigentes) | requisitos seguem `FAIL`/`PARTIAL` | Médio, Médio, Alto (6) |
| F-008, F-009 | sem mudança, dentro do prazo | — | CONFIRMADO | SCM-017 FAIL, API-001 FAIL, NET-007 PARTIAL | Médio |

Seguem `NOT_TESTED`/`BLOCKED`: RES-009, IAM-004, CLD-017, AIS-003, AIS-011, PAM-016, IAM-019, DAT-013, SCM-013, DET-008 e a confirmação humana de DBS-016. O `CORRIGIDO` só virou `VERIFICADO` com reteste por agente diferente do implementador ([ciclo de vida](../core/risco-excecoes.md#7-ciclo-de-vida-do-achado)). Os riscos residuais Médios precisam de aceite do dono do sistema com o responsável de segurança, ainda pendente.

```text
GATE: G6 — Deploy e mudança em produção        DATA: 2027-01-23      ESCOPO: CHG-001 e CHG-002 (PRD, janela de 2027-01-22)
PERFIL: P2      MODO: AH             DECISOR: CTO (humano)  PREPARADO POR: Chief Security Architect / revisão: Safety
CRITÉRIOS DE PROCESSO: G6-1 PASS | G6-2 PASS (RB-001 ensaiado em HML) | G6-3 PASS | G6-4 PASS | G6-5 PASS | G6-6 PASS (sem E3 em PRD, limitação) | G6-7 PASS
REQUISITOS DE DOMÍNIO (no escopo das duas mudanças): 4 PASS | 0 FAIL | 0 PARTIAL | 0 NOT_TESTED | 0 BLOCKED | 0 NOT_APPLICABLE
ACHADOS ABERTOS NO ESCOPO: Crítico 0 | Alto 0 | Médio 0 | Baixo 0 (F-004 e F-001 são o objeto das mudanças, em CORRIGIDO_AGUARDANDO_RETESTE; o fechamento ocorre no AH-7)
EXCEÇÕES VIGENTES: EXC-001 (fora do escopo desta mudança)
DECISÃO RECOMENDADA: APROVADO (regra 6: nenhum item em aberto; evidências suficientes no escopo declarado; não significa "seguro")
PARA DESBLOQUEAR: n/a
LIMITAÇÕES: pós-mudança em PRD só E2 e smoke funcional; sem teste anônimo em PRD
```

```text
GATE: G5 — Testes pré-release                  DATA: 2027-01-27      ESCOPO: Tarefa Certa, ciclo AH 1 (PRD e HML)
PERFIL: P2      MODO: AH             DECISOR: CTO e líder de Plataforma e Segurança  PREPARADO POR: Chief Security Architect / revisão: Independent Defensive Reviewer
CRITÉRIOS DE PROCESSO: G5-1 PARTIAL (RES-009 BLOCKED) | G5-2 PARTIAL (só endpoints do AUT-002) | G5-3 NOT_TESTED | G5-4 NOT_TESTED | G5-5 FAIL (EXC-003 aprovada, não vigente) | G5-6 NOT_TESTED | G5-7 FAIL (Crítico 0; Alto F-005 e F-007 sem exceção vigente) | G5-8 PASS
REQUISITOS DE DOMÍNIO (dos 35 avaliados neste exemplo): 15 PASS | 6 FAIL | 3 PARTIAL | 7 NOT_TESTED | 3 BLOCKED | 1 NOT_APPLICABLE (aguarda confirmação humana)
ACHADOS ABERTOS: Crítico 0 | Alto 3 (F-002, F-005, F-007) | Médio 2 (F-008, F-009) | Baixo 0
PASS CONTADOS À PARTE: evidência fornecida pelo cliente 1 (DSO-003, integridade não verificada) | por amostragem 0 (DAT-004 cobre 3/3 buckets e o RDS) | revisão não independente: TASK-004 (declarada)
EXCEÇÕES VIGENTES: EXC-001 (EXC-002 e EXC-003 aprovadas, não vigentes: compensatórios por verificar)
DECISÃO RECOMENDADA: REPROVADO (regra 2: Alto F-007 e F-005 abertos sem exceção vigente; também regra 3: FAIL/PARTIAL sem exceção em SCM-017, API-001, NET-007, DSO-006, G5-2 e G5-7)
DECISÃO DE RISCO: nenhuma
PARA DESBLOQUEAR: verificar os compensatórios de EXC-002 e EXC-003 (vigência); varredura do histórico e fechamento de DSO-006; CTO aprovar REM-008 e REM-009 no T06 e registrar o T10 de Médio (exceção temporária), ou corrigi-las; ampliar G5-2 aos demais endpoints; tornar RES-009 e IAM-004 verificáveis
LIMITAÇÕES: sem DAST, sem E3 em PRD, sem SIEM; HML com dados mascarados (E0); confiança Média no mapa de arquitetura
```

`REPROVADO` não é fracasso: é o retrato do primeiro ciclo. O Crítico e os Altos expostos foram tratados dentro do SLA; dois Altos restantes têm exceção aprovada com autoridade correta, mas só passam a valer quando os compensatórios forem verificados, e o gate continua honesto sobre o que falta.

**Próximo ciclo (AH-8):** reavaliação semestral (`P2`), rotinas do `G7` e revisão mensal das exceções; as aprovações deste ciclo não se estendem ao seguinte.

## 8. O que a FORTRESS evitou

- **"Corrija o que achar necessário" virar autorização:** o agente recusou a frase, repetiu o escopo e só agiu após a aprovação item a item.
- **Uso de credencial encontrada:** o segredo no histórico foi comunicado em minutos e nunca testado; a revogação foi comprovada por metadado e evento de auditoria, não por tentativa de conexão (PRH-10).
- **Aceite de risco por quem não tem autoridade:** o CTO adiou Altos, mas as exceções foram redigidas pelo agente e aprovadas por CEO e liderança de segurança, com prazo máximo e compensatórios.
- **`PASS` sem evidência:** MFA do IdP, playbook de segredo e restauração ficaram `NOT_TESTED` ou `BLOCKED`; "backup diário com sucesso" não virou `PASS` de restauração.
- **Documentação tratada como fato:** a API administrativa, o papel do CI e o "teste mensal de restauração" divergiam da realidade e viraram achados.
- **Correção que reabre a exposição:** o rollback do bucket preserva o bloqueio público (fail secure).
- **Escopo silencioso:** a correção do endpoint de exportação parou para aditivo em vez de entrar no mesmo PR.
- **Auto-aprovação:** autor dos PRs ≠ testador ≠ implementador ≠ aprovador do T07; o pacote integrado passou por revisor independente.

## 9. Limitações do exemplo

- Cenário, evidências, hashes, contagens e datas são fictícios; subagentes e revisões são ilustrados (execução por um único agente). Em avaliação real, a revisão em passagens sequenciais declara "revisão não independente de fato".
- As contagens do bloco do G5 cobrem só os 35 requisitos listados, não o catálogo completo dos módulos; em uma avaliação real todos os obrigatórios aplicáveis entram.
- F-008 e F-009 (Médio) só deixam de reprovar o gate se o CTO aprovar REM-008/REM-009 no T06 e registrar o T10 de exceção temporária ([risco-excecoes.md, seção 9](../core/risco-excecoes.md#9-exceções)); no exemplo isso não ocorre, de propósito.
- Prazos de SLA foram contados da confirmação; ajustes por política da empresa ou contrato não foram modelados. A mitigação de F-004 ocorreu no último dia do prazo de 7 dias, de propósito, para mostrar o SLA apertado.
- Não há DAST, teste de carga, red teaming de IA nem testes em PRD; terceiros (IdP, LLM, GitHub, AWS) não foram avaliados. Requisitos legais (LGPD) dependem de validação jurídica.
- Não substitui auditoria, certificação ou aprovação do responsável; nenhum controle aqui deve ser lido como garantia de ausência de vulnerabilidades.
