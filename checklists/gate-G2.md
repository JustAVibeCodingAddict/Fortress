# Checklist do gate G2 — Pull request / alteração de código

> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos. Não edite manualmente: altere o módulo e gere de novo.

Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` ([core/evidencias-estados.md](../core/evidencias-estados.md)).

Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e `Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.

## M02 — TMA

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TMA-001](../modules/M02-modelagem-ameacas-arquitetura.md#tma-001--modelo-de-ameaças-registrado-antes-do-gate-de-arquitetura) | Modelo de ameaças registrado antes do gate de arquitetura | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-003](../modules/M02-modelagem-ameacas-arquitetura.md#tma-003--dfd-com-fronteiras-de-confiança-e-fluxos-de-dados-classificados) | DFD com fronteiras de confiança e fluxos de dados classificados | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-005](../modules/M02-modelagem-ameacas-arquitetura.md#tma-005--inventário-de-ativos-e-pontos-de-entrada-ligados-ao-modelo) | Inventário de ativos e pontos de entrada ligados ao modelo | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-008](../modules/M02-modelagem-ameacas-arquitetura.md#tma-008--falha-segura-fail-secure-definida-e-testada-nos-pontos-de-decisão) | Falha segura (*fail secure*) definida e testada nos pontos de decisão | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-009](../modules/M02-modelagem-ameacas-arquitetura.md#tma-009--seguro-por-padrão-e-redução-de-superfície) | Seguro por padrão e redução de superfície | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-011](../modules/M02-modelagem-ameacas-arquitetura.md#tma-011--derivação-de-requisitos-e-tratamento-de-cada-ameaça-priorizada) | Derivação de requisitos e tratamento de cada ameaça priorizada | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-012](../modules/M02-modelagem-ameacas-arquitetura.md#tma-012--modelo-vivo-gatilhos-de-atualização-e-revisão-periódica) | Modelo vivo: gatilhos de atualização e revisão periódica | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-018](../modules/M02-modelagem-ameacas-arquitetura.md#tma-018--revisão-de-arquitetura-e-adrs-de-segurança) | Revisão de arquitetura e ADRs de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-C01](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c01--escolha-e-adr-do-modelo-de-tenancy-silo-pool-bridge) | Escolha e ADR do modelo de tenancy (*silo*, *pool*, *bridge*) | COND. | P2, P3 |  |  |  |
| [TMA-C02](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c02--padrões-seguros-de-borda-gateway-bff-e-token-exchange) | Padrões seguros de borda: *gateway*, BFF e *token exchange* | COND. | P2, P3 |  |  |  |
| [TMA-C03](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c03--atores-e-fronteiras-de-ia-no-modelo-ponteiro-para-m18) | Atores e fronteiras de IA no modelo (ponteiro para M18) | COND. | P1, P2, P3 |  |  |  |
| [TMA-C05](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c05--modelo-como-código-e-verificação-automatizada-de-regras-de-arquitetura) | Modelo como código e verificação automatizada de regras de arquitetura | COND. | P2, P3 |  |  |  |

## M03 — IAM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [IAM-002](../modules/M03-identidade-autenticacao-autorizacao.md#iam-002--política-de-senhas-conforme-nist-sp-800-63-4) | Política de senhas conforme NIST SP 800-63-4 | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-003](../modules/M03-identidade-autenticacao-autorizacao.md#iam-003--armazenamento-seguro-de-senhas) | Armazenamento seguro de senhas | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-006](../modules/M03-identidade-autenticacao-autorizacao.md#iam-006--defesa-contra-credential-stuffing-e-força-bruta) | Defesa contra credential stuffing e força bruta | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-007](../modules/M03-identidade-autenticacao-autorizacao.md#iam-007--recuperação-de-conta-segura) | Recuperação de conta segura | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-008](../modules/M03-identidade-autenticacao-autorizacao.md#iam-008--oidcoauth-20-seguro-conforme-rfc-9700) | OIDC/OAuth 2.0 seguro conforme RFC 9700 | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-009](../modules/M03-identidade-autenticacao-autorizacao.md#iam-009--saml-com-validação-de-assinatura-e-proteção-contra-signature-wrapping) | SAML com validação de assinatura e proteção contra signature wrapping | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-010](../modules/M03-identidade-autenticacao-autorizacao.md#iam-010--tempo-de-vida-rotação-e-revogação-de-tokens) | Tempo de vida, rotação e revogação de tokens | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-011](../modules/M03-identidade-autenticacao-autorizacao.md#iam-011--sessões-geradas-e-controladas-no-servidor) | Sessões geradas e controladas no servidor | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-012](../modules/M03-identidade-autenticacao-autorizacao.md#iam-012--cookies-de-sessão-e-logout-com-invalidação-no-servidor) | Cookies de sessão e logout com invalidação no servidor | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-013](../modules/M03-identidade-autenticacao-autorizacao.md#iam-013--modelo-central-de-autorização-com-negação-por-padrão) | Modelo central de autorização com negação por padrão | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-014](../modules/M03-identidade-autenticacao-autorizacao.md#iam-014--contexto-de-tenant-derivado-da-identidade-autenticada) | Contexto de tenant derivado da identidade autenticada | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-018](../modules/M03-identidade-autenticacao-autorizacao.md#iam-018--eventos-de-identidade-registrados) | Eventos de identidade registrados | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-019](../modules/M03-identidade-autenticacao-autorizacao.md#iam-019--impersonação-login-como-aspecto-de-identidade-e-sessão) | Impersonação ("login como"): aspecto de identidade e sessão | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-C02](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c02--política-de-autorização-como-código-opa-cedar-ou-equivalente) | Política de autorização como código (OPA, Cedar ou equivalente) | COND. | P2, P3 |  |  |  |
| [IAM-C05](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c05--padrão-bff-para-spas-e-clientes-públicos) | Padrão BFF para SPAs e clientes públicos | COND. | P2, P3 |  |  |  |

## M05 — APP

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [APP-001](../modules/M05-aplicacoes-logica-negocio.md#app-001--validação-de-entrada-no-servidor-por-allowlist-e-esquema) | Validação de entrada no servidor por allowlist e esquema | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-002](../modules/M05-aplicacoes-logica-negocio.md#app-002--consultas-parametrizadas-e-prevenção-de-injeção-em-sql-nosql-e-ldap) | Consultas parametrizadas e prevenção de injeção em SQL, NoSQL e LDAP | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-003](../modules/M05-aplicacoes-logica-negocio.md#app-003--execução-de-comandos-de-so-e-templates-sem-injeção) | Execução de comandos de SO e templates sem injeção | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-004](../modules/M05-aplicacoes-logica-negocio.md#app-004--encoding-de-saída-por-contexto-e-auto-escaping) | Encoding de saída por contexto e auto-escaping | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-005](../modules/M05-aplicacoes-logica-negocio.md#app-005--política-csp-básica-em-p1-nonce-ou-hash-a-partir-de-p2-e-implantação-via-report-only) | Política CSP (básica em P1; nonce ou hash a partir de P2) e implantação via report-only | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-006](../modules/M05-aplicacoes-logica-negocio.md#app-006--cabeçalhos-http-de-segurança-essenciais) | Cabeçalhos HTTP de segurança essenciais | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-007](../modules/M05-aplicacoes-logica-negocio.md#app-007--proteção-contra-csrf-com-samesite-e-token) | Proteção contra CSRF com SameSite e token | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-008](../modules/M05-aplicacoes-logica-negocio.md#app-008--ssrf-no-código-allowlist-de-destino-e-resolução-controlada) | SSRF no código: allowlist de destino e resolução controlada | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-009](../modules/M05-aplicacoes-logica-negocio.md#app-009--desserialização-segura-e-parsers-xml-sem-entidades-externas) | Desserialização segura e parsers XML sem entidades externas | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-010](../modules/M05-aplicacoes-logica-negocio.md#app-010--prevenção-de-path-traversal-e-acesso-a-arquivos-por-identificador) | Prevenção de path traversal e acesso a arquivos por identificador | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-011](../modules/M05-aplicacoes-logica-negocio.md#app-011--upload-de-arquivos-tipo-tamanho-e-armazenamento-fora-da-raiz-web) | Upload de arquivos: tipo, tamanho e armazenamento fora da raiz web | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-012](../modules/M05-aplicacoes-logica-negocio.md#app-012--limites-de-recursos-redos-e-erros-de-inteiromemória) | Limites de recursos, ReDoS e erros de inteiro/memória | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-013](../modules/M05-aplicacoes-logica-negocio.md#app-013--tratamento-de-erros-sem-vazamento-de-informação) | Tratamento de erros sem vazamento de informação | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-014](../modules/M05-aplicacoes-logica-negocio.md#app-014--debug-diagnóstico-e-feature-flags-desativados-ou-protegidos-em-produção) | Debug, diagnóstico e feature flags desativados ou protegidos em produção | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-015](../modules/M05-aplicacoes-logica-negocio.md#app-015--fluxo-de-negócio-e-valores-calculados-impostos-no-servidor) | Fluxo de negócio e valores calculados impostos no servidor | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-016](../modules/M05-aplicacoes-logica-negocio.md#app-016--condições-de-corrida-toctou-e-idempotência-em-operações-críticas) | Condições de corrida, TOCTOU e idempotência em operações críticas | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-017](../modules/M05-aplicacoes-logica-negocio.md#app-017--limites-de-uso-e-controles-contra-abuso-de-funcionalidades) | Limites de uso e controles contra abuso de funcionalidades | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-018](../modules/M05-aplicacoes-logica-negocio.md#app-018--casos-de-abuso-testáveis-e-testes-negativos-automatizados) | Casos de abuso testáveis e testes negativos automatizados | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-019](../modules/M05-aplicacoes-logica-negocio.md#app-019--segredos-chaves-privilegiadas-e-dados-sensíveis-fora-do-cliente) | Segredos, chaves privilegiadas e dados sensíveis fora do cliente | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-020](../modules/M05-aplicacoes-logica-negocio.md#app-020--clientes-móveis-alinhados-ao-owasp-masvs) | Clientes móveis alinhados ao OWASP MASVS | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-021](../modules/M05-aplicacoes-logica-negocio.md#app-021--clientes-desktop-atualização-assinada-ipc-e-electron-endurecido) | Clientes desktop: atualização assinada, IPC e Electron endurecido | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-022](../modules/M05-aplicacoes-logica-negocio.md#app-022--binding-seguro-de-objetos-e-redirecionamentos-validados) | Binding seguro de objetos e redirecionamentos validados | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-023](../modules/M05-aplicacoes-logica-negocio.md#app-023--regras-de-sast-específicas-da-aplicação-e-revisão-dos-caminhos-sensíveis) | Regras de SAST específicas da aplicação e revisão dos caminhos sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-C01](../modules/M05-aplicacoes-logica-negocio.md#app-c01--trusted-types-contra-xss-baseado-em-dom) | Trusted Types contra XSS baseado em DOM | COND. | P2, P3 |  |  |  |
| [APP-C02](../modules/M05-aplicacoes-logica-negocio.md#app-c02--coop-coep-e-isolamento-de-origem-cruzada) | COOP, COEP e isolamento de origem cruzada | COND. | P2, P3 |  |  |  |
| [APP-C03](../modules/M05-aplicacoes-logica-negocio.md#app-c03--varredura-de-malware-e-desarme-de-conteúdo-em-uploads) | Varredura de malware e desarme de conteúdo em uploads | COND. | P2, P3 |  |  |  |
| [APP-C04](../modules/M05-aplicacoes-logica-negocio.md#app-c04--linguagens-memory-safe-e-hardening-para-código-nativo-novo) | Linguagens memory-safe e hardening para código nativo novo | COND. | P2, P3 |  |  |  |
| [APP-C05](../modules/M05-aplicacoes-logica-negocio.md#app-c05--resiliência-do-cliente-anti-tampering-quando-houver-risco-de-fraude-no-cliente) | Resiliência do cliente (anti-tampering) quando houver risco de fraude no cliente | COND. | P3 |  |  |  |
| [APP-C06](../modules/M05-aplicacoes-logica-negocio.md#app-c06--subresource-integrity-e-controle-de-scripts-de-terceiros) | Subresource Integrity e controle de scripts de terceiros | COND. | P2, P3 |  |  |  |
| [APP-C07](../modules/M05-aplicacoes-logica-negocio.md#app-c07--antiautomação-e-verificação-adicional-em-fluxos-de-alto-abuso) | Antiautomação e verificação adicional em fluxos de alto abuso | COND. | P2, P3 |  |  |  |

## M06 — API

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [API-001](../modules/M06-apis-integracoes.md#api-001--inventário-de-apis-com-especificação-como-fonte-de-verdade) | Inventário de APIs com especificação como fonte de verdade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-003](../modules/M06-apis-integracoes.md#api-003--validação-de-tokens-no-servidor-de-recursos) | Validação de tokens no servidor de recursos | OBRIG. | P1, P2, P3 |  |  |  |
| [API-004](../modules/M06-apis-integracoes.md#api-004--autenticação-obrigatória-por-padrão-e-chaves-de-api-como-fator-único-proibidas-em-operações-sensíveis) | Autenticação obrigatória por padrão e chaves de API como fator único proibidas em operações sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [API-005](../modules/M06-apis-integracoes.md#api-005--autorização-por-objeto-com-contexto-de-tenant-em-cada-handler) | Autorização por objeto com contexto de tenant em cada handler | OBRIG. | P1, P2, P3 |  |  |  |
| [API-006](../modules/M06-apis-integracoes.md#api-006--autorização-por-função-em-cada-operação) | Autorização por função em cada operação | OBRIG. | P1, P2, P3 |  |  |  |
| [API-007](../modules/M06-apis-integracoes.md#api-007--dtos-de-resposta-e-prevenção-de-exposição-excessiva) | DTOs de resposta e prevenção de exposição excessiva | OBRIG. | P1, P2, P3 |  |  |  |
| [API-008](../modules/M06-apis-integracoes.md#api-008--prevenção-de-mass-assignment-e-autorização-por-propriedade-na-escrita) | Prevenção de mass assignment e autorização por propriedade na escrita | OBRIG. | P1, P2, P3 |  |  |  |
| [API-009](../modules/M06-apis-integracoes.md#api-009--validação-de-esquema-de-requisição-no-servidor) | Validação de esquema de requisição no servidor | OBRIG. | P1, P2, P3 |  |  |  |
| [API-010](../modules/M06-apis-integracoes.md#api-010--validação-de-resposta-e-erros-sem-vazamento) | Validação de resposta e erros sem vazamento | OBRIG. | P1, P2, P3 |  |  |  |
| [API-012](../modules/M06-apis-integracoes.md#api-012--limites-de-payload-paginação-timeouts-e-complexidade) | Limites de payload, paginação, timeouts e complexidade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-014](../modules/M06-apis-integracoes.md#api-014--proteção-contra-ssrf-em-funcionalidades-que-buscam-urls) | Proteção contra SSRF em funcionalidades que buscam URLs | OBRIG. | P1, P2, P3 |  |  |  |
| [API-015](../modules/M06-apis-integracoes.md#api-015--cors-restritivo-e-configuração-segura-do-ponto-de-acesso) | CORS restritivo e configuração segura do ponto de acesso | OBRIG. | P1, P2, P3 |  |  |  |
| [API-018](../modules/M06-apis-integracoes.md#api-018--consumo-de-apis-de-terceiros-como-entrada-não-confiável) | Consumo de APIs de terceiros como entrada não confiável | OBRIG. | P1, P2, P3 |  |  |  |
| [API-019](../modules/M06-apis-integracoes.md#api-019--autorização-consistente-em-lote-exportações-e-canais-alternativos) | Autorização consistente em lote, exportações e canais alternativos | OBRIG. | P1, P2, P3 |  |  |  |
| [API-020](../modules/M06-apis-integracoes.md#api-020--recebimento-seguro-de-webhooks) | Recebimento seguro de webhooks | OBRIG. | P1, P2, P3 |  |  |  |
| [API-021](../modules/M06-apis-integracoes.md#api-021--logs-de-acesso-e-eventos-de-segurança-de-api) | Logs de acesso e eventos de segurança de API | OBRIG. | P1, P2, P3 |  |  |  |
| [API-022](../modules/M06-apis-integracoes.md#api-022--testes-de-segurança-de-api-no-pipeline) | Testes de segurança de API no pipeline | OBRIG. | P1, P2, P3 |  |  |  |
| [API-C01](../modules/M06-apis-integracoes.md#api-c01--graphql-profundidade-complexidade-introspecção-batching-e-autorização-por-campo) | GraphQL: profundidade, complexidade, introspecção, batching e autorização por campo | COND. | P1, P2, P3 |  |  |  |
| [API-C02](../modules/M06-apis-integracoes.md#api-c02--grpc-tlsmtls-reflection-desligada-e-autorização-por-método) | gRPC: TLS/mTLS, reflection desligada e autorização por método | COND. | P1, P2, P3 |  |  |  |
| [API-C03](../modules/M06-apis-integracoes.md#api-c03--websockets-autenticação-no-handshake-origem-e-limites) | WebSockets: autenticação no handshake, origem e limites | COND. | P1, P2, P3 |  |  |  |
| [API-C04](../modules/M06-apis-integracoes.md#api-c04--webhooks-de-saída-ssrf-assinatura-idempotência-e-rotação) | Webhooks de saída: SSRF, assinatura, idempotência e rotação | COND. | P1, P2, P3 |  |  |  |
| [API-C06](../modules/M06-apis-integracoes.md#api-c06--apis-assíncronas-e-de-eventos-asyncapi-filas-streams) | APIs assíncronas e de eventos (AsyncAPI, filas, streams) | COND. | P2, P3 |  |  |  |

## M07 — DAT

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DAT-005](../modules/M07-dados-criptografia-chaves-segredos.md#dat-005--algoritmos-aprovados-e-proibidos) | Algoritmos aprovados e proibidos | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-006](../modules/M07-dados-criptografia-chaves-segredos.md#dat-006--bibliotecas-maduras-sem-cripto-caseira-csprng-e-uso-correto-de-nonce) | Bibliotecas maduras, sem cripto caseira, CSPRNG e uso correto de *nonce* | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-011](../modules/M07-dados-criptografia-chaves-segredos.md#dat-011--segredos-em-cofre-nunca-em-código-imagens-ou-arquivos-versionados) | Segredos em cofre, nunca em código, imagens ou arquivos versionados | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-014](../modules/M07-dados-criptografia-chaves-segredos.md#dat-014--tokenização-mascaramento-e-pseudonimização-por-finalidade) | Tokenização, mascaramento e pseudonimização por finalidade | OBRIG. | P2, P3 |  |  |  |

## M08 — DBS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DBS-009](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-009--baas-regras-do-firebase-rls-do-supabase-e-chaves-anônima-vs-de-serviço) | BaaS: regras do Firebase, RLS do Supabase e chaves anônima vs. de serviço | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-012](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-012--validação-de-mensagens-mensagens-envenenadas-dlq-e-replay) | Validação de mensagens, mensagens envenenadas, DLQ e replay | OBRIG. | P2, P3 |  |  |  |
| [DBS-014](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-014--object-storage-urls-pré-assinadas-cors-logs-versionamento-e-retenção) | Object storage: URLs pré-assinadas, CORS, logs, versionamento e retenção | OBRIG. | P2, P3 |  |  |  |
| [DBS-C01](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c01--integridade-e-autenticidade-de-mensagens) | Integridade e autenticidade de mensagens | COND. | P2, P3 |  |  |  |

## M11 — CLD

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [CLD-012](../modules/M11-cloud-containers-kubernetes-iac.md#cld-012--serverless-e-serviços-gerenciados-permissões-por-função-segredos-e-eventos-não-confiáveis) | *Serverless* e serviços gerenciados: permissões por função, segredos e eventos não confiáveis | OBRIG. | P1, P2, P3 |  |  |  |

## M12 — DSO

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DSO-001](../modules/M12-devsecops-cicd-repositorios.md#dso-001--sdlc-seguro-documentado-e-mapeado-ao-nist-ssdf) | SDLC seguro documentado e mapeado ao NIST SSDF | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-002](../modules/M12-devsecops-cicd-repositorios.md#dso-002--acesso-ao-vcs-com-sso-mfa-e-menor-privilégio) | Acesso ao VCS com SSO, MFA e menor privilégio | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-003](../modules/M12-devsecops-cicd-repositorios.md#dso-003--proteção-de-branches-e-tags-sem-force-push-sem-exclusão-sem-push-direto) | Proteção de branches e tags: sem force-push, sem exclusão, sem push direto | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-004](../modules/M12-devsecops-cicd-repositorios.md#dso-004--revisão-de-código-obrigatória-por-pessoa-distinta-do-autor) | Revisão de código obrigatória por pessoa distinta do autor | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-005](../modules/M12-devsecops-cicd-repositorios.md#dso-005--verificações-obrigatórias-como-condição-de-merge) | Verificações obrigatórias como condição de merge | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-006](../modules/M12-devsecops-cicd-repositorios.md#dso-006--secret-scanning-com-push-protection-e-varredura-de-histórico) | Secret scanning com push protection e varredura de histórico | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-007](../modules/M12-devsecops-cicd-repositorios.md#dso-007--pipeline-como-código-revisado-e-controle-de-fluxo-do-cicd) | Pipeline como código revisado e controle de fluxo do CI/CD | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-008](../modules/M12-devsecops-cicd-repositorios.md#dso-008--defesa-contra-poisoned-pipeline-execution-forks-e-pull_request_target) | Defesa contra poisoned pipeline execution: forks e pull_request_target | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-011](../modules/M12-devsecops-cicd-repositorios.md#dso-011--ações-plugins-e-imagens-de-job-de-terceiros-fixados-por-identificador-imutável) | Ações, plugins e imagens de job de terceiros fixados por identificador imutável | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-016](../modules/M12-devsecops-cicd-repositorios.md#dso-016--testes-de-segurança-no-pipeline-com-limiares-de-bloqueio) | Testes de segurança no pipeline com limiares de bloqueio | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-020](../modules/M12-devsecops-cicd-repositorios.md#dso-020--resposta-a-segredo-vazado-em-repositório-e-revogação-de-tokens-de-ci-com-autorização) | Resposta a segredo vazado em repositório e revogação de tokens de CI com autorização | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-C01](../modules/M12-devsecops-cicd-repositorios.md#dso-c01--commits-e-tags-assinados) | Commits e tags assinados | COND. | P2, P3 |  |  |  |
| [DSO-C02](../modules/M12-devsecops-cicd-repositorios.md#dso-c02--assistentes-de-código-por-ia-no-ide-e-no-ci) | Assistentes de código por IA no IDE e no CI | COND. | P1, P2, P3 |  |  |  |

## M13 — SCM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SCM-001](../modules/M13-cadeia-suprimentos-dependencias.md#scm-001--avaliação-de-uma-dependência-antes-de-adicioná-la) | Avaliação de uma dependência antes de adicioná-la | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-003](../modules/M13-cadeia-suprimentos-dependencias.md#scm-003--sca-contínuo-no-pr-no-build-e-em-agendamento) | SCA contínuo no PR, no build e em agendamento | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-004](../modules/M13-cadeia-suprimentos-dependencias.md#scm-004--lockfiles-com-hashes-e-instalação-estrita) | Lockfiles com hashes e instalação estrita | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-005](../modules/M13-cadeia-suprimentos-dependencias.md#scm-005--versões-fixadas-e-sem-referências-flutuantes) | Versões fixadas e sem referências flutuantes | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-007](../modules/M13-cadeia-suprimentos-dependencias.md#scm-007--validação-de-nome-existência-reputação-e-idade-de-pacotes-typosquatting-e-slopsquatting) | Validação de nome, existência, reputação e idade de pacotes (typosquatting e slopsquatting) | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-009](../modules/M13-cadeia-suprimentos-dependencias.md#scm-009--detecção-de-pacotes-maliciosos-e-resposta) | Detecção de pacotes maliciosos e resposta | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-010](../modules/M13-cadeia-suprimentos-dependencias.md#scm-010--política-de-atualização-de-dependências-com-revisão) | Política de atualização de dependências com revisão | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-012](../modules/M13-cadeia-suprimentos-dependencias.md#scm-012--vendoring-e-código-de-terceiros-copiado) | Vendoring e código de terceiros copiado | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-C02](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c02--período-de-espera-para-novas-versões) | Período de espera para novas versões | COND. | P2, P3 |  |  |  |

## M14 — DET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DET-003](../modules/M14-logging-deteccao-resposta.md#det-003--logs-sem-segredos-e-com-dados-pessoais-minimizados) | Logs sem segredos e com dados pessoais minimizados | OBRIG. | P1, P2, P3 |  |  |  |

## M18 — AIS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [AIS-003](../modules/M18-ia-llm-agentes.md#ais-003--conteúdo-no-contexto-tratado-como-dado-não-confiável-injeção-direta-e-indireta) | Conteúdo no contexto tratado como dado não confiável (injeção direta e indireta) | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-004](../modules/M18-ia-llm-agentes.md#ais-004--saída-do-modelo-tratada-como-entrada-não-confiável) | Saída do modelo tratada como entrada não confiável | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-006](../modules/M18-ia-llm-agentes.md#ais-006--permissões-mínimas-por-ferramenta) | Permissões mínimas por ferramenta | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-007](../modules/M18-ia-llm-agentes.md#ais-007--aprovação-humana-para-ações-consequentes) | Aprovação humana para ações consequentes | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-009](../modules/M18-ia-llm-agentes.md#ais-009--sandbox-para-execução-de-código-e-ferramentas-arriscadas) | Sandbox para execução de código e ferramentas arriscadas | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-010](../modules/M18-ia-llm-agentes.md#ais-010--segredos-nunca-em-prompts-system-prompt-não-é-segredo-nem-controle) | Segredos nunca em prompts; system prompt não é segredo nem controle | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-013](../modules/M18-ia-llm-agentes.md#ais-013--rag-com-autorização-por-documento-aplicada-na-recuperação) | RAG com autorização por documento aplicada na recuperação | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-020](../modules/M18-ia-llm-agentes.md#ais-020--limites-de-consumo-e-proteção-contra-denial-of-wallet) | Limites de consumo e proteção contra *denial of wallet* | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-022](../modules/M18-ia-llm-agentes.md#ais-022--avaliação-evals-de-regressão-e-red-teaming-de-ia-autorizado) | Avaliação, *evals* de regressão e *red teaming* de IA autorizado | OBRIG. | P2, P3 |  |  |  |
| [AIS-025](../modules/M18-ia-llm-agentes.md#ais-025--código-gerado-por-ia-e-agentes-de-codificação) | Código gerado por IA e agentes de codificação | OBRIG. | P1, P2, P3 |  |  |  |

## M20 — TST

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TST-005](../modules/M20-testes-validacao-auditoria.md#tst-005--sast-em-todas-as-alterações-de-código-com-cobertura-declarada) | SAST em todas as alterações de código com cobertura declarada | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-006](../modules/M20-testes-validacao-auditoria.md#tst-006--varreduras-de-dependências-segredos-iac-e-containers-execução-e-cobertura) | Varreduras de dependências, segredos, IaC e containers: execução e cobertura | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-008](../modules/M20-testes-validacao-auditoria.md#tst-008--matriz-de-autorização-papel--endpoint--objeto-e-testes-negativos) | Matriz de autorização (papel × endpoint × objeto) e testes negativos | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-010](../modules/M20-testes-validacao-auditoria.md#tst-010--evidência-de-configuração-e-qualidade-das-ferramentas-de-teste) | Evidência de configuração e qualidade das ferramentas de teste | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-011](../modules/M20-testes-validacao-auditoria.md#tst-011--triagem-de-falsos-positivos-e-supressões-com-justificativa-e-expiração) | Triagem de falsos positivos e supressões com justificativa e expiração | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-015](../modules/M20-testes-validacao-auditoria.md#tst-015--verificação-de-correções-reteste-e-testes-de-regressão-de-segurança) | Verificação de correções, reteste e testes de regressão de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-C06](../modules/M20-testes-validacao-auditoria.md#tst-c06--revisão-manual-de-código-dos-componentes-críticos) | Revisão manual de código dos componentes críticos | COND. | P2, P3 |  |  |  |
