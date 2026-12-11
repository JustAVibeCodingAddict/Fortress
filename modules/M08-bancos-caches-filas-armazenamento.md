# M08 — Bancos de dados, caches, filas e armazenamento

| Campo | Valor |
|---|---|
| ID | M08 |
| Código de requisitos | DBS |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Data Security |
| Autor | Subagente Data Security (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Hardening e controle de acesso de bancos relacionais e NoSQL, caches, filas e streams, object storage, compartilhamentos de arquivos, motores de busca, data lakes/warehouses e bancos vetoriais; isolamento multi-tenant no armazenamento |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), [M07](M07-dados-criptografia-chaves-segredos.md), [M11](M11-cloud-containers-kubernetes-iac.md) |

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

---

## 1. Objetivo e escopo

**Objetivo.** Garantir que as camadas de armazenamento e mensageria (bancos, caches, filas, *streams*, *object storage*, compartilhamentos, busca, *data lakes* e bancos vetoriais) não sejam expostas indevidamente, exijam autenticação forte, apliquem menor privilégio, isolem *tenants* e permitam auditoria, aplicando as decisões de criptografia e segredos do M07.

**Cobre:** *hardening* e exposição de rede dos serviços de dados; autenticação e papéis; TLS até o armazenamento; auditoria de operações privilegiadas e de acesso a dados sensíveis; *patching* de serviços gerenciados e autogerenciados; isolamento multi-tenant no armazenamento (RLS, esquema/banco por *tenant*, regras de BaaS); caches (Redis, Memcached); filas e *streams* (Kafka, RabbitMQ, SQS, Pub/Sub, Service Bus); *object storage*; compartilhamentos SMB/NFS; motores de busca; *data lakes*/*warehouses*; bancos vetoriais (exposição e autenticação).

**Não cobre (módulo dono):**
- Algoritmos, KMS, rotação de chaves e segredos de conexão: M07. Classificação e retenção: M07/M16.
- Backup, restauração, imutabilidade e RPO/RTO: M15 (este módulo referencia versionamento/*object lock*).
- Injeção SQL e consultas no código da aplicação: M05. Autorização por objeto em APIs: M06.
- Arquitetura de isolamento multi-tenant (modelo e decisão): M02; este módulo cobre a imposição no armazenamento.
- Segmentação de rede, *firewalls* e TLS (configuração): M10. Contas de cloud, CSPM e IaC (geral): M11. *Hardening* de SO do servidor: M09.
- Autorização de documentos em RAG e segurança de modelos: M18.
- Acesso privilegiado humano (PAM, *break-glass*): M04. Logs, SIEM e detecção: M14.

**Sistemas abrangidos:** bancos relacionais (PostgreSQL, MySQL/MariaDB, SQL Server, Oracle) e NoSQL (MongoDB, Cassandra, DynamoDB/Cosmos/Firestore), caches, brokers, *buckets*, compartilhamentos, motores de busca (Elasticsearch/OpenSearch), *warehouses* (BigQuery, Snowflake, Redshift, Synapse), bancos vetoriais, em nuvem gerenciada ou autogerenciados.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Serviço de dados exposto à internet (ATT&CK: Exploit Public-Facing Application; Valid Accounts) | Redis, MongoDB, Elasticsearch ou porta de banco aberta sem autenticação | Vazamento, ransomware, execução remota | DBS-001, DBS-002, DBS-010, DBS-016 |
| Credenciais padrão ou fracas (CWE-1392, CWE-521) | Conta administrativa com senha de instalação | Acesso total | DBS-002 |
| Privilégio excessivo da aplicação (CWE-250) | Aplicação conectada como dono do esquema; injeção resulta em `DROP` | Perda ou adulteração de dados | DBS-003 |
| Interceptação entre aplicação e dados (STRIDE: Information Disclosure) | Conexão sem TLS entre aplicação e banco/cache/broker | Vazamento, adulteração | DBS-004 |
| Quebra de isolamento entre *tenants* (CWE-639, OWASP API1) | Consulta sem filtro de `tenant_id`; regra de BaaS aberta | Vazamento entre clientes | DBS-008, DBS-009, DBS-C05 |
| Chave de serviço de BaaS exposta no cliente | `service_role` embutida em aplicativo móvel/SPA | Contorna RLS e regras | DBS-009 |
| *Bucket* público ou política permissiva (CWE-732) | Listagem pública de objetos com dados pessoais | Vazamento em massa | DBS-013, DBS-014 |
| URL pré-assinada longa ou reutilizável | URL válida por semanas compartilhada em mensagens | Acesso indevido persistente | DBS-014 |
| Mensagem envenenada ou forjada em fila (STRIDE: Tampering) | Consumidor processa mensagem malformada ou de produtor não autorizado | Falha em cascata, execução de ação indevida | DBS-011, DBS-012, DBS-C01 |
| Abuso de comandos perigosos em cache | `CONFIG`, `FLUSHALL`, `EVAL` ou módulos usados por invasor | Persistência, destruição, execução | DBS-010 |
| Falta de trilha de auditoria | Operador exporta tabela sensível sem registro | Ocultação de exfiltração | DBS-006 |
| Sistema sem patch ou fora de baseline | Banco autogerenciado com CVE explorada conhecida | Comprometimento | DBS-007 |
| Compartilhamento de arquivos mal configurado | Export NFS para `*`, SMB sem *signing* | Acesso, retransmissão de credenciais | DBS-015 |
| Dados em *data lake* sem controle de coluna/linha | Analista lê colunas pessoais em claro | Uso indevido | DBS-017 |
| Acesso direto e ad hoc a produção | Desenvolvedores com cliente SQL e senha compartilhada | Exfiltração e alteração sem rastro | DBS-018 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo sistema que use ao menos um componente de armazenamento ou mensageria acima, em nuvem ou *on-premises*, gerenciado ou autogerido.

**`NOT_APPLICABLE` somente com justificativa factual.** Exemplo aceitável: "aplicação *serverless* que usa apenas banco gerenciado; DBS-007 aplica-se só ao que o cliente configura (versão, parâmetros), e itens de patching do motor são `NOT_APPLICABLE` por serem responsabilidade do provedor, conforme modelo de responsabilidade compartilhada documentado". DBS-010 é `NOT_APPLICABLE` se não há cache/Redis; DBS-015 se não há SMB/NFS. A ausência de dados sensíveis não dispensa DBS-001 e DBS-002.

| Perfil | Profundidade esperada |
|---|---|
| `P1` | Serviços gerenciados com acesso privado ou lista de IPs restrita; usuário de aplicação separado do administrador; TLS; criptografia padrão do provedor; *buckets* privados; verificação manual trimestral |
| `P2` | Papéis por função e *schema*; auditoria de privilegiados e tabelas sensíveis; RLS/regras testadas para multi-tenant; baseline CIS verificada; filas e *buckets* com IAM mínima; URLs curtas; CSPM contínuo |
| `P3` | Baseline CIS automatizada com desvio zero ou excepcionado; isolamento forte (banco/chave por *tenant* conforme M02); DAM/auditoria avançada; mascaramento dinâmico; *object lock* e controles de saída; segregação de funções entre DBA e segurança; verificação mensal automatizada |

Todo requisito marcado `P1` é controle fundamental e vale também para `P2`/`P3`.

## 4. Requisitos obrigatórios

#### DBS-001 — Inventário de serviços de dados e ausência de exposição pública
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo banco, cache, fila, *stream*, *bucket*, compartilhamento, índice de busca e banco vetorial.
- **Requisito:** Manter inventário de todos os serviços de dados (tipo, versão, ambiente, proprietário, classificação, endpoint, modelo gerenciado/autogerido) consistente com o inventário de dados do M07. Proibir endereço público e regras de rede que permitam origem `0.0.0.0/0` ou `::/0` para portas de administração e de dados (ex.: bancos, Redis, Memcached, Elasticsearch, Kafka, RabbitMQ, SMB, NFS). O acesso deve ser por rede privada, *private endpoint*/*private link*, túnel autenticado, *bastion*/proxy autenticado ou lista restrita de IPs documentada como exceção temporária.
- **Verificação:** ACT-1: ler IaC e regras de rede/*security groups*; ACT-2 (autorização escrita registrada): consulta read-only de configuração de exposição (IP público, regras de entrada, política de acesso público); ACT-3 (T12 em todos os perfis, com aviso ao SOC e critérios de parada): verificação de portas a partir de fora, limitada aos alvos inventariados e a poucas tentativas. Verificação de portas, *scan* de segmento e descoberta ativa nunca são ACT-2.
- **Evidência:** Inventário (E1); saída redigida das regras de rede e atributos de exposição (E2); resultado do teste externo limitado negativo (conexão recusada), executado sob T12, para serviços `Confidencial`/`Restrito` (E3 em `P2`/`P3`).
- **PASS:** Todos os serviços da amostra constam no inventário e nenhum é alcançável da internet sem exceção aprovada; o teste externo confirma recusa.
- **FAIL:** Serviço de dados alcançável da internet sem exceção ou não inventariado. PARTIAL quando a exposição está restrita por lista de IP porém sem prazo ou sem autenticação adequada.
- **Gates:** G1, G4, G7
- **Referências:** CIS Controls v8.1 (3, 12); CIS Benchmarks (por tecnologia); NIST SP 800-53 Rev. 5 (SC-7, CM-8); OWASP Top 10 (Security Misconfiguration)

#### DBS-002 — Autenticação forte, sem credenciais padrão nem acesso anônimo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo serviço de dados, incluindo contas administrativas, de aplicação, de replicação e de monitoramento.
- **Requisito:** Exigir autenticação em todo serviço (proibir modo sem autenticação, `trust`/`allow anonymous`, `protected-mode no` sem outra proteção equivalente); remover ou desabilitar contas e senhas padrão; usar identidade federada/IAM do provedor ou mecanismo forte (SCRAM-SHA-256, certificados de cliente/mTLS, Kerberos) em vez de senha em texto ou *hash* legado (ex.: `md5`, `mysql_native_password` onde houver alternativa); contas administrativas humanas via IdP com MFA e acesso por PAM (M04); segredos de conexão gerenciados conforme M07.
- **Verificação:** ACT-1: ler configurações de autenticação e mecanismos de *hash*; ACT-2 (consulta com credencial somente leitura, autorização escrita; nunca tentar escrita em produção): catálogos (lista de usuários, métodos, contas sem senha, contas padrão); ACT-3 (com T12, em homologação): tentar conexão sem credenciais e com credencial inválida e confirmar recusa.
- **Evidência:** Saída redigida de lista de contas e métodos (E2); registro do teste negativo (E3).
- **PASS:** Sem acesso anônimo, sem contas padrão ativas, métodos aprovados e teste negativo recusado.
- **FAIL:** Acesso sem autenticação ou conta padrão ativa; administrador sem MFA via IdP quando disponível. PARTIAL quando o método é aceitável porém há contas de serviço sem proprietário.
- **Gates:** G1, G5, G7
- **Referências:** CIS Benchmarks (PostgreSQL, MySQL, MongoDB, Redis, quando existirem); NIST SP 800-53 Rev. 5 (IA-2, IA-5); CWE-306

#### DBS-003 — Menor privilégio: aplicação distinta de dono/DDL e réplicas read-only
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Bancos e *warehouses* acessados por aplicações, *jobs*, ferramentas analíticas e pessoas.
- **Requisito:** Separar identidades: (a) dono do esquema/migrações (DDL) usado só pelo *pipeline* de migração; (b) usuário da aplicação com apenas `SELECT/INSERT/UPDATE/DELETE` nas tabelas necessárias e `EXECUTE` em procedimentos específicos (sem `SUPERUSER`, `CREATEDB/ROLE`, `DROP`, `FILE`, `xp_cmdshell` ou equivalentes); (c) papéis *read-only* em réplicas ou visões para análise/BI; (d) contas de serviço por aplicação/finalidade, nunca compartilhadas. Revogar privilégios padrão de `PUBLIC` onde possível e revisar privilégios ao menos trimestralmente (`P2`/`P3`). Mudança de permissões em produção é `ACT-6`.
- **Verificação:** ACT-1: comparar papéis e *grants* com a necessidade declarada; ACT-2: consultas read-only a catálogos de privilégios (ex.: `information_schema`, `pg_roles`/`pg_auth_members`, `sys.database_permissions`); ACT-3 (com T12, em homologação): usando o usuário da aplicação, tentar uma operação DDL de teste e confirmar a recusa.
- **Evidência:** Matriz papel × privilégio redigida (E2); registro do teste negativo de DDL (E3 em `P2`/`P3`).
- **PASS:** Usuário da aplicação não possui privilégios de dono/DDL/superusuário, análises usam réplica ou papel *read-only* e o teste negativo foi recusado.
- **FAIL:** Aplicação conecta como dono/superusuário, ou credencial compartilhada entre aplicações. PARTIAL quando há separação parcial (ex.: privilégios de leitura excessivos em tabelas não usadas).
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-6); CIS Benchmarks (por tecnologia); OWASP Top 10 (Broken Access Control); CWE-250

#### DBS-004 — TLS entre clientes e serviços de dados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Conexões aplicação→banco/cache/fila/busca, replicação entre nós, administração e transferência de arquivos (SMB/NFS conforme DBS-015).
- **Requisito:** Habilitar TLS com certificado válido no servidor e configurar clientes para validar cadeia e nome (ex.: `sslmode=verify-full`, `ssl=true` com validação, `tls=true`); recusar conexões sem TLS no servidor (ex.: `require_secure_transport`, `hostssl` apenas); proteger replicação e *clusters* internos. Este requisito verifica a aplicação de M07 DAT-003 (dono da política) no que é específico do motor; versões e *cipher suites* seguem M10; a mesma `EV-` é reaproveitada, sem segunda avaliação do mesmo canal.
- **Verificação:** ACT-1: ler parâmetros de servidor e *connection strings*; ACT-2 (autorização escrita): verificação do certificado apresentado por serviços próprios; ACT-3 (T12, preferir homologação): tentativa limitada de conexão sem TLS, que deve ser recusada.
- **Evidência:** Parâmetros redigidos (E2); resultado do teste positivo (TLS validado) e negativo (sem TLS recusado) (E3 em `P2`/`P3`).
- **PASS:** Servidores só aceitam TLS e clientes validam certificado e nome.
- **FAIL:** Servidor aceita conexão sem TLS em serviço `Interno` ou superior; cliente com validação desativada. PARTIAL quando TLS é opcional para clientes de baixa sensibilidade com exceção.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-52 Rev. 2; CIS Benchmarks (por tecnologia); NIST SP 800-53 Rev. 5 (SC-8)

#### DBS-005 — Criptografia em repouso dos serviços de dados conforme M07
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Bancos, volumes, réplicas, *snapshots*, *buckets*, filas persistentes, índices, caches persistentes (RDB/AOF) e *warehouses*.
- **Requisito:** Habilitar criptografia em repouso de todo serviço de dados `Interno` ou superior, usando chaves gerenciadas conforme M07 (chave dedicada para `Restrito`), incluindo réplicas, *snapshots*, exportações e dumps; proibir dumps e exports sem criptografia fora do armazenamento protegido; impedir que o dado seja restaurado em serviço sem criptografia. A política de algoritmos e hierarquia é do M07 (DAT-004, dono); este requisito verifica a aplicação por serviço e nas cópias derivadas do serviço (réplicas, *snapshots*, dumps), reaproveitando a mesma `EV-`.
- **Verificação:** ACT-1: ler IaC ou export fornecido; ACT-2 (autorização escrita): consulta read-only do atributo de criptografia por serviço, réplica e *snapshot* e da chave associada.
- **Evidência:** Saída redigida por recurso (E2).
- **PASS:** Todos os serviços e cópias derivadas da amostra estão cifrados com a chave prevista para seu nível.
- **FAIL:** Serviço sensível, réplica ou *snapshot* sem criptografia; *dump* em claro em local compartilhado. PARTIAL quando faltam apenas cópias de baixa sensibilidade.
- **Gates:** G1, G4, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SC-28); CIS Controls v8.1 (3.6); documentação dos provedores (criptografia de serviços de dados)

#### DBS-006 — Auditoria de operações privilegiadas e de acesso a dados sensíveis
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Bancos, *warehouses*, *buckets* com dados `Confidencial`/`Restrito`, brokers e contas administrativas.
- **Requisito:** Habilitar auditoria nativa (ex.: `pgaudit`, *audit plugin* do MySQL/MariaDB, *SQL Server Audit*, *audit* do MongoDB, CloudTrail data events/logs de acesso a *buckets*, logs de auditoria de *warehouse*) para: login/logoff e falhas, concessão/revogação de privilégios, DDL, mudança de configuração, uso de contas administrativas, exportações em massa e leituras de tabelas/colunas `Restrito`. Enviar logs a armazenamento protegido separado do administrador do serviço (M14), com alertas para: nova conta privilegiada, alteração de privilégios, falhas de login repetidas, exportação anormal. Proibir valores sensíveis nos logs (redigir parâmetros).
- **Verificação:** ACT-1: ler configuração de auditoria e regras de alerta; ACT-2: consulta read-only do estado da auditoria e amostra de eventos recentes; ACT-3 (com T12, em homologação): executar `GRANT` e leitura de tabela sensível de teste e confirmar o evento e o alerta.
- **Evidência:** Configuração de auditoria e encaminhamento (E2); evento correspondente à ação de teste e alerta (E3).
- **PASS:** Eventos privilegiados e de acesso a dados sensíveis são gerados, chegam ao repositório protegido e disparam alertas.
- **FAIL:** Auditoria desativada em serviço com dado `Restrito`; logs acessíveis a quem pode alterá-los; ação de teste sem evento. PARTIAL quando há auditoria de login/DDL mas sem acesso a dados sensíveis.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AU-2, AU-9, AU-12); pgaudit (documentação); CIS Controls v8.1 (8)

#### DBS-007 — Baseline de hardening e gestão de patches
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo serviço de dados; para gerenciados, parâmetros e versão sob controle do cliente; para autogerenciados, SO e motor.
- **Requisito:** Aplicar baseline de *hardening* (CIS Benchmark da tecnologia ou baseline do fornecedor): desabilitar recursos e extensões não usados, proibir execução de comandos de SO e leitura/escrita de arquivos pelo banco, restringir permissões de arquivos de dados e de configuração, limitar *listeners*. Manter versão suportada pelo fornecedor e aplicar patches de segurança nos prazos de [risco-excecoes.md](../core/risco-excecoes.md) (priorizar CISA KEV). Em serviços gerenciados, ativar atualizações menores automáticas ou janela definida; em autogerenciados, manter processo de patching e teste (SO em M09).
- **Verificação:** ACT-1: ler parâmetros e versões; ACT-2 (autorização escrita do responsável; execução fora de componentes privilegiados implantados em produção, DEC-028): executar a avaliação do baseline em modo read-only (ex.: CIS-CAT, scripts de auditoria do fornecedor) e comparar versões com o fim de suporte e CVEs conhecidas.
- **Evidência:** Relatório do baseline com desvios e justificativas (E2); inventário de versões com data de fim de suporte (E2).
- **PASS:** Versões suportadas e sem CVE crítica conhecida pendente além do prazo; desvios do baseline justificados ou excepcionados.
- **FAIL:** Versão fora de suporte, CVE explorada conhecida pendente além do prazo, recursos de execução de SO habilitados sem necessidade. PARTIAL quando há desvios médios com plano.
- **Gates:** G1, G4, G7
- **Referências:** CIS Benchmarks (por tecnologia); NIST SP 800-40 Rev. 4; CISA KEV; NIST SP 800-53 Rev. 5 (CM-6, SI-2)

#### DBS-008 — Isolamento multi-tenant imposto na camada de armazenamento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas multi-tenant que armazenam dados de mais de um cliente/organização em serviços compartilhados.
- **Requisito:** Impor o isolamento no armazenamento conforme o modelo definido em M02, não apenas na aplicação: *Row-Level Security* (ex.: `CREATE POLICY` no PostgreSQL com `FORCE ROW LEVEL SECURITY` quando o dono acessar tabelas) baseado em contexto de *tenant* confiável (`tenant_id` definido pela conexão/papel, nunca por dado de requisição não validado) com **escopo de transação** (`SET LOCAL` ou `set_config('app.tenant_id', $1, true)`), nunca `SET` em nível de sessão, e com *reset* obrigatório do contexto ao devolver a conexão ao *pool* (ex.: PgBouncer em modo transação, *pools* da aplicação), esquema por *tenant* com papéis próprios, ou banco/conta por *tenant* conforme risco; garantir que papéis da aplicação não tenham `BYPASSRLS` nem sejam donos das tabelas; incluir `tenant_id` em índices únicos e chaves estrangeiras compostas; testes automatizados de isolamento (leitura e escrita cruzada), incluindo requisições intercaladas de *tenants* diferentes na mesma conexão do *pool*. Ativação ou alteração de RLS em produção é `ACT-6` com ⛔ PARE e deve ser testada em homologação antes.
- **Verificação:** ACT-1: ler políticas RLS, papéis, esquemas e o código que define o contexto do *tenant* (escopo de transação e *reset* no *pool*); ACT-2 (autorização escrita): consulta read-only para confirmar RLS ativa/forçada em todas as tabelas com `tenant_id` e ausência de `BYPASSRLS`; ACT-3 (T12, em homologação, com contas de teste): com contexto do *tenant* A, tentar ler, inserir e atualizar registro do *tenant* B e confirmar recusa/ausência de resultado, e repetir com requisições intercaladas de A e B na mesma conexão do *pool*.
- **Evidência:** Lista de tabelas com RLS e políticas (E2); resultados dos testes de leitura/escrita cruzada (E3).
- **PASS:** Todas as tabelas multi-tenant têm política efetiva, o contexto do *tenant* tem escopo de transação com *reset* no *pool* e os testes cruzados (inclusive intercalados) são negados.
- **FAIL:** Tabela com `tenant_id` sem política; papel da aplicação com `BYPASSRLS`/dono sem `FORCE`; teste cruzado retorna dado de outro *tenant*; contexto de *tenant* em nível de sessão com *pool* sem *reset*. PARTIAL quando a política cobre leitura mas não escrita.
- **Gates:** G1, G5, G6, G7
- **Referências:** OWASP API Security Top 10 2023 (API1); PostgreSQL (documentação de RLS); NIST SP 800-53 Rev. 5 (AC-3, SC-4); CSA Cloud Controls Matrix v4.1

#### DBS-009 — BaaS: regras do Firebase, RLS do Supabase e chaves anônima vs. de serviço
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que usam BaaS/backend gerenciado acessado por clientes (Firebase/Firestore/Realtime Database/Storage, Supabase, Appwrite e similares).
- **Requisito:** Proibir regras abertas (ex.: `allow read, write: if true`, ou regras de teste com expiração) em qualquer ambiente com dados reais; exigir regras explícitas por coleção/caminho que dependam de `request.auth` e de atributos de propriedade/*tenant*; em Supabase/Postgres, ativar RLS em toda tabela exposta ao esquema público, com políticas por papel (`anon`, `authenticated`); tratar a chave anônima/pública como pública (só vale o que as regras permitem) e a chave de serviço (`service_role`, administrador) como segredo de servidor, nunca em código cliente, SPA, aplicativo móvel ou repositório (gestão conforme M07). Revisar regras em cada alteração de esquema e testar com emulador/ambiente de teste.
- **Verificação:** ACT-1: ler arquivos de regras, políticas RLS e código cliente em busca de chaves de serviço; ACT-2 (autorização escrita): consulta read-only da lista de tabelas sem RLS no esquema exposto; ACT-3 (T12, em ambiente de teste/emulador): acessar coleção protegida sem autenticação e com usuário de outro *tenant* e confirmar recusa.
- **Evidência:** Arquivos de regras/políticas (E2); resultado dos testes negativos de acesso (E3).
- **PASS:** Nenhuma regra aberta, RLS ativa em todas as tabelas expostas, chave de serviço ausente do cliente e testes negativos recusados.
- **FAIL:** Regra pública em dados reais; tabela exposta sem RLS no esquema público (nunca `PARTIAL`); chave de serviço no cliente ou repositório (acionar M07 para revogação). PARTIAL quando há regras restritivas porém sem testes automatizados.
- **Gates:** G2, G5, G6, G7
- **Referências:** Firebase Security Rules (documentação oficial); Supabase Row Level Security (documentação oficial); OWASP API Security Top 10 2023; CWE-284

#### DBS-010 — Caches: Redis e Memcached
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Redis (e derivados), Memcached, caches gerenciados e *in-memory data grids*.
- **Requisito:** Em Redis: exigir autenticação por ACL com usuários de menor privilégio (`ACL SETUSER`, usuário `default` desativado ou com senha forte), TLS (`tls-port`, `tls-auth-clients`), manter `protected-mode yes` e `bind` em interfaces privadas, sem exposição pública, e restringir ou renomear/desabilitar comandos perigosos para contas de aplicação (`CONFIG`, `DEBUG`, `FLUSHALL`, `FLUSHDB`, `KEYS`, `MODULE`, `SLAVEOF`/`REPLICAOF`, `SCRIPT`/`EVAL` quando desnecessário). Em Memcached: desabilitar UDP (`-U 0`), ligar em interface privada e usar SASL/TLS quando suportado. Em ambos: não armazenar dados `Restrito` sem necessidade, definir TTL por tipo de dado e política de despejo, evitar *keys* previsíveis que misturem *tenants* (incluir `tenant` no *namespace* e validar), e proteger arquivos RDB/AOF com criptografia (DBS-005).
- **Verificação:** ACT-1: ler `redis.conf`/parâmetros e IaC; ACT-2 (consulta ao serviço vivo com credencial, autorização escrita): `ACL LIST`, `CONFIG GET` das chaves relevantes, `INFO`, sem listar valores; ACT-3 (T12, em homologação): tentar `PING` sem autenticação, `CONFIG GET` com usuário da aplicação e conexão UDP ao Memcached, confirmando recusa.
- **Evidência:** Saída redigida de ACL e parâmetros (E2); registro dos testes negativos (E3).
- **PASS:** Autenticação/TLS ativos, sem exposição pública, comandos perigosos bloqueados para a aplicação, UDP do Memcached desabilitado, TTLs definidos.
- **FAIL:** Cache acessível sem autenticação ou da internet; comando administrativo disponível à aplicação; UDP de Memcached ativo e alcançável. PARTIAL quando faltam TTLs ou *namespaces* para dados não sensíveis.
- **Gates:** G1, G5, G7
- **Referências:** Redis (documentação oficial de Security e ACL); CIS Benchmarks (por tecnologia, quando disponível); NIST SP 800-53 Rev. 5 (AC-6, SC-7)

#### DBS-011 — Filas e streams: autenticação, TLS e ACLs
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Kafka, RabbitMQ, ActiveMQ, NATS, SQS/SNS, Pub/Sub, Service Bus, Event Hubs/Kinesis e similares.
- **Requisito:** Exigir autenticação de produtores e consumidores (Kafka: SASL/SCRAM, OAUTHBEARER ou mTLS; RabbitMQ: usuários por *vhost* com permissões configure/write/read mínimas, convidado `guest` removido ou restrito ao *localhost*; serviços gerenciados: IAM/RBAC) e TLS em todos os *listeners*; aplicar ACLs por tópico/fila/grupo de consumidores com o princípio de menor privilégio (produtor só escreve, consumidor só lê; criação de tópicos e administração reservadas); *endpoints* de administração e *management UI* fora da internet; políticas de recurso em SQS/SNS/Pub/Sub sem `Principal: *` (ou equivalente) sem condição; separar filas por *tenant* ou sensibilidade quando o isolamento for exigido. No Kafka, `allow.everyone.if.no.acl.found` deve ser `false` (o padrão inseguro `true` libera tudo sem ACL).
- **Verificação:** ACT-1: ler configuração do *broker*/IaC, ACLs e políticas de recurso; ACT-2 (autorização escrita): consulta read-only de ACLs/usuários/*permissions* e políticas; ACT-3 (T12, em homologação): tentar publicar/consumir sem credencial e com credencial de outro papel e confirmar recusa.
- **Evidência:** Listagem redigida de ACLs/permissões e políticas (E2); resultado dos testes negativos (E3 em `P2`/`P3`).
- **PASS:** Autenticação e TLS ativos, ACLs mínimas por tópico/fila e políticas sem acesso público.
- **FAIL:** *Broker* acessível sem autenticação ou com `guest` ativo; política de fila/tópico com principal público; produtor com permissão de administração. PARTIAL quando as ACLs são por grupo amplo.
- **Gates:** G1, G4, G5, G7
- **Referências:** Apache Kafka (documentação de segurança); RabbitMQ (guia de acesso e TLS); documentação de SQS/Pub/Sub/Service Bus; NIST SP 800-53 Rev. 5 (AC-3, SC-8)

#### DBS-012 — Validação de mensagens, mensagens envenenadas, DLQ e replay
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Pipelines assíncronos em que consumidores executam ações ou persistem dados a partir de mensagens.
- **Requisito:** Exigir esquema versionado para mensagens (JSON Schema, Avro/Protobuf com *schema registry*) e validação no consumidor antes de qualquer efeito colateral, tratando o conteúdo como entrada não confiável (injeção em consumidores: M05; validação de mensagens de entrada de API/*webhook* é de M06 API-C06, e aqui vale o específico de filas, DLQ e *replay*). Limitar tamanho e número de tentativas; direcionar mensagens que falham a uma *dead-letter queue* (DLQ) com política de acesso restrita (mesmos controles do dado original, pois a DLQ contém dados reais), retenção limitada e alerta em volume; consumidores idempotentes e com chave de deduplicação para suportar *replay*; restringir quem pode reprocessar/repetir mensagens e registrar cada *replay* (quem, quando, intervalo, motivo). Impedir que mensagens de um *tenant* acionem ações em outro (incluir e validar o contexto do *tenant* na mensagem).
- **Verificação:** ACT-1: ler esquemas, código dos consumidores, configuração de DLQ e permissões; ACT-3 (com T12, em homologação): publicar mensagem malformada e outra duplicada e confirmar rejeição para DLQ sem efeito colateral e idempotência.
- **Evidência:** Esquemas e política de DLQ (E2); registro dos testes de mensagem inválida e duplicada (E3).
- **PASS:** Mensagens inválidas não produzem efeito, DLQ é protegida e monitorada, e o *replay* é controlado e idempotente.
- **FAIL:** Consumidor processa mensagem sem validação; DLQ legível por papéis amplos ou sem retenção; *replay* sem controle ou duplicação gera efeito duplo. PARTIAL quando há validação mas sem teste de duplicidade.
- **Gates:** G2, G5, G7
- **Referências:** OWASP Cheat Sheet Series (Input Validation); documentação de *dead-letter queues* dos provedores; NIST SP 800-53 Rev. 5 (SI-10); CWE-20

#### DBS-013 — Object storage: bloqueio de acesso público e políticas mínimas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** S3 e compatíveis, Azure Blob/Data Lake, Google Cloud Storage e armazenamento de objetos autogerenciado.
- **Requisito:** Ativar bloqueio de acesso público no nível de conta/organização e de *bucket* (ex.: S3 Block Public Access, *Public access prevention* no GCS, acesso anônimo desabilitado na conta de armazenamento do Azure); proibir ACLs públicas e políticas com `Principal: *` sem condição de origem, exceto *buckets* de conteúdo público formalmente inventariados e servidos preferencialmente por CDN com acesso privado ao *bucket*; aplicar políticas por identidade de menor privilégio (prefixos e ações mínimas, sem `s3:*`), desativar ACLs quando possível, exigir TLS (`aws:SecureTransport` ou equivalente) e criptografia conforme DBS-005. Usar *buckets* separados por sensibilidade e ambiente. Mudança de política de *bucket* em produção é `ACT-6`.
- **Verificação:** ACT-1: ler IaC e políticas; ACT-2 (autorização escrita): consulta read-only de configuração de acesso público, ACL e política de cada *bucket*; ACT-3 (T12): teste anônimo limitado de listagem/leitura em *buckets* próprios (acesso que deve ser negado; poucas requisições).
- **Evidência:** Saída redigida da configuração por *bucket* (E2); resultado do teste anônimo negativo (E3 em `P2`/`P3`).
- **PASS:** Bloqueio público ativo; nenhum *bucket* não público por design é acessível anonimamente; políticas sem curingas.
- **FAIL:** *Bucket* com dado `Interno` ou superior acessível anonimamente; política com `*` em ação e principal; bloqueio de conta desativado sem exceção. PARTIAL quando a política é ampla para identidades internas porém sem acesso público.
- **Gates:** G1, G4, G7
- **Referências:** CIS Benchmarks (AWS/Azure/GCP Foundations); documentação de bloqueio de acesso público dos provedores; NIST SP 800-53 Rev. 5 (AC-3, AC-6); CWE-732

#### DBS-014 — Object storage: URLs pré-assinadas, CORS, logs, versionamento e retenção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** *Buckets* acessados por clientes via URL pré-assinada/SAS/*signed URL*, por navegadores (CORS) ou com dados cujo apagamento/alteração tem impacto.
- **Requisito:** Limitar URLs pré-assinadas/SAS ao objeto e operação necessários, com validade curta (padrão ajustável: ≤ 15 minutos para download e ≤ 1 hora para upload; valor maior exige justificativa no inventário; > 24 horas exige `EXC-`), emitidas após autorização no servidor (M06) e com restrição de tipo/tamanho em *upload*; CORS de *bucket* com origens explícitas e métodos mínimos (proibir `*` com credenciais); habilitar logs de acesso/eventos de dados para buckets `Confidencial`/`Restrito` (DBS-006); ativar versionamento e, quando o impacto de apagamento/ransomware justificar, *object lock*/imutabilidade conforme M15; definir ciclo de vida/expiração conforme M07 (DAT-017) e M16; tratar arquivos enviados por usuários como não confiáveis (M05).
- **Verificação:** ACT-1: ler código de geração de URLs, configuração de CORS, ciclo de vida e logging; ACT-2 (autorização escrita): consulta read-only da configuração de CORS, versionamento, logging e *object lock*; ACT-3 (T12, em homologação): usar URL expirada e URL para outro objeto/operação e confirmar recusa.
- **Evidência:** Configuração de CORS/versionamento/logs (E2); teste negativo de URL expirada e fora de escopo (E3).
- **PASS:** URLs com validade ≤ 1 h para *upload* e ≤ 15 min para *download* (ou valor maior justificado no inventário) e de escopo mínimo, CORS restritivo, logs e versionamento ativos conforme classificação, e testes negativos recusados.
- **FAIL:** URL com validade > 24 h sem `EXC-`; CORS aberto com credenciais; ausência de logs em *bucket* `Restrito`. PARTIAL quando versionamento está ativo sem política de retenção/expiração de versões, ou validade entre os padrões e 24 h sem justificativa registrada.
- **Gates:** G2, G5, G7
- **Referências:** documentação de URLs pré-assinadas e CORS dos provedores; OWASP Cheat Sheet Series (File Upload); NIST SP 800-53 Rev. 5 (AU-2, SC-28)

#### DBS-015 — Compartilhamentos de arquivos: SMB e NFS
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Servidores de arquivos, NAS e serviços gerenciados de compartilhamento (SMB/CIFS, NFS, EFS/Azure Files/Filestore).
- **Requisito:** Em SMB: exigir SMB 3.x, *SMB signing* obrigatório e, quando disponível, criptografia SMB, desabilitar SMBv1 e acesso anônimo/*guest*; autenticar por Kerberos/identidade corporativa e aplicar permissões NTFS/de compartilhamento por grupo de menor privilégio. Em NFS: restringir *exports* a hosts/sub-redes explícitos (sem `*` ou `0.0.0.0/0`), usar `root_squash`/mapeamento equivalente, preferir NFSv4 com Kerberos (`krb5p` para dados `Confidencial` ou superior) ou túnel/TLS de provedor, e não expor portas NFS/SMB à internet. Registrar acesso a compartilhamentos com dados `Restrito`.
- **Verificação:** ACT-1: ler configuração de *exports* (`/etc/exports`), parâmetros de servidor SMB e permissões; ACT-2: consulta read-only do estado de assinatura/criptografia SMB e dos *exports* efetivos.
- **Evidência:** Configuração e *exports* redigidos (E2).
- **PASS:** SMB com *signing*, sem SMBv1/guest; NFS com *exports* restritos e `root_squash`; sem exposição pública.
- **FAIL:** SMBv1 ativo; *export* NFS para qualquer origem; compartilhamento com acesso anônimo a dados `Interno` ou superior. PARTIAL quando falta criptografia em dados `Confidencial` na rede interna com exceção.
- **Gates:** G1, G4, G7
- **Referências:** CIS Benchmarks (Windows Server, Linux); NIST SP 800-53 Rev. 5 (AC-3, SC-8); documentação de SMB signing e NFS Kerberos dos fornecedores

#### DBS-016 — Motores de busca e bancos vetoriais sem exposição e com autenticação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Elasticsearch/OpenSearch/Solr/Meilisearch/Typesense e bancos vetoriais (pgvector, Qdrant, Weaviate, Milvus, Pinecone e equivalentes).
- **Requisito:** Manter os serviços em rede privada com autenticação habilitada (usuários e papéis/ API keys escopadas; mTLS entre nós), TLS ativo, ausência de acesso anônimo, de portas de administração e de *dashboards* públicos (ex.: Kibana/OpenSearch Dashboards) e de API de gerenciamento sem autenticação; segregar índices/coleções por sensibilidade e, quando multi-tenant, impor filtro/papel/*namespace* por *tenant* no serviço, não apenas na consulta da aplicação; proteger *snapshots* e repositórios de índices (DBS-005); desativar scripts dinâmicos e recursos de execução quando não usados; lembrar que embeddings e índices contêm dados derivados de documentos e herdam a classificação. Autorização por documento em RAG é do M18.
- **Verificação:** ACT-1: ler configuração e IaC; ACT-2 (autorização escrita): consulta read-only de usuários/papéis e de configuração de exposição e checagem de TLS em *endpoints* próprios; ACT-3 (T12): teste limitado de conexão anônima (que deve ser negada) e, em homologação, com credencial do *tenant* A, consultar coleção do *tenant* B e confirmar recusa.
- **Evidência:** Configuração redigida e lista de papéis (E2); teste anônimo e cruzado negativos (E3 em `P2`/`P3`).
- **PASS:** Serviço privado, autenticado e com TLS; índices/coleções classificados; teste cruzado recusado.
- **FAIL:** Serviço de busca/vetorial acessível sem autenticação ou da internet; dashboard público; índice com dado `Restrito` acessível por papel amplo. PARTIAL quando a segregação por *tenant* depende apenas da aplicação em `P2`.
- **Gates:** G1, G4, G5, G7
- **Referências:** documentação de segurança do Elasticsearch/OpenSearch; documentação de segurança dos bancos vetoriais adotados; OWASP Top 10 for LLM Applications 2026 (vetores e embeddings); NIST SP 800-53 Rev. 5 (AC-3, SC-7)

#### DBS-017 — Data lakes e warehouses: controle por linha/coluna e mascaramento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Data lakes, *warehouses* e plataformas analíticas com dados `Confidencial`/`Restrito` ou pessoais.
- **Requisito:** Aplicar controle de acesso por papel com menor privilégio a bases, esquemas, tabelas, colunas e linhas (ex.: *row access policies*, *column-level security*, *policy tags*, *dynamic data masking*, *Lake Formation*/Unity Catalog ou equivalente); mascarar ou tokenizar colunas sensíveis conforme M07 (DAT-014) para papéis analíticos comuns; separar zonas (bruta, curada, consumo) com acesso distinto; proibir contas compartilhadas de BI com acesso amplo; registrar consultas e exportações (DBS-006); restringir *external stages*, exportações para *buckets* e *shares* a destinos aprovados (DBS-013).
- **Verificação:** ACT-1: ler políticas, papéis e catálogo de classificação; ACT-2: consulta read-only às políticas ativas e permissões; ACT-3 (com T12, em homologação com dados sintéticos): consultar coluna sensível com papel analítico comum e confirmar mascaramento ou recusa.
- **Evidência:** Políticas de linha/coluna e papéis (E2); resultado do teste de mascaramento (E3).
- **PASS:** Colunas/linhas sensíveis protegidas por política efetiva, papéis comuns veem dados mascarados e exportações limitadas a destinos aprovados.
- **FAIL:** Papel analítico amplo lê colunas `Restrito` em claro; exportação livre para destino não aprovado. PARTIAL quando o controle é por tabela mas não por coluna.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-3, AC-6); documentação de controle de acesso por coluna/linha dos provedores; CIS Controls v8.1 (3.3)

#### DBS-018 — Acesso administrativo e ad hoc a dados de produção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Pessoas e ferramentas que acessam diretamente bancos, caches, filas e *buckets* de produção para suporte, correção ou análise.
- **Requisito:** O modelo de acesso humano a produção (intermediação, JIT, MFA, registro de sessão, contas privilegiadas) é de M04 (PAM-004 e PAM-014, donos); este requisito referencia esses requisitos e acrescenta apenas o específico de dados: acesso individual e nominal e sem credencial compartilhada em todos os perfis; em `P1`, acesso direto nominal com MFA e sem exposição pública é aceitável, e a intermediação por *bastion*/proxy de banco/PAM com acesso temporário e registro de sessão/consultas vale a partir de `P2` (alinhado a PAM-004); papéis *read-only* por padrão (escrita sob mudança aprovada, `ACT-6`); proibição de exportar dados para estações pessoais, aplicando DBS-017 e M07 DAT-015 (dono do tópico dados de produção fora de produção) quando o objetivo for desenvolvimento ou análise. Correções manuais de dados em produção seguem T07 (⛔ PARE) com *backup* prévio dos registros afetados.
- **Verificação:** ACT-1: ler procedimento, regras de rede e listas de acesso; ACT-2 (autorização escrita): consulta read-only de usuários com acesso direto e dos últimos logins em amostra; em `P2`/`P3`, ACT-3 (T12): confirmar que uma estação administrativa de teste não alcança diretamente o serviço (recusa esperada; E3).
- **Evidência:** Lista de acessos humanos com justificativa (E2); registros de sessão ou de consultas de uma operação recente (E2); teste de recusa de conexão direta (E3 em `P2`/`P3`).
- **PASS:** Acesso humano é nominal, intermediado, temporário e auditado, e não há credencial compartilhada.
- **FAIL:** Acesso direto com credencial compartilhada ou permanente a produção; alterações de dados sem T07. PARTIAL quando o acesso é nominal porém sem registro de sessão em `P2`. Em `P1`, acesso nominal com MFA e sem credencial compartilhada é `PASS`.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-2, AC-17, AU-12); CIS Controls v8.1 (5, 6); NIST SP 800-207

## 5. Recomendações condicionais

#### DBS-C01 — Integridade e autenticidade de mensagens
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Mensagens com efeito financeiro, de segurança ou de provisionamento; fronteiras de confiança entre produtores de equipes/terceiros; filas acessíveis por mais de um domínio de confiança.
- **Requisito:** Assinar (Ed25519/ECDSA P-256+) ou autenticar com HMAC o conteúdo e os metadados críticos da mensagem (tipo, *tenant*, *timestamp*, identificador único), com chave em KMS (M07, DAT-007) e verificação no consumidor antes do processamento; rejeitar mensagens expiradas ou com identificador repetido (anti-*replay*); versionar a chave de assinatura com rotação (M07).
- **Verificação:** ACT-1: ler esquema, código de produtores/consumidores e gestão de chaves; ACT-3 (com T12, em homologação): enviar mensagem alterada e mensagem repetida e confirmar rejeição.
- **Evidência:** Especificação de assinatura e código (E2); testes de mensagem adulterada e repetida (E3).
- **PASS:** Consumidor rejeita mensagem sem assinatura válida, expirada ou repetida.
- **FAIL:** Mensagem crítica processada sem verificação de origem/integridade.
- **Gates:** G2, G5
- **Referências:** NIST SP 800-53 Rev. 5 (SI-7, SC-8); OWASP Cheat Sheet Series (Message Authentication); NIST FIPS 186-5 (assinaturas)

#### DBS-C02 — Monitoramento de atividade de banco (DAM) e mascaramento dinâmico
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Bancos com dados `Restrito` em escala, exigência regulatória de monitoramento de atividade ou administradores de banco como ameaça considerada.
- **Requisito:** Implantar monitoramento de atividade de banco (agente/proxy/serviço do provedor) com regras para consultas anômalas (volume, horário, tabelas sensíveis, `SELECT *` em tabelas `Restrito`, exportações), alerta ao SIEM (M14) e retenção do registro fora do controle do DBA; aplicar mascaramento dinâmico a contas de suporte e analistas. Declarar limites: o DAM não substitui o menor privilégio e pode ser contornado por acesso ao armazenamento subjacente.
- **Verificação:** ACT-1: ler regras, cobertura e destino dos logs; ACT-3 (com T12, em homologação): executar consulta de teste anômala e confirmar alerta e mascaramento.
- **Evidência:** Regras e cobertura (E2); alerta e consulta de teste (E3).
- **PASS:** Serviços `Restrito` estão cobertos, alertas triados e o teste gerou alerta.
- **FAIL:** Gatilho presente sem decisão registrada ou sem cobertura dos bancos `Restrito`.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AU-6, SI-4); CIS Controls v8.1 (8, 13)

#### DBS-C03 — Imutabilidade e *object lock* para dados e logs críticos
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Logs de auditoria, evidências, registros regulatórios ou dados cujo apagamento por invasor/ransomware cause impacto alto; exigência de retenção imutável.
- **Requisito:** Habilitar versionamento e *object lock*/retenção imutável (modo *compliance* ou *governance* conforme o risco) em *buckets* críticos, com administração separada (conta distinta) e proibição de desativar a proteção sem aprovação dupla; coordenar prazos com M15 e M16. Registrar o risco de armazenar dado pessoal imutável além do prazo e o procedimento de exclusão legal (*crypto-shredding*, M07).
- **Verificação:** ACT-2: consultar configuração de versionamento, *lock* e período; ACT-3 (com T12, em *bucket* de teste): tentar apagar objeto bloqueado e confirmar recusa.
- **Evidência:** Configuração do *lock* (E2); teste de exclusão negado (E3).
- **PASS:** *Lock* ativo, período definido e exclusão negada durante a retenção.
- **FAIL:** Gatilho presente sem proteção ou com possibilidade de remoção por administrador único.
- **Gates:** G4, G5, G7
- **Referências:** documentação de *object lock* dos provedores; NIST SP 800-53 Rev. 5 (AU-9, CP-9); NIST SP 800-209 (segurança de armazenamento)

#### DBS-C04 — Acesso privado ao serviço (private endpoints) e controle de saída
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Serviços gerenciados acessados por rede pública por padrão (storage, bancos PaaS, filas, *warehouses*) em ambiente com dados `Confidencial`/`Restrito`.
- **Requisito:** Usar *private endpoints*/*private link*/*VPC endpoints* com políticas de recurso que limitem a origem (VPC/identidade) e desativar o acesso público do serviço; restringir saída para serviços de dados de terceiros e para contas/projetos externos por política (ex.: condições de organização/conta) para dificultar exfiltração por credencial comprometida (rede e egress em M10/M11).
- **Verificação:** ACT-2 (autorização escrita): consulta read-only de endpoints, políticas de recurso e *public network access*; ACT-3 (T12): teste limitado de acesso fora da rede privada a serviços próprios (acesso que deve ser negado).
- **Evidência:** Configuração redigida (E2); teste de acesso externo negado (E3).
- **PASS:** Acesso público desativado e política limita origem; acesso externo negado.
- **FAIL:** Serviço sensível mantém endpoint público sem decisão registrada.
- **Gates:** G1, G4, G7
- **Referências:** CIS Benchmarks (AWS/Azure/GCP Foundations); NIST SP 800-53 Rev. 5 (SC-7); NIST SP 800-207

#### DBS-C05 — Isolamento forte por *tenant* (banco, conta ou chave dedicada)
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** *Tenants* regulados ou de alto valor, requisitos contratuais de isolamento, histórico de incidente de vazamento entre *tenants* ou modelo definido no M02 como "isolado".
- **Requisito:** Provisionar banco/instância/esquema com credenciais próprias e DEK/KEK dedicada por *tenant* (M07, DAT-C05), com automação de provisionamento e descomissionamento (exclusão e *crypto-shredding*); impedir conexões da aplicação que compartilhem credenciais entre *tenants* quando o modelo for "isolado"; testar o isolamento em cada *release* que altere acesso a dados. Registrar o custo operacional (número de conexões, migrações por *tenant*, patching) e o plano de migração de esquema.
- **Verificação:** ACT-1: ler IaC e automação de provisionamento; ACT-3 (com T12, em homologação): com credenciais do *tenant* A, tentar acessar o banco do *tenant* B e confirmar recusa.
- **Evidência:** IaC e inventário *tenant* × recurso × chave (E2); teste cruzado negado (E3).
- **PASS:** Cada *tenant* tem recurso e credenciais próprios e o teste cruzado foi negado.
- **FAIL:** Compartilhamento de credencial ou chave entre *tenants* no modelo isolado.
- **Gates:** G1, G4, G5
- **Referências:** CSA Cloud Controls Matrix v4.1; NIST SP 800-53 Rev. 5 (SC-4, AC-4); AWS/Azure/GCP (guias de arquitetura SaaS multi-tenant)

#### DBS-C06 — Segurança de *backups* e *dumps* acessados via serviços de dados
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Serviços de dados que geram exportações lógicas, *snapshots* compartilháveis entre contas ou réplicas fora da conta/região primária.
- **Requisito:** Restringir o compartilhamento de *snapshots* e exportações a contas aprovadas, exigir criptografia com chave gerenciada pela organização (e não a chave padrão) nas cópias compartilhadas, impedir *snapshots* públicos, registrar criação e compartilhamento, e aplicar expiração; a estratégia de backup, restauração e imutabilidade permanece em M15.
- **Verificação:** ACT-2: consulta read-only de atributos de compartilhamento de *snapshots* e exportações; confirmar ausência de *snapshots* públicos.
- **Evidência:** Lista redigida de compartilhamentos (E2).
- **PASS:** Nenhum *snapshot* público; compartilhamentos só com contas aprovadas e cifrados com chave da organização.
- **FAIL:** *Snapshot* ou exportação pública/compartilhada com conta não aprovada.
- **Gates:** G4, G7
- **Referências:** CIS Benchmarks (AWS Foundations); NIST SP 800-53 Rev. 5 (CP-9, SC-28); documentação de snapshots dos provedores

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Escolher e inventariar (ACT-0).** Selecionar serviços de dados e justificar; registrar em T02 tipo, versão, classificação e modelo de responsabilidade (DBS-001). Preferir serviços gerenciados com acesso privado.
2. **Desenhar acesso (ACT-0/ACT-4).** Definir papéis: dono/DDL, aplicação, *read-only*, análise (DBS-003); autenticação por IAM/identidade (DBS-002); acesso humano via proxy/PAM (DBS-018). Artefato: matriz papel × privilégio.
3. **Desenhar isolamento multi-tenant (ACT-0/ACT-4).** Conforme o modelo do M02: RLS/esquema/banco/regras de BaaS (DBS-008, DBS-009, DBS-C05) e *namespaces* de cache/busca (DBS-010, DBS-016).
4. **Codificar a infraestrutura (ACT-4).** Declarar no IaC: rede privada, TLS, criptografia com chaves do M07, auditoria, políticas de *bucket*, ACLs de filas, baseline (DBS-001, DBS-004 a DBS-007, DBS-011, DBS-013). Executar verificação de IaC (G4).
5. **Configurar fluxos (ACT-4).** Esquemas de mensagem, DLQ, idempotência e URLs pré-assinadas curtas (DBS-012, DBS-014).
6. **Testar em homologação (ACT-3 com T12).** Testes positivos e negativos: acesso anônimo, DDL com usuário da aplicação, isolamento cruzado, URL expirada, mensagem inválida, comandos perigosos no cache. Registrar em T09/T11.
7. **⛔ PARE antes de produção.** Criar/alterar permissões de banco, ativar RLS, alterar políticas de *bucket*/fila ou rotacionar credenciais em produção exige T07, T08 e janela aprovada (ACT-6).
8. **Operar (G7).** Agendar verificação de baseline, revisão de privilégios, atualização de versões e revisão de exposição.

### 6.2 Assess & Harden

1. **Descobrir (ACT-1/ACT-2).** Listar todos os serviços de dados da conta/projeto e do IaC (leitura); cruzar com o inventário e identificar serviços "sombra" (DBS-001). Confirmar escopo e direito de uso (G0).
2. **Medir exposição primeiro (ACT-2).** Para cada serviço, verificar configuração de exposição, autenticação, TLS e acesso público de *buckets*. Verificação de portas e qualquer conexão de prova a partir de fora são `ACT-3` e exigem T12 em todos os perfis (alvos inventariados, poucas tentativas, aviso ao SOC); `ACT-2` serve apenas à consulta de configuração.
3. **Se um serviço estiver exposto sem autenticação.** Registrar achado `F-` `Crítico`/`Alto`, preservar evidência mínima e escalar de imediato (M14) — avaliar possível comprometimento já ocorrido; não acessar nem copiar o conteúdo além do mínimo para provar a exposição.
4. **Auditar privilégios e isolamento (ACT-2/ACT-3).** Consultar catálogos de privilégio, RLS, regras de BaaS, ACLs de filas e permissões de caches; testar isolamento em homologação.
5. **Verificar baseline e patches (ACT-2).** Executar a verificação do baseline e comparar versões com fim de suporte e CVEs conhecidas (CISA KEV).
6. **Priorizar (ACT-0).** Severidade conforme [risco-excecoes.md](../core/risco-excecoes.md); ordem usual: exposição pública, ausência de autenticação, privilégio excessivo, falta de TLS/criptografia, isolamento, auditoria, patching, melhorias. Artefatos: T05, T04, T06.
7. **⛔ PARE: aprovação do plano.** Obter aprovação humana para qualquer mudança em homologação/produção: fechamento de portas, mudança de permissões de banco, ativação de RLS, mudança de políticas de *bucket*, ativação de TLS obrigatório, rotação de credenciais, mudança de comandos de cache. Alertar riscos de quebra de aplicações (seção 11).
8. **Corrigir (ACT-4/ACT-5/ACT-6).** Seguir a ordem homologação → produção com T07/T08, janela e critérios de parada.
9. **Revalidar (ACT-1/ACT-2/ACT-3).** Repetir testes positivos e negativos; atualizar inventário; fechar achados com T11.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| CSPM / auditoria cloud | Prowler, ScoutSuite, Security Hub, Defender for Cloud, Security Command Center | ACT-2 | Credencial somente leitura; não cobre configuração interna do motor de banco |
| Baseline de banco e SO | CIS-CAT, scripts de auditoria do fornecedor, `lynis` (host) | ACT-2 | Executar em modo de avaliação; comparar à versão do benchmark; pode exigir conta com leitura de configuração |
| Consultas read-only a catálogos | `psql`/`mysql` com conta de auditoria (`pg_roles`, `information_schema`), `ACL LIST` do Redis, `rabbitmqctl list_permissions`, `kafka-acls --list` | ACT-2 | Apenas metadados; não ler dados de negócio; não alterar |
| Auditoria de banco | pgaudit, plugins de auditoria do MySQL/MongoDB/SQL Server, logs de dados do provedor | ACT-1/ACT-2 | Impacto de desempenho e volume de logs; configuração exige mudança (ACT-5/ACT-6) |
| Teste de exposição | Consulta de regras de rede (IaC, `describe-security-groups`) | ACT-2 (consulta de configuração); verificação de portas a partir de fora, *scan* de segmento e descoberta ativa: ACT-3 com T12 em todos os perfis | Somente ativos próprios inventariados, poucas tentativas, aviso ao SOC; nunca varredura em ativos de terceiros |
| Análise de IaC | Checkov, tfsec/Trivy config, KICS, OPA/Conftest | ACT-2 (execução pelo agente no repositório); ACT-1 (relatório fornecido) | Falsos positivos; não vê o estado real (drift: M11) |
| Regras de BaaS | Firebase Emulator Suite e testes de regras, linter de RLS do Supabase (`supabase db lint`) | ACT-1/ACT-3 (emulador) | Usar emulador/projeto de teste; não executar contra produção |
| Descoberta de dados sensíveis | Macie, Purview, Google Sensitive Data Protection | ACT-2 | Leem o conteúdo de dados reais: autorização escrita que cubra a inspeção de conteúdo, amostragem mínima, saída em contagens e metadados (inventário de dados é de M07) |
| Testes de isolamento | Testes automatizados de integração com dois *tenants* sintéticos | ACT-3 | Homologação com T12; resultado deve incluir caso negativo |

Consultas a sistemas vivos com credencial são `ACT-2` e exigem autorização escrita (`autorizacao-mudancas.md` §3); ler export fornecido pelo responsável é `ACT-1`. O agente verifica a disponibilidade; não instala nem executa ferramentas fora do escopo autorizado.

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Inventário de serviços de dados | E1/E2 | Listagem de recursos cruzada com T02 | Redigir IDs de conta, ARNs e hostnames conforme política |
| Regras de rede e atributos de exposição | E2 | Consulta read-only/IaC | Substituir IPs reais por faixas de documentação quando publicado |
| Lista de contas, métodos e privilégios | E2 | Consulta a catálogos | Remover hashes de senha e nomes de usuários pessoais se não necessários |
| Teste de recusa (anônimo, sem TLS, DDL, cruzado) | E3 | Homologação com T12 e conta de teste | Registrar data, ambiente, comando conceitual e resultado; sem dados reais |
| Parâmetros de TLS e criptografia | E2 | Config do serviço | Sem chaves/certificados privados |
| Configuração e amostras de auditoria | E2/E3 | Config + evento da ação de teste | Redigir valores de parâmetros SQL e dados pessoais |
| Políticas de *bucket*, URLs, CORS | E2/E3 | Configuração + testes de URL expirada | Nunca incluir URL pré-assinada válida; redigir assinatura |
| ACLs de filas e esquemas | E2 | `list` de ACLs e arquivos de esquema | Sem conteúdo de mensagens reais |
| Resultado de baseline | E2 | Relatório da ferramenta | Anexar apenas desvios e identificadores |
| Regras de BaaS e RLS | E2/E3 | Arquivos de regras, políticas e testes | Nunca incluir `service_role` ou chaves; indicar apenas a presença/ausência |

As regras de redação seguem [evidencias-estados.md](../core/evidencias-estados.md).

## 9. Critérios PASS/FAIL

**Agregação do domínio.** O domínio DBS é conforme somente nos termos de [evidencias-estados.md](../core/evidencias-estados.md) §9.3 e de [gates.md](../core/gates.md): todos os requisitos obrigatórios aplicáveis ao perfil em `PASS`, `NOT_APPLICABLE` justificado ou exceção vigente, e as condicionais com gatilho presente em `PASS` ou com decisão registrada. Este módulo não define agregação nem regra de gate próprias; reportar a contagem por estado. Cada tecnologia da amostra é avaliada separadamente (um banco `PASS` não cobre um cache `FAIL`). Sem evidência de força suficiente, o estado permanece `NOT_TESTED`; sem acesso, `BLOCKED`.

**Falhas que tipicamente são `Crítico`/`Alto`** (orientação; a severidade final segue [risco-excecoes.md](../core/risco-excecoes.md)):
- Banco, cache, índice de busca, *broker* ou *bucket* com dados sensíveis acessíveis da internet sem autenticação (DBS-001, DBS-002, DBS-010, DBS-013, DBS-016).
- Credenciais padrão ou administrador sem MFA em serviço com dado `Restrito` (DBS-002).
- Aplicação conectada como superusuário/dono do esquema (DBS-003).
- Regras de BaaS abertas ou chave de serviço em código cliente (DBS-009).
- Ausência de RLS ou isolamento ineficaz em tabelas multi-tenant com dados reais (DBS-008).
- Serviço sem TLS ou sem criptografia em repouso com dado `Restrito` (DBS-004, DBS-005).
- Versão com vulnerabilidade explorada ativamente (CISA KEV) não corrigida (DBS-007).
- Ausência de auditoria em banco com dado `Restrito` (DBS-006).

## 10. Exceções e escalonamento

**Pode ser excepcionado (T10; duração máxima conforme [risco-excecoes.md](../core/risco-excecoes.md) §9, pela severidade do achado antes dos controles compensatórios)** com controles compensatórios: exposição por lista restrita de IPs durante migração (com autenticação forte, TLS, monitoramento e prazo curto); versão do motor fora de suporte com isolamento de rede, monitoramento adicional e plano de atualização; TLS opcional em canal local de baixa sensibilidade com segmentação; privilégios de leitura mais amplos para análise com mascaramento e registro; URL pré-assinada com validade superior ao recomendado para arquivos grandes (com escopo de objeto único).

**Não pode ser excepcionado:** acesso público/anônimo a serviço com dado `Confidencial`/`Restrito`; credencial padrão em serviço exposto; chave de serviço de BaaS em código cliente; regra de BaaS aberta com dados reais; aplicação como superusuário em *tenant* compartilhado; acesso de produção com credencial compartilhada permanente.

**Aprovação:** autoridade mínima conforme a tabela de [risco-excecoes.md](../core/risco-excecoes.md) §8 (por severidade residual e perfil). Este módulo acrescenta: o responsável técnico do serviço é consultado e, quando houver dado pessoal, o encarregado (DPO); o agente redige a exceção e nunca a aprova.

**Escalonar** imediatamente ao responsável pelo sistema e ao Chief Security Architect, com acionamento de M14: serviço de dados exposto sem autenticação com dados reais (possível comprometimento prévio), indício de exfiltração, credencial de BaaS/administração exposta (com M07 para revogação), perda de isolamento entre *tenants* (com M16 para avaliação de notificação).

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Fechar exposição pública / mover para acesso privado | Clientes legítimos perdem acesso; integrações externas quebram | Mapear consumidores pelos logs; comunicar; janela; liberar origem específica temporária | Restaurar a regra anterior (T08) apenas com origem restrita e prazo; nunca reabrir `0.0.0.0/0` |
| Revogar privilégios/separar usuário da aplicação | Falhas em rotinas que usavam privilégio excessivo | Auditar uso real de privilégios; testar em homologação; fazer *grants* progressivos | Reconceder o privilégio específico (script prévio no T08) |
| Ativar/forçar RLS | Consultas retornam vazio; degradação de desempenho; quebra de migrações e jobs | Testes de isolamento e de carga; políticas com índices em `tenant_id`; papéis de manutenção explícitos | Desabilitar a política na tabela afetada (`ACT-6`, aprovada) e reabilitar após correção; manter *backup* |
| Exigir TLS com validação | Clientes antigos falham; certificado expira | Inventariar clientes e bibliotecas; automatizar renovação (M10) | Permitir temporariamente o modo anterior por exceção com prazo |
| Habilitar criptografia em serviço existente | Recriação/restauração, indisponibilidade, custo | Cópia criptografada, janela, teste de restauração | Manter o recurso anterior até a validação; reverter o DNS/endpoint |
| Auditoria detalhada (pgaudit, data events) | Aumento de volume/latência/custo | Escopo por papel/objeto sensível; teste de carga | Reduzir o escopo de auditoria para o essencial, nunca desligar privilégios/login |
| Restringir comandos de cache | Aplicações usam `KEYS`/`EVAL`/`CONFIG` | Revisar uso; migrar para `SCAN`; testar | Reabilitar comando específico por papel dedicado e temporário |
| Aplicar ACLs em Kafka/RabbitMQ/filas | Produtores/consumidores legítimos bloqueados | Habilitar *logging* de negação; começar com modo de auditoria/simulação quando existir | Reaplicar ACL anterior ampla por prazo curto, com exceção registrada |
| Bloqueio de acesso público e política de *bucket* | Quebra de sites/CDN/downloads | Servir via CDN com acesso privado; mapear acessos nos logs | Restaurar política anterior específica ao prefixo necessário |
| Encurtar URLs pré-assinadas | *Uploads* longos expiram | Usar *multipart* com renovação; validade por operação | Estender a validade apenas para a operação afetada |
| Aplicar patch/mudar versão de motor | Incompatibilidade, indisponibilidade | Ambiente de teste, janela, *backup* e plano de reversão do provedor | Restaurar *snapshot* ou voltar à versão anterior (quando suportado) |

## 12. Exemplos seguros e anti-padrões

| Faça | Não faça |
|---|---|
| Banco em sub-rede privada com acesso por proxy/IAM e TLS `verify-full` | Banco com IP público e regra de entrada `0.0.0.0/0` "só para testes" |
| Usuário da aplicação apenas com DML nas tabelas necessárias; migrações com papel separado | Aplicação com a senha do dono do esquema/`postgres` |
| RLS com `FORCE ROW LEVEL SECURITY` e `tenant_id` do contexto da sessão | Confiar apenas em `WHERE tenant_id = ?` escrito em cada consulta |
| Firebase/Supabase com regras e RLS por usuário; chave de serviço só no servidor | Regra `allow read, write: if true`; `service_role` no aplicativo móvel |
| Redis com ACL, TLS e comandos administrativos restritos; Memcached com UDP desabilitado | Redis sem senha com `protected-mode no` e porta publicada |
| *Bucket* privado com bloqueio de acesso público e URLs de 10 minutos | *Bucket* com `Principal: *` e URLs de 30 dias |
| Consumidor valida esquema, DLQ restrita e idempotência | DLQ legível por todos; mensagem confiável por estar "dentro da rede" |

**Exemplos conceituais (EXAMPLE_ONLY, sem valores reais):**

```sql
-- PostgreSQL: papel de aplicação sem DDL e RLS imposta por tenant (exemplo)
CREATE ROLE app_user LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
GRANT SELECT, INSERT, UPDATE, DELETE ON orders TO app_user;
ALTER TABLE orders ENABLE ROW LEVEL SECURITY;
ALTER TABLE orders FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON orders
  USING (tenant_id = current_setting('app.tenant_id')::uuid)
  WITH CHECK (tenant_id = current_setting('app.tenant_id')::uuid);
-- A aplicação define o contexto por TRANSAÇÃO, a partir da sessão autenticada (nunca de entrada não validada):
--   BEGIN; SELECT set_config('app.tenant_id', $1, true);  -- true = escopo de transação (SET LOCAL)
-- Com pool (ex.: PgBouncer em modo transação), nunca usar SET de sessão; resetar o contexto ao devolver a conexão.
```

```conf
# Redis (exemplo conceitual): ACL mínima, TLS e comandos de risco negados
protected-mode yes
bind 192.0.2.10   # endereço fictício de documentação
tls-port 6379
port 0
user default off
user app on >EXAMPLE_ONLY_NOT_A_SECRET ~app:* +@read +@write -@dangerous -@admin
```

**Anti-padrão de verificação:** conectar-se a um serviço exposto "para ver o que há dentro" — proibido; registrar a exposição com evidência mínima (configuração/resposta de recusa/aceitação sem listar dados) e escalar.

## 13. Exemplo de atuação do agente

**Usuário:** "Meu app usa Supabase e Redis na nuvem. Pode ver se está tudo certo com os dados?"

**Agente (triagem, `ACT-0`/`ACT-1`):** "Perfil assumido `P2` (dados de clientes, premissa registrada); modo `AH`. Vou usar o M08, com M07 para chaves/segredos. Preciso do escopo (projeto e conta), da permissão para consultas read-only de configuração (`ACT-2`) e de acesso de leitura ao repositório. Não farei testes de acesso ativos nem contra produção sem T12."

**Agente (análise, `ACT-1`):** "Resultados preliminares:
- DBS-009 `FAIL` (E2, confiança Alta): a chave `service_role` aparece no código do aplicativo (valor `<REDACTED>`), e a tabela `invoices` está exposta pelo esquema público sem RLS (`profiles` tem RLS). Achado `F-001` (`service_role`, `Crítico`: contorna RLS) e achado `F-002` (`invoices` sem RLS, `Alto`). Ambos são `FAIL` pelo critério do requisito, sem `PARTIAL`. É preciso revogar e rotacionar a chave (M07, DAT-013).
- DBS-010 `NOT_TESTED`: não tenho a configuração do Redis; peço o `redis.conf`/parâmetros do serviço gerenciado.
- DBS-001 `BLOCKED`: sem listagem de recursos de rede; indico o que preciso (regras de entrada).
- DBS-003, DBS-008 `NOT_TESTED` (precisam de `ACT-2` autorizado e de `ACT-3` com T12)."

**Agente (parada):** "⛔ PARE. A rotação da `service_role` e a ativação de RLS em `invoices` são mudanças em produção (`ACT-6`). Preparei: (1) T07 para rotação; (2) script de RLS com política por `auth.uid()` e teste negativo para homologação; (3) T08: antes de ativar RLS, validar as consultas do aplicativo em homologação, pois a ativação pode devolver resultados vazios; reversão por `ALTER TABLE ... DISABLE ROW LEVEL SECURITY` mediante aprovação. Não executarei nada em produção sem T07 aprovado por pessoa autorizada diferente de quem implementa, com janela e executor nomeado."

**Usuário:** "Aprovado para homologação apenas; produção na sexta."

**Agente (conferência):** "Isso cobre apenas `ACT-5`: aplicar o script em homologação. Para registrar `CHG-001` preciso confirmar: aprovação do responsável técnico (nome e papel), plano de testes T09, estratégia de *rollback* e dados de homologação não reais ou mascarados. Com isso, aplico o script em homologação (`ACT-5`). **Isso não autoriza o teste cruzado** (usuário A lê fatura de B), que é `ACT-3` e exige T12 próprio, separado da aprovação de mudança. Peço o T12 com: alvos e exclusões (somente o projeto de homologação), ações permitidas (leitura/escrita cruzada com contas de teste), janela, limites de taxa, contas de teste A e B, contatos técnico e de emergência, critérios de parada, tratamento de dados (sintéticos), aviso ao SOC/provedor quando aplicável. Quando o T12 estiver completo e aprovado por quem tem autoridade sobre o ativo, executo o teste (incluindo requisições intercaladas de A e B na mesma conexão do *pool*), registro E3 e atualizo DBS-008/DBS-009. Até lá, não executo nenhum teste ativo. Em produção, aguardo o T07 completo de sexta. DBS-010 e DBS-001 seguem `NOT_TESTED`/`BLOCKED` até receber os dados pedidos."

## 14. Referências oficiais

- CIS Benchmarks (PostgreSQL, MySQL, MongoDB, Redis, AWS/Azure/GCP Foundations, Windows/Linux; versão por produto) — CIS — https://www.cisecurity.org/cis-benchmarks — registro: REF-047. Baseline de DBS-007 e DBS-013.
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Inventário, proteção de dados e controle de acesso.
- NIST SP 800-53 Rev. 5, release 5.2.0 (AC, SC, AU, CM) — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Mapeamento indicativo dos controles.
- NIST SP 800-52 Rev. 2 (TLS) — NIST — https://csrc.nist.gov/pubs/sp/800/52/r2/final — registro: REF-013. Complementa DBS-004 (configuração em M10).
- NIST SP 800-40 Rev. 4 (patching) — NIST — https://csrc.nist.gov/pubs/sp/800/40/r4/final — registro: REF-012. Base de DBS-007.
- NIST SP 800-207 (Zero Trust) — NIST — https://csrc.nist.gov/pubs/sp/800/207/final — registro: REF-008. Acesso privado e mínimo (DBS-018, DBS-C04).
- NIST SP 800-228 (API protection for cloud-native systems) — NIST — https://csrc.nist.gov/pubs/sp/800/228/upd1/final — registro: REF-022. Contexto de acesso a dados por APIs cloud-native.
- OWASP API Security Top 10 2023 — OWASP — https://owasp.org/API-Security/ — registro: REF-034. Isolamento por objeto (DBS-008, DBS-009).
- OWASP Top 10:2025 — OWASP — https://owasp.org/Top10/2025/ — registro: REF-037. Configuração insegura e controle de acesso.
- OWASP Cheat Sheet Series — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Validação de entrada, upload de arquivos e autenticação de mensagens.
- OWASP Top 10 for LLM Applications 2026 — OWASP GenAI — https://genai.owasp.org/top-10-for-llm-applications-2026/ — registro: REF-039. Vetores e embeddings (DBS-016).
- CSA Cloud Controls Matrix v4.1 — Cloud Security Alliance — https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1 — registro: REF-056. Isolamento multi-tenant (DBS-008, DBS-C05).
- CISA Known Exploited Vulnerabilities Catalog — CISA — https://www.cisa.gov/known-exploited-vulnerabilities — registro: REF-063. Priorização de patches (DBS-007).
- NIST SP 800-88 Rev. 2 (sanitização) — NIST — https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf — registro: REF-015. Descarte de volumes e mídia de armazenamentos.
- MITRE ATT&CK v20 — MITRE — https://attack.mitre.org/ — registro: REF-048. Técnicas de acesso e exfiltração (Valid Accounts, Exploit Public-Facing Application).
- MITRE CWE — MITRE — https://cwe.mitre.org/ — registro: REF-051. CWE-250, CWE-306, CWE-732, CWE-1392 citados.
- Documentação oficial de Firebase Security Rules, Supabase RLS, PostgreSQL RLS, Redis Security/ACL, Apache Kafka Security, RabbitMQ e de bloqueio de acesso público/URLs pré-assinadas dos provedores — fornecedores — URLs raiz oficiais de cada fornecedor — registro: REF-111. Detalhes de configuração por tecnologia.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 — Governança | Políticas de retenção, classificação e responsabilidade pelos serviços de dados | DBS-001, DBS-014 |
| M02 — Modelagem de ameaças | Define o modelo de isolamento multi-tenant e fronteiras de confiança; este módulo impõe no armazenamento | DBS-008, DBS-C05 |
| M03 — Identidade e autorização | Identidades de usuário e de serviço, federação para acesso a dados | DBS-002, DBS-009 |
| M04 — PAM e SoD | Acesso humano privilegiado a bancos, *break-glass*, segregação DBA/segurança | DBS-018, DBS-003 |
| M05 — Aplicações | Injeção SQL, validação de entrada e upload de arquivos | DBS-012, DBS-014 |
| M06 — APIs | Autorização por objeto, emissão de URLs pré-assinadas após autorização | DBS-008, DBS-014 |
| M07 — Dados, criptografia, chaves e segredos | Política de criptografia, KMS, segredos de conexão, tokenização e retenção aplicadas por este módulo | DBS-004, DBS-005, DBS-010, DBS-017 |
| M09 — SO e endpoints | *Hardening* e patching do SO de servidores de dados autogerenciados | DBS-007 |
| M10 — Redes, DNS e TLS | Segmentação, *private endpoints*, egress e configuração TLS | DBS-001, DBS-004, DBS-C04 |
| M11 — Cloud, containers e IaC | CSPM, IaC e serviços gerenciados que hospedam os armazenamentos | DBS-001, DBS-013 |
| M12 — DevSecOps | Pipeline de migrações e segredos no CI | DBS-003 |
| M14 — Logging e resposta | Destino e alertas dos logs de auditoria; incidente por exposição de dados | DBS-006, DBS-C02 |
| M15 — Backup e resiliência | Backups, imutabilidade e restauração dos armazenamentos | DBS-C03, DBS-C06 |
| M16 — Privacidade | Retenção, minimização e notificação em perda de isolamento | DBS-014, DBS-008 |
| M17 — Terceiros | Provedores de armazenamento/BaaS e compartilhamento de dados com terceiros | DBS-009, DBS-C04 |
| M18 — IA/LLM | Autorização de documentos em RAG; este módulo cobre exposição e autenticação de bancos vetoriais | DBS-016 |
| M19 — Segurança física | Descarte físico de mídia | DBS-005 |
| M20 — Testes e auditoria | Programa de testes e gestão de evidências | todos |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Data Security (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-B (RB-001, RB-004, RB-006, RB-013, RB-042, RB-069 a RB-075) |
