# Checklist do gate G5 — Testes pré-release

> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos. Não edite manualmente: altere o módulo e gere de novo.

Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` ([core/evidencias-estados.md](../core/evidencias-estados.md)).

Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e `Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.

## M01 — GOV

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [GOV-007](../modules/M01-governanca-risco-politicas.md#gov-007--processo-periódico-de-gestão-de-riscos-com-registro-t04) | Processo periódico de gestão de riscos com registro T04 | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-008](../modules/M01-governanca-risco-politicas.md#gov-008--aceite-de-risco-e-exceções-com-autoridade-e-prazo) | Aceite de risco e exceções com autoridade e prazo | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-014](../modules/M01-governanca-risco-politicas.md#gov-014--política-de-divulgação-de-vulnerabilidades-vdp-e-securitytxt) | Política de divulgação de vulnerabilidades (VDP) e security.txt | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-015](../modules/M01-governanca-risco-politicas.md#gov-015--ligação-com-auditoria-e-acompanhamento-de-achados) | Ligação com auditoria e acompanhamento de achados | OBRIG. | P2, P3 |  |  |  |
| [GOV-C06](../modules/M01-governanca-risco-politicas.md#gov-c06--programa-de-recompensa-por-vulnerabilidades) | Programa de recompensa por vulnerabilidades | COND. | P3 |  |  |  |

## M02 — TMA

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TMA-006](../modules/M02-modelagem-ameacas-arquitetura.md#tma-006--zero-trust-aplicado-ao-desenho-nenhuma-confiança-por-localização-de-rede) | Zero Trust aplicado ao desenho: nenhuma confiança por localização de rede | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-008](../modules/M02-modelagem-ameacas-arquitetura.md#tma-008--falha-segura-fail-secure-definida-e-testada-nos-pontos-de-decisão) | Falha segura (*fail secure*) definida e testada nos pontos de decisão | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-013](../modules/M02-modelagem-ameacas-arquitetura.md#tma-013--isolamento-multi-tenant-projetado-e-verificável) | Isolamento multi-tenant projetado e verificável | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-016](../modules/M02-modelagem-ameacas-arquitetura.md#tma-016--estado-honesto-das-mitigações-e-verificação-por-ameaça) | Estado honesto das mitigações e verificação por ameaça | OBRIG. | P1, P2, P3 |  |  |  |

## M03 — IAM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [IAM-002](../modules/M03-identidade-autenticacao-autorizacao.md#iam-002--política-de-senhas-conforme-nist-sp-800-63-4) | Política de senhas conforme NIST SP 800-63-4 | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-003](../modules/M03-identidade-autenticacao-autorizacao.md#iam-003--armazenamento-seguro-de-senhas) | Armazenamento seguro de senhas | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-004](../modules/M03-identidade-autenticacao-autorizacao.md#iam-004--mfa-resistente-a-phishing-para-administradores) | MFA resistente a phishing para administradores | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-005](../modules/M03-identidade-autenticacao-autorizacao.md#iam-005--mfa-para-usuários-e-restrição-de-métodos-fracos) | MFA para usuários e restrição de métodos fracos | OBRIG. | P1, P2, P3 |  |  |  |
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
| [IAM-020](../modules/M03-identidade-autenticacao-autorizacao.md#iam-020--pré-condição-de-emergência-antes-de-impor-mfa-e-mudanças-no-idp) | Pré-condição de emergência antes de impor MFA e mudanças no IdP | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-C01](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c01--tokens-vinculados-ao-remetente-dpop-ou-mtls) | Tokens vinculados ao remetente (DPoP ou mTLS) | COND. | P3 |  |  |  |
| [IAM-C02](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c02--política-de-autorização-como-código-opa-cedar-ou-equivalente) | Política de autorização como código (OPA, Cedar ou equivalente) | COND. | P2, P3 |  |  |  |
| [IAM-C03](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c03--acesso-condicional-e-confiança-de-dispositivo) | Acesso condicional e confiança de dispositivo | COND. | P2, P3 |  |  |  |
| [IAM-C04](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c04--autenticação-adaptativa-baseada-em-risco) | Autenticação adaptativa baseada em risco | COND. | P2, P3 |  |  |  |
| [IAM-C06](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c06--passkeys-como-método-principal-para-clientes-ciam) | Passkeys como método principal para clientes (CIAM) | COND. | P2, P3 |  |  |  |

## M04 — PAM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PAM-016](../modules/M04-pam-sod-insider-risk.md#pam-016--ferramentas-de-suporte-impersonação-e-acesso-administrativo-a-dados-de-clientes) | Ferramentas de suporte, impersonação e acesso administrativo a dados de clientes | OBRIG. | P1, P2, P3 |  |  |  |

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
| [API-003](../modules/M06-apis-integracoes.md#api-003--validação-de-tokens-no-servidor-de-recursos) | Validação de tokens no servidor de recursos | OBRIG. | P1, P2, P3 |  |  |  |
| [API-004](../modules/M06-apis-integracoes.md#api-004--autenticação-obrigatória-por-padrão-e-chaves-de-api-como-fator-único-proibidas-em-operações-sensíveis) | Autenticação obrigatória por padrão e chaves de API como fator único proibidas em operações sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [API-005](../modules/M06-apis-integracoes.md#api-005--autorização-por-objeto-com-contexto-de-tenant-em-cada-handler) | Autorização por objeto com contexto de tenant em cada handler | OBRIG. | P1, P2, P3 |  |  |  |
| [API-006](../modules/M06-apis-integracoes.md#api-006--autorização-por-função-em-cada-operação) | Autorização por função em cada operação | OBRIG. | P1, P2, P3 |  |  |  |
| [API-007](../modules/M06-apis-integracoes.md#api-007--dtos-de-resposta-e-prevenção-de-exposição-excessiva) | DTOs de resposta e prevenção de exposição excessiva | OBRIG. | P1, P2, P3 |  |  |  |
| [API-008](../modules/M06-apis-integracoes.md#api-008--prevenção-de-mass-assignment-e-autorização-por-propriedade-na-escrita) | Prevenção de mass assignment e autorização por propriedade na escrita | OBRIG. | P1, P2, P3 |  |  |  |
| [API-009](../modules/M06-apis-integracoes.md#api-009--validação-de-esquema-de-requisição-no-servidor) | Validação de esquema de requisição no servidor | OBRIG. | P1, P2, P3 |  |  |  |
| [API-010](../modules/M06-apis-integracoes.md#api-010--validação-de-resposta-e-erros-sem-vazamento) | Validação de resposta e erros sem vazamento | OBRIG. | P1, P2, P3 |  |  |  |
| [API-011](../modules/M06-apis-integracoes.md#api-011--rate-limiting-e-quotas-por-identidade) | Rate limiting e quotas por identidade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-012](../modules/M06-apis-integracoes.md#api-012--limites-de-payload-paginação-timeouts-e-complexidade) | Limites de payload, paginação, timeouts e complexidade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-013](../modules/M06-apis-integracoes.md#api-013--proteção-de-fluxos-sensíveis-de-negócio-contra-automação) | Proteção de fluxos sensíveis de negócio contra automação | OBRIG. | P2, P3 |  |  |  |
| [API-014](../modules/M06-apis-integracoes.md#api-014--proteção-contra-ssrf-em-funcionalidades-que-buscam-urls) | Proteção contra SSRF em funcionalidades que buscam URLs | OBRIG. | P1, P2, P3 |  |  |  |
| [API-015](../modules/M06-apis-integracoes.md#api-015--cors-restritivo-e-configuração-segura-do-ponto-de-acesso) | CORS restritivo e configuração segura do ponto de acesso | OBRIG. | P1, P2, P3 |  |  |  |
| [API-016](../modules/M06-apis-integracoes.md#api-016--gateway-ou-camada-equivalente-como-ponto-de-aplicação-sem-acesso-direto-ao-backend) | Gateway ou camada equivalente como ponto de aplicação, sem acesso direto ao backend | OBRIG. | P2, P3 |  |  |  |
| [API-017](../modules/M06-apis-integracoes.md#api-017--autenticação-serviço-a-serviço-e-identidade-de-workload) | Autenticação serviço-a-serviço e identidade de workload | OBRIG. | P1, P2, P3 |  |  |  |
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
| [DAT-003](../modules/M07-dados-criptografia-chaves-segredos.md#dat-003--criptografia-em-trânsito-para-todo-dado-não-público) | Criptografia em trânsito para todo dado não público | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-008](../modules/M07-dados-criptografia-chaves-segredos.md#dat-008--ciclo-de-vida-de-chaves-rotação-revogação-backup-e-destruição) | Ciclo de vida de chaves: rotação, revogação, backup e destruição | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-009](../modules/M07-dados-criptografia-chaves-segredos.md#dat-009--separação-de-funções-e-registro-de-uso-de-chaves) | Separação de funções e registro de uso de chaves | OBRIG. | P2, P3 |  |  |  |
| [DAT-012](../modules/M07-dados-criptografia-chaves-segredos.md#dat-012--segredos-de-curta-duração-menor-privilégio-e-rotação) | Segredos de curta duração, menor privilégio e rotação | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-014](../modules/M07-dados-criptografia-chaves-segredos.md#dat-014--tokenização-mascaramento-e-pseudonimização-por-finalidade) | Tokenização, mascaramento e pseudonimização por finalidade | OBRIG. | P2, P3 |  |  |  |
| [DAT-015](../modules/M07-dados-criptografia-chaves-segredos.md#dat-015--dados-mascarados-ou-sintéticos-fora-de-produção) | Dados mascarados ou sintéticos fora de produção | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-016](../modules/M07-dados-criptografia-chaves-segredos.md#dat-016--integridade-de-dados-críticos) | Integridade de dados críticos | OBRIG. | P2, P3 |  |  |  |
| [DAT-017](../modules/M07-dados-criptografia-chaves-segredos.md#dat-017--retenção-técnica-exclusão-segura-e-crypto-shredding) | Retenção técnica, exclusão segura e *crypto-shredding* | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-C04](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c04--dlp-controle-de-saída-de-dados-e-monitoramento-de-exfiltração) | DLP, controle de saída de dados e monitoramento de exfiltração | COND. | P2, P3 |  |  |  |
| [DAT-C05](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c05--criptografia-em-nível-de-campo-ou-no-cliente-e2ee-para-dados-de-maior-risco) | Criptografia em nível de campo ou no cliente (E2EE) para dados de maior risco | COND. | P2, P3 |  |  |  |

## M08 — DBS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DBS-002](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-002--autenticação-forte-sem-credenciais-padrão-nem-acesso-anônimo) | Autenticação forte, sem credenciais padrão nem acesso anônimo | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-003](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-003--menor-privilégio-aplicação-distinta-de-donoddl-e-réplicas-read-only) | Menor privilégio: aplicação distinta de dono/DDL e réplicas read-only | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-004](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-004--tls-entre-clientes-e-serviços-de-dados) | TLS entre clientes e serviços de dados | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-006](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-006--auditoria-de-operações-privilegiadas-e-de-acesso-a-dados-sensíveis) | Auditoria de operações privilegiadas e de acesso a dados sensíveis | OBRIG. | P2, P3 |  |  |  |
| [DBS-008](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-008--isolamento-multi-tenant-imposto-na-camada-de-armazenamento) | Isolamento multi-tenant imposto na camada de armazenamento | OBRIG. | P2, P3 |  |  |  |
| [DBS-009](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-009--baas-regras-do-firebase-rls-do-supabase-e-chaves-anônima-vs-de-serviço) | BaaS: regras do Firebase, RLS do Supabase e chaves anônima vs. de serviço | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-010](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-010--caches-redis-e-memcached) | Caches: Redis e Memcached | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-011](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-011--filas-e-streams-autenticação-tls-e-acls) | Filas e streams: autenticação, TLS e ACLs | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-012](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-012--validação-de-mensagens-mensagens-envenenadas-dlq-e-replay) | Validação de mensagens, mensagens envenenadas, DLQ e replay | OBRIG. | P2, P3 |  |  |  |
| [DBS-014](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-014--object-storage-urls-pré-assinadas-cors-logs-versionamento-e-retenção) | Object storage: URLs pré-assinadas, CORS, logs, versionamento e retenção | OBRIG. | P2, P3 |  |  |  |
| [DBS-016](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-016--motores-de-busca-e-bancos-vetoriais-sem-exposição-e-com-autenticação) | Motores de busca e bancos vetoriais sem exposição e com autenticação | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-017](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-017--data-lakes-e-warehouses-controle-por-linhacoluna-e-mascaramento) | Data lakes e warehouses: controle por linha/coluna e mascaramento | OBRIG. | P2, P3 |  |  |  |
| [DBS-C01](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c01--integridade-e-autenticidade-de-mensagens) | Integridade e autenticidade de mensagens | COND. | P2, P3 |  |  |  |
| [DBS-C02](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c02--monitoramento-de-atividade-de-banco-dam-e-mascaramento-dinâmico) | Monitoramento de atividade de banco (DAM) e mascaramento dinâmico | COND. | P3 |  |  |  |
| [DBS-C03](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c03--imutabilidade-e-object-lock-para-dados-e-logs-críticos) | Imutabilidade e *object lock* para dados e logs críticos | COND. | P2, P3 |  |  |  |
| [DBS-C05](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c05--isolamento-forte-por-tenant-banco-conta-ou-chave-dedicada) | Isolamento forte por *tenant* (banco, conta ou chave dedicada) | COND. | P3 |  |  |  |

## M10 — NET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [NET-004](../modules/M10-redes-dns-tls-segmentacao.md#net-004--controle-leste-oeste-e-microssegmentação) | Controle leste-oeste e microssegmentação | OBRIG. | P2, P3 |  |  |  |
| [NET-006](../modules/M10-redes-dns-tls-segmentacao.md#net-006--egress-restrito-para-servidores) | *Egress* restrito para servidores | OBRIG. | P2, P3 |  |  |  |
| [NET-009](../modules/M10-redes-dns-tls-segmentacao.md#net-009--waf-em-aplicações-web-expostas-sem-substituir-correção) | WAF em aplicações web expostas, sem substituir correção | OBRIG. | P2, P3 |  |  |  |
| [NET-013](../modules/M10-redes-dns-tls-segmentacao.md#net-013--dns-protetivo-interno-e-proteção-do-resolvedor) | DNS protetivo interno e proteção do resolvedor | OBRIG. | P2, P3 |  |  |  |
| [NET-016](../modules/M10-redes-dns-tls-segmentacao.md#net-016--tls-moderno-12-apenas-suítes-fortes-e-validação-de-certificado) | TLS moderno: 1.2+ apenas, suítes fortes e validação de certificado | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-020](../modules/M10-redes-dns-tls-segmentacao.md#net-020--gestão-da-superfície-de-ataque-externa) | Gestão da superfície de ataque externa | OBRIG. | P2, P3 |  |  |  |
| [NET-021](../modules/M10-redes-dns-tls-segmentacao.md#net-021--telemetria-de-rede-para-detecção) | Telemetria de rede para detecção | OBRIG. | P2, P3 |  |  |  |
| [NET-022](../modules/M10-redes-dns-tls-segmentacao.md#net-022--hsts-em-endpoints-web-servidos-por-https) | HSTS em endpoints web servidos por HTTPS | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-C01](../modules/M10-redes-dns-tls-segmentacao.md#net-c01--includesubdomains-e-preload-de-hsts) | `includeSubDomains` e *preload* de HSTS | COND. | P1, P2, P3 |  |  |  |
| [NET-C06](../modules/M10-redes-dns-tls-segmentacao.md#net-c06--idsips-em-pontos-de-passagem) | IDS/IPS em pontos de passagem | COND. | P3 |  |  |  |

## M12 — DSO

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DSO-016](../modules/M12-devsecops-cicd-repositorios.md#dso-016--testes-de-segurança-no-pipeline-com-limiares-de-bloqueio) | Testes de segurança no pipeline com limiares de bloqueio | OBRIG. | P1, P2, P3 |  |  |  |

## M13 — SCM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SCM-017](../modules/M13-cadeia-suprimentos-dependencias.md#scm-017--prazos-de-correção-para-vulnerabilidades-em-dependências) | Prazos de correção para vulnerabilidades em dependências | OBRIG. | P1, P2, P3 |  |  |  |

## M14 — DET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DET-001](../modules/M14-logging-deteccao-resposta.md#det-001--catálogo-mínimo-de-eventos-de-segurança) | Catálogo mínimo de eventos de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-002](../modules/M14-logging-deteccao-resposta.md#det-002--campos-obrigatórios-e-formato-estruturado) | Campos obrigatórios e formato estruturado | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-003](../modules/M14-logging-deteccao-resposta.md#det-003--logs-sem-segredos-e-com-dados-pessoais-minimizados) | Logs sem segredos e com dados pessoais minimizados | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-005](../modules/M14-logging-deteccao-resposta.md#det-005--integridade-e-imutabilidade-dos-logs) | Integridade e imutabilidade dos logs | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-008](../modules/M14-logging-deteccao-resposta.md#det-008--centralização-de-logs-e-siem) | Centralização de logs e SIEM | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-009](../modules/M14-logging-deteccao-resposta.md#det-009--monitoramento-da-saúde-das-fontes-de-log) | Monitoramento da saúde das fontes de log | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-010](../modules/M14-logging-deteccao-resposta.md#det-010--cobertura-de-detecção-para-cloud-e-endpoint) | Cobertura de detecção para cloud e endpoint | OBRIG. | P2, P3 |  |  |  |
| [DET-011](../modules/M14-logging-deteccao-resposta.md#det-011--engenharia-de-detecção-como-código-mapeada-ao-attck) | Engenharia de detecção como código mapeada ao ATT&CK | OBRIG. | P2, P3 |  |  |  |
| [DET-012](../modules/M14-logging-deteccao-resposta.md#det-012--casos-de-uso-mínimos-de-detecção) | Casos de uso mínimos de detecção | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-013](../modules/M14-logging-deteccao-resposta.md#det-013--testes-de-detecção-e-validação-contínua) | Testes de detecção e validação contínua | OBRIG. | P2, P3 |  |  |  |
| [DET-C06](../modules/M14-logging-deteccao-resposta.md#det-c06--telemetria-e-detecção-para-agentes-de-ia) | Telemetria e detecção para agentes de IA | COND. | P2, P3 |  |  |  |

## M15 — RES

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [RES-002](../modules/M15-backup-continuidade-resiliencia.md#res-002--metas-de-rtorpo-traduzidas-em-arquitetura-e-frequência-de-backup) | Metas de RTO/RPO traduzidas em arquitetura e frequência de backup | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-004](../modules/M15-backup-continuidade-resiliencia.md#res-004--estratégia-3-2-1-1-0) | Estratégia 3-2-1-1-0 | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-005](../modules/M15-backup-continuidade-resiliencia.md#res-005--criptografia-de-backups-e-separação-de-chaves) | Criptografia de backups e separação de chaves | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-006](../modules/M15-backup-continuidade-resiliencia.md#res-006--isolamento-do-acesso-aos-backups) | Isolamento do acesso aos backups | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-007](../modules/M15-backup-continuidade-resiliencia.md#res-007--monitoramento-de-jobs-de-backup) | Monitoramento de jobs de backup | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-008](../modules/M15-backup-continuidade-resiliencia.md#res-008--testes-periódicos-de-restauração) | Testes periódicos de restauração | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-009](../modules/M15-backup-continuidade-resiliencia.md#res-009--restauração-completa-de-sistemas-críticos-e-rto-real) | Restauração completa de sistemas críticos e RTO real | OBRIG. | P2, P3 |  |  |  |
| [RES-010](../modules/M15-backup-continuidade-resiliencia.md#res-010--validação-da-recuperação-integridade-e-varredura) | Validação da recuperação (integridade e varredura) | OBRIG. | P2, P3 |  |  |  |
| [RES-011](../modules/M15-backup-continuidade-resiliencia.md#res-011--resiliência-a-ransomware-e-recuperação-em-ambiente-limpo) | Resiliência a ransomware e recuperação em ambiente limpo | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-013](../modules/M15-backup-continuidade-resiliencia.md#res-013--failover-de-região-ou-site) | Failover de região ou site | OBRIG. | P3 |  |  |  |
| [RES-014](../modules/M15-backup-continuidade-resiliencia.md#res-014--alta-disponibilidade-sem-ponto-único-de-falha) | Alta disponibilidade sem ponto único de falha | OBRIG. | P2, P3 |  |  |  |
| [RES-C01](../modules/M15-backup-continuidade-resiliencia.md#res-c01--chaos-engineering-e-injeção-de-falhas) | Chaos engineering e injeção de falhas | COND. | P3 |  |  |  |
| [RES-C04](../modules/M15-backup-continuidade-resiliencia.md#res-c04--replicação-contínua-e-recuperação-por-ponto-no-tempo) | Replicação contínua e recuperação por ponto no tempo | COND. | P2, P3 |  |  |  |

## M16 — PRV

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PRV-001](../modules/M16-privacidade-protecao-dados.md#prv-001--privacidade-por-concepção-e-por-padrão-com-linddun) | Privacidade por concepção e por padrão com LINDDUN | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-003](../modules/M16-privacidade-protecao-dados.md#prv-003--necessidade-e-minimização-de-dados) | Necessidade e minimização de dados | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-004](../modules/M16-privacidade-protecao-dados.md#prv-004--transparência-aviso-de-privacidade) | Transparência: aviso de privacidade | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-006](../modules/M16-privacidade-protecao-dados.md#prv-006--ripddpia-gatilhos-e-conteúdo-mínimo) | RIPD/DPIA: gatilhos e conteúdo mínimo | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-007](../modules/M16-privacidade-protecao-dados.md#prv-007--processo-de-atendimento-a-direitos-dos-titulares) | Processo de atendimento a direitos dos titulares | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-008](../modules/M16-privacidade-protecao-dados.md#prv-008--execução-técnica-dos-direitos-localizar-exportar-corrigir-e-excluir) | Execução técnica dos direitos: localizar, exportar, corrigir e excluir | OBRIG. | P2, P3 |  |  |  |
| [PRV-009](../modules/M16-privacidade-protecao-dados.md#prv-009--consentimento-granular-informado-e-revogável) | Consentimento granular, informado e revogável | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-010](../modules/M16-privacidade-protecao-dados.md#prv-010--cookies-e-rastreadores) | Cookies e rastreadores | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-011](../modules/M16-privacidade-protecao-dados.md#prv-011--retenção-e-eliminação-de-dados-pessoais) | Retenção e eliminação de dados pessoais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-012](../modules/M16-privacidade-protecao-dados.md#prv-012--anonimização-e-pseudonimização-decisão-e-risco-de-reidentificação) | Anonimização e pseudonimização: decisão e risco de reidentificação | OBRIG. | P2, P3 |  |  |  |
| [PRV-017](../modules/M16-privacidade-protecao-dados.md#prv-017--dados-de-crianças-e-adolescentes) | Dados de crianças e adolescentes | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-018](../modules/M16-privacidade-protecao-dados.md#prv-018--dados-pessoais-sensíveis-e-categorias-especiais) | Dados pessoais sensíveis e categorias especiais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-019](../modules/M16-privacidade-protecao-dados.md#prv-019--privacidade-em-logs-telemetria-e-analytics) | Privacidade em logs, telemetria e analytics | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-020](../modules/M16-privacidade-protecao-dados.md#prv-020--dados-pessoais-em-ambientes-de-teste-e-desenvolvimento) | Dados pessoais em ambientes de teste e desenvolvimento | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-021](../modules/M16-privacidade-protecao-dados.md#prv-021--privacidade-em-ia-base-legal-minimização-e-uso-de-dados-para-treinamento) | Privacidade em IA: base legal, minimização e uso de dados para treinamento | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-C01](../modules/M16-privacidade-protecao-dados.md#prv-c01--linddun-aprofundado-para-sistemas-de-alto-risco) | LINDDUN aprofundado para sistemas de alto risco | COND. | P2, P3 |  |  |  |
| [PRV-C02](../modules/M16-privacidade-protecao-dados.md#prv-c02--plataforma-de-gestão-de-consentimento-e-preferências) | Plataforma de gestão de consentimento e preferências | COND. | P2, P3 |  |  |  |

## M17 — TPR

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TPR-018](../modules/M17-terceiros-fornecedores.md#tpr-018--nenhum-teste-em-ativo-de-fornecedor-sem-autorização-dele) | Nenhum teste em ativo de fornecedor sem autorização dele | OBRIG. | P1, P2, P3 |  |  |  |

## M18 — AIS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [AIS-001](../modules/M18-ia-llm-agentes.md#ais-001--inventário-de-ativos-de-ia) | Inventário de ativos de IA | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-002](../modules/M18-ia-llm-agentes.md#ais-002--modelagem-de-ameaças-de-ia) | Modelagem de ameaças de IA | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-003](../modules/M18-ia-llm-agentes.md#ais-003--conteúdo-no-contexto-tratado-como-dado-não-confiável-injeção-direta-e-indireta) | Conteúdo no contexto tratado como dado não confiável (injeção direta e indireta) | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-004](../modules/M18-ia-llm-agentes.md#ais-004--saída-do-modelo-tratada-como-entrada-não-confiável) | Saída do modelo tratada como entrada não confiável | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-005](../modules/M18-ia-llm-agentes.md#ais-005--guardrails-em-camadas-nunca-controle-único) | *Guardrails* em camadas, nunca controle único | OBRIG. | P2, P3 |  |  |  |
| [AIS-006](../modules/M18-ia-llm-agentes.md#ais-006--permissões-mínimas-por-ferramenta) | Permissões mínimas por ferramenta | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-007](../modules/M18-ia-llm-agentes.md#ais-007--aprovação-humana-para-ações-consequentes) | Aprovação humana para ações consequentes | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-008](../modules/M18-ia-llm-agentes.md#ais-008--delegação-entre-agentes-sem-escalonamento-confused-deputy) | Delegação entre agentes sem escalonamento (*confused deputy*) | OBRIG. | P2, P3 |  |  |  |
| [AIS-009](../modules/M18-ia-llm-agentes.md#ais-009--sandbox-para-execução-de-código-e-ferramentas-arriscadas) | Sandbox para execução de código e ferramentas arriscadas | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-010](../modules/M18-ia-llm-agentes.md#ais-010--segredos-nunca-em-prompts-system-prompt-não-é-segredo-nem-controle) | Segredos nunca em prompts; system prompt não é segredo nem controle | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-011](../modules/M18-ia-llm-agentes.md#ais-011--dados-sensíveis-em-prompts-logs-e-provedores) | Dados sensíveis em prompts, logs e provedores | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-012](../modules/M18-ia-llm-agentes.md#ais-012--sem-treinamento-ou-ajuste-com-dados-de-clientes-sem-base-legal) | Sem treinamento ou ajuste com dados de clientes sem base legal | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-013](../modules/M18-ia-llm-agentes.md#ais-013--rag-com-autorização-por-documento-aplicada-na-recuperação) | RAG com autorização por documento aplicada na recuperação | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-014](../modules/M18-ia-llm-agentes.md#ais-014--isolamento-multi-tenant-e-integridade-de-índices-memórias-e-dados-de-ajuste) | Isolamento multi-tenant e integridade de índices, memórias e dados de ajuste | OBRIG. | P2, P3 |  |  |  |
| [AIS-015](../modules/M18-ia-llm-agentes.md#ais-015--cadeia-de-suprimentos-de-modelos-proveniência-formato-seguro-e-versões-fixadas) | Cadeia de suprimentos de modelos: proveniência, formato seguro e versões fixadas | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-016](../modules/M18-ia-llm-agentes.md#ais-016--servidores-mcp-e-plugins-confiança-autenticação-versões-e-consentimento) | Servidores MCP e *plugins*: confiança, autenticação, versões e consentimento | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-017](../modules/M18-ia-llm-agentes.md#ais-017--identidade-distinta-e-credenciais-de-curta-duração-para-agentes) | Identidade distinta e credenciais de curta duração para agentes | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-018](../modules/M18-ia-llm-agentes.md#ais-018--trilha-de-auditoria-de-agentes-com-proteção-de-privacidade) | Trilha de auditoria de agentes com proteção de privacidade | OBRIG. | P2, P3 |  |  |  |
| [AIS-019](../modules/M18-ia-llm-agentes.md#ais-019--memória-persistente-protegida-contra-envenenamento) | Memória persistente protegida contra envenenamento | OBRIG. | P2, P3 |  |  |  |
| [AIS-020](../modules/M18-ia-llm-agentes.md#ais-020--limites-de-consumo-e-proteção-contra-denial-of-wallet) | Limites de consumo e proteção contra *denial of wallet* | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-021](../modules/M18-ia-llm-agentes.md#ais-021--revisão-humana-em-decisões-críticas-e-tratamento-de-desinformação) | Revisão humana em decisões críticas e tratamento de desinformação | OBRIG. | P2, P3 |  |  |  |
| [AIS-022](../modules/M18-ia-llm-agentes.md#ais-022--avaliação-evals-de-regressão-e-red-teaming-de-ia-autorizado) | Avaliação, *evals* de regressão e *red teaming* de IA autorizado | OBRIG. | P2, P3 |  |  |  |
| [AIS-025](../modules/M18-ia-llm-agentes.md#ais-025--código-gerado-por-ia-e-agentes-de-codificação) | Código gerado por IA e agentes de codificação | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-C01](../modules/M18-ia-llm-agentes.md#ais-c01--entradas-multimodais-imagem-áudio-documentos) | Entradas multimodais (imagem, áudio, documentos) | COND. | P2, P3 |  |  |  |
| [AIS-C02](../modules/M18-ia-llm-agentes.md#ais-c02--treino-ajuste-fino-ou-modelos-próprios) | Treino, ajuste fino ou modelos próprios | COND. | P2, P3 |  |  |  |
| [AIS-C03](../modules/M18-ia-llm-agentes.md#ais-c03--modelos-hospedados-localmente-self-hosted-inference) | Modelos hospedados localmente (*self-hosted inference*) | COND. | P2, P3 |  |  |  |
| [AIS-C05](../modules/M18-ia-llm-agentes.md#ais-c05--agentes-de-uso-de-computador-e-navegação-autônoma) | Agentes de uso de computador e navegação autônoma | COND. | P2, P3 |  |  |  |
| [AIS-C06](../modules/M18-ia-llm-agentes.md#ais-c06--retenção-zero-e-residência-de-dados-no-provedor) | Retenção zero e residência de dados no provedor | COND. | P2, P3 |  |  |  |
| [AIS-C07](../modules/M18-ia-llm-agentes.md#ais-c07--transparência-e-rotulagem-de-conteúdo-gerado-por-ia) | Transparência e rotulagem de conteúdo gerado por IA | COND. | P2, P3 |  |  |  |

## M19 — PHY

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PHY-014](../modules/M19-seguranca-fisica.md#phy-014--testes-físicos-somente-com-t12-aprovação-jurídica-e-predial) | Testes físicos somente com T12, aprovação jurídica e predial | OBRIG. | P1, P2, P3 |  |  |  |

## M20 — TST

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TST-001](../modules/M20-testes-validacao-auditoria.md#tst-001--plano-de-testes-de-segurança-por-perfil-e-declaração-de-cobertura) | Plano de testes de segurança por perfil e declaração de cobertura | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-002](../modules/M20-testes-validacao-auditoria.md#tst-002--autorização-prévia-para-qualquer-teste-ativo-e-proibição-de-alvos-de-terceiros) | Autorização prévia para qualquer teste ativo e proibição de alvos de terceiros | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-003](../modules/M20-testes-validacao-auditoria.md#tst-003--ambiente-de-teste-semelhante-à-produção-e-dados-sem-pessoas-reais) | Ambiente de teste semelhante à produção e dados sem pessoas reais | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-004](../modules/M20-testes-validacao-auditoria.md#tst-004--critérios-de-parada-e-tratamento-de-ocorrências-durante-testes) | Critérios de parada e tratamento de ocorrências durante testes | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-005](../modules/M20-testes-validacao-auditoria.md#tst-005--sast-em-todas-as-alterações-de-código-com-cobertura-declarada) | SAST em todas as alterações de código com cobertura declarada | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-007](../modules/M20-testes-validacao-auditoria.md#tst-007--dast-baseline-passivo-dast-autenticado-e-escopo-de-rotas) | DAST: baseline passivo, DAST autenticado e escopo de rotas | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-008](../modules/M20-testes-validacao-auditoria.md#tst-008--matriz-de-autorização-papel--endpoint--objeto-e-testes-negativos) | Matriz de autorização (papel × endpoint × objeto) e testes negativos | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-009](../modules/M20-testes-validacao-auditoria.md#tst-009--lógica-de-negócio-e-casos-de-abuso-testados) | Lógica de negócio e casos de abuso testados | OBRIG. | P2, P3 |  |  |  |
| [TST-010](../modules/M20-testes-validacao-auditoria.md#tst-010--evidência-de-configuração-e-qualidade-das-ferramentas-de-teste) | Evidência de configuração e qualidade das ferramentas de teste | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-011](../modules/M20-testes-validacao-auditoria.md#tst-011--triagem-de-falsos-positivos-e-supressões-com-justificativa-e-expiração) | Triagem de falsos positivos e supressões com justificativa e expiração | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-012](../modules/M20-testes-validacao-auditoria.md#tst-012--cobertura-explícita-not_tested-e-limites-de-sem-achados) | Cobertura explícita, `NOT_TESTED` e limites de "sem achados" | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-013](../modules/M20-testes-validacao-auditoria.md#tst-013--verificação-por-amostragem-contra-owasp-asvs-50) | Verificação por amostragem contra OWASP ASVS 5.0 | OBRIG. | P2, P3 |  |  |  |
| [TST-014](../modules/M20-testes-validacao-auditoria.md#tst-014--pentest-escopo-via-t12-metodologia-qualidade-e-independência) | Pentest: escopo via T12, metodologia, qualidade e independência | OBRIG. | P2, P3 |  |  |  |
| [TST-015](../modules/M20-testes-validacao-auditoria.md#tst-015--verificação-de-correções-reteste-e-testes-de-regressão-de-segurança) | Verificação de correções, reteste e testes de regressão de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-017](../modules/M20-testes-validacao-auditoria.md#tst-017--gestão-de-evidências-de-teste-t11-hash-retenção-e-redação) | Gestão de evidências de teste: T11, hash, retenção e redação | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-018](../modules/M20-testes-validacao-auditoria.md#tst-018--relatórios-de-teste-e-recomendação-de-gate) | Relatórios de teste e recomendação de gate | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-019](../modules/M20-testes-validacao-auditoria.md#tst-019--auditorias-internas-e-externas-independência-escopo-amostragem-e-limitações) | Auditorias internas e externas: independência, escopo, amostragem e limitações | OBRIG. | P2, P3 |  |  |  |
| [TST-C02](../modules/M20-testes-validacao-auditoria.md#tst-c02--fuzzing-de-parsers-protocolos-e-apis) | Fuzzing de parsers, protocolos e APIs | COND. | P2, P3 |  |  |  |
| [TST-C03](../modules/M20-testes-validacao-auditoria.md#tst-c03--iast-e-instrumentação-em-testes-funcionais) | IAST e instrumentação em testes funcionais | COND. | P2, P3 |  |  |  |
| [TST-C04](../modules/M20-testes-validacao-auditoria.md#tst-c04--testes-de-aplicativos-móveis) | Testes de aplicativos móveis | COND. | P2, P3 |  |  |  |
| [TST-C06](../modules/M20-testes-validacao-auditoria.md#tst-c06--revisão-manual-de-código-dos-componentes-críticos) | Revisão manual de código dos componentes críticos | COND. | P2, P3 |  |  |  |
| [TST-C08](../modules/M20-testes-validacao-auditoria.md#tst-c08--coordenação-de-testes-de-ia-e-testes-físicos) | Coordenação de testes de IA e testes físicos | COND. | P2, P3 |  |  |  |
