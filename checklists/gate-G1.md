# Checklist do gate G1 — Descoberta e arquitetura

> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos. Não edite manualmente: altere o módulo e gere de novo.

Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` ([core/evidencias-estados.md](../core/evidencias-estados.md)).

Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e `Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.

## M01 — GOV

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [GOV-002](../modules/M01-governanca-risco-politicas.md#gov-002--raci-de-segurança-e-donos-de-risco) | RACI de segurança e donos de risco | OBRIG. | P2, P3 |  |  |  |
| [GOV-004](../modules/M01-governanca-risco-politicas.md#gov-004--conjunto-mínimo-de-políticas-por-perfil) | Conjunto mínimo de políticas por perfil | OBRIG. | P2, P3 |  |  |  |
| [GOV-006](../modules/M01-governanca-risco-politicas.md#gov-006--apetite-e-tolerância-a-risco-definidos) | Apetite e tolerância a risco definidos | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-007](../modules/M01-governanca-risco-politicas.md#gov-007--processo-periódico-de-gestão-de-riscos-com-registro-t04) | Processo periódico de gestão de riscos com registro T04 | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-009](../modules/M01-governanca-risco-politicas.md#gov-009--registro-de-obrigações-regulatórias-por-jurisdição-e-setor) | Registro de obrigações regulatórias por jurisdição e setor | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-010](../modules/M01-governanca-risco-politicas.md#gov-010--processo-e-responsabilidade-do-inventário-de-ativos) | Processo e responsabilidade do inventário de ativos | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-011](../modules/M01-governanca-risco-politicas.md#gov-011--programa-de-segurança-com-roadmap-kpis-e-kris) | Programa de segurança com roadmap, KPIs e KRIs | OBRIG. | P2, P3 |  |  |  |
| [GOV-013](../modules/M01-governanca-risco-politicas.md#gov-013--conscientização-e-treinamento-por-função) | Conscientização e treinamento por função | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-C01](../modules/M01-governanca-risco-politicas.md#gov-c01--isms-alinhado-à-isoiec-27001) | ISMS alinhado à ISO/IEC 27001 | COND. | P2, P3 |  |  |  |
| [GOV-C03](../modules/M01-governanca-risco-politicas.md#gov-c03--comitê-de-risco-e-segurança) | Comitê de risco e segurança | COND. | P3 |  |  |  |

## M02 — TMA

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TMA-001](../modules/M02-modelagem-ameacas-arquitetura.md#tma-001--modelo-de-ameaças-registrado-antes-do-gate-de-arquitetura) | Modelo de ameaças registrado antes do gate de arquitetura | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-002](../modules/M02-modelagem-ameacas-arquitetura.md#tma-002--método-de-modelagem-adequado-ao-perfil-e-cobertura-sistemática) | Método de modelagem adequado ao perfil e cobertura sistemática | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-003](../modules/M02-modelagem-ameacas-arquitetura.md#tma-003--dfd-com-fronteiras-de-confiança-e-fluxos-de-dados-classificados) | DFD com fronteiras de confiança e fluxos de dados classificados | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-004](../modules/M02-modelagem-ameacas-arquitetura.md#tma-004--atores-de-ameaça-completos) | Atores de ameaça completos | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-005](../modules/M02-modelagem-ameacas-arquitetura.md#tma-005--inventário-de-ativos-e-pontos-de-entrada-ligados-ao-modelo) | Inventário de ativos e pontos de entrada ligados ao modelo | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-006](../modules/M02-modelagem-ameacas-arquitetura.md#tma-006--zero-trust-aplicado-ao-desenho-nenhuma-confiança-por-localização-de-rede) | Zero Trust aplicado ao desenho: nenhuma confiança por localização de rede | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-007](../modules/M02-modelagem-ameacas-arquitetura.md#tma-007--defesa-em-profundidade-compartimentalização-e-menor-privilégio-no-desenho) | Defesa em profundidade, compartimentalização e menor privilégio no desenho | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-008](../modules/M02-modelagem-ameacas-arquitetura.md#tma-008--falha-segura-fail-secure-definida-e-testada-nos-pontos-de-decisão) | Falha segura (*fail secure*) definida e testada nos pontos de decisão | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-009](../modules/M02-modelagem-ameacas-arquitetura.md#tma-009--seguro-por-padrão-e-redução-de-superfície) | Seguro por padrão e redução de superfície | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-010](../modules/M02-modelagem-ameacas-arquitetura.md#tma-010--separação-de-ambientes-no-desenho) | Separação de ambientes no desenho | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-011](../modules/M02-modelagem-ameacas-arquitetura.md#tma-011--derivação-de-requisitos-e-tratamento-de-cada-ameaça-priorizada) | Derivação de requisitos e tratamento de cada ameaça priorizada | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-013](../modules/M02-modelagem-ameacas-arquitetura.md#tma-013--isolamento-multi-tenant-projetado-e-verificável) | Isolamento multi-tenant projetado e verificável | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-014](../modules/M02-modelagem-ameacas-arquitetura.md#tma-014--reconstruir-a-arquitetura-real-ah-a-partir-de-fontes-técnicas) | Reconstruir a arquitetura real (`AH`) a partir de fontes técnicas | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-015](../modules/M02-modelagem-ameacas-arquitetura.md#tma-015--divergências-entre-arquitetura-documentada-e-real-viram-achados) | Divergências entre arquitetura documentada e real viram achados | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-016](../modules/M02-modelagem-ameacas-arquitetura.md#tma-016--estado-honesto-das-mitigações-e-verificação-por-ameaça) | Estado honesto das mitigações e verificação por ameaça | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-017](../modules/M02-modelagem-ameacas-arquitetura.md#tma-017--risco-residual-registrado-com-dono-e-prazo) | Risco residual registrado com dono e prazo | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-018](../modules/M02-modelagem-ameacas-arquitetura.md#tma-018--revisão-de-arquitetura-e-adrs-de-segurança) | Revisão de arquitetura e ADRs de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-C01](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c01--escolha-e-adr-do-modelo-de-tenancy-silo-pool-bridge) | Escolha e ADR do modelo de tenancy (*silo*, *pool*, *bridge*) | COND. | P2, P3 |  |  |  |
| [TMA-C02](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c02--padrões-seguros-de-borda-gateway-bff-e-token-exchange) | Padrões seguros de borda: *gateway*, BFF e *token exchange* | COND. | P2, P3 |  |  |  |
| [TMA-C03](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c03--atores-e-fronteiras-de-ia-no-modelo-ponteiro-para-m18) | Atores e fronteiras de IA no modelo (ponteiro para M18) | COND. | P1, P2, P3 |  |  |  |
| [TMA-C04](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c04--encaminhar-ameaças-de-privacidade-para-modelagem-linddun-m16) | Encaminhar ameaças de privacidade para modelagem LINDDUN (M16) | COND. | P2, P3 |  |  |  |
| [TMA-C06](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c06--avaliação-de-maturidade-zero-trust-por-pilares) | Avaliação de maturidade Zero Trust por pilares | COND. | P3 |  |  |  |

## M03 — IAM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [IAM-001](../modules/M03-identidade-autenticacao-autorizacao.md#iam-001--inventário-de-identidades-e-nível-de-garantia-alvo-por-fluxo) | Inventário de identidades e nível de garantia alvo por fluxo | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-002](../modules/M03-identidade-autenticacao-autorizacao.md#iam-002--política-de-senhas-conforme-nist-sp-800-63-4) | Política de senhas conforme NIST SP 800-63-4 | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-004](../modules/M03-identidade-autenticacao-autorizacao.md#iam-004--mfa-resistente-a-phishing-para-administradores) | MFA resistente a phishing para administradores | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-005](../modules/M03-identidade-autenticacao-autorizacao.md#iam-005--mfa-para-usuários-e-restrição-de-métodos-fracos) | MFA para usuários e restrição de métodos fracos | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-007](../modules/M03-identidade-autenticacao-autorizacao.md#iam-007--recuperação-de-conta-segura) | Recuperação de conta segura | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-008](../modules/M03-identidade-autenticacao-autorizacao.md#iam-008--oidcoauth-20-seguro-conforme-rfc-9700) | OIDC/OAuth 2.0 seguro conforme RFC 9700 | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-013](../modules/M03-identidade-autenticacao-autorizacao.md#iam-013--modelo-central-de-autorização-com-negação-por-padrão) | Modelo central de autorização com negação por padrão | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-014](../modules/M03-identidade-autenticacao-autorizacao.md#iam-014--contexto-de-tenant-derivado-da-identidade-autenticada) | Contexto de tenant derivado da identidade autenticada | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-015](../modules/M03-identidade-autenticacao-autorizacao.md#iam-015--ciclo-de-vida-joinermoverleaver-integrado-à-fonte-de-verdade) | Ciclo de vida joiner/mover/leaver integrado à fonte de verdade | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-016](../modules/M03-identidade-autenticacao-autorizacao.md#iam-016--revisão-periódica-de-acessos) | Revisão periódica de acessos | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-017](../modules/M03-identidade-autenticacao-autorizacao.md#iam-017--identidades-não-humanas-inventário-dono-escopo-e-rotação) | Identidades não humanas: inventário, dono, escopo e rotação | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-020](../modules/M03-identidade-autenticacao-autorizacao.md#iam-020--pré-condição-de-emergência-antes-de-impor-mfa-e-mudanças-no-idp) | Pré-condição de emergência antes de impor MFA e mudanças no IdP | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-C01](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c01--tokens-vinculados-ao-remetente-dpop-ou-mtls) | Tokens vinculados ao remetente (DPoP ou mTLS) | COND. | P3 |  |  |  |
| [IAM-C03](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c03--acesso-condicional-e-confiança-de-dispositivo) | Acesso condicional e confiança de dispositivo | COND. | P2, P3 |  |  |  |
| [IAM-C05](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c05--padrão-bff-para-spas-e-clientes-públicos) | Padrão BFF para SPAs e clientes públicos | COND. | P2, P3 |  |  |  |
| [IAM-C06](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c06--passkeys-como-método-principal-para-clientes-ciam) | Passkeys como método principal para clientes (CIAM) | COND. | P2, P3 |  |  |  |
| [IAM-C07](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c07--provisionamento-scim-e-federação-de-idp-corporativo) | Provisionamento SCIM e federação de IdP corporativo | COND. | P2, P3 |  |  |  |

## M04 — PAM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PAM-001](../modules/M04-pam-sod-insider-risk.md#pam-001--inventário-de-contas-privilegiadas-humanas-e-não-humanas) | Inventário de contas privilegiadas humanas e não humanas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-002](../modules/M04-pam-sod-insider-risk.md#pam-002--contas-administrativas-separadas-das-de-uso-diário) | Contas administrativas separadas das de uso diário | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-003](../modules/M04-pam-sod-insider-risk.md#pam-003--cofre-pam-e-fim-de-credenciais-privilegiadas-compartilhadas-e-estáticas) | Cofre PAM e fim de credenciais privilegiadas compartilhadas e estáticas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-004](../modules/M04-pam-sod-insider-risk.md#pam-004--intermediação-e-gravação-de-sessões-privilegiadas) | Intermediação e gravação de sessões privilegiadas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-005](../modules/M04-pam-sod-insider-risk.md#pam-005--acesso-just-in-time-e-just-enough-sem-privilégio-permanente) | Acesso just-in-time e just-enough, sem privilégio permanente | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-006](../modules/M04-pam-sod-insider-risk.md#pam-006--contas-break-glass-seladas-monitoradas-e-testadas) | Contas break-glass seladas, monitoradas e testadas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-007](../modules/M04-pam-sod-insider-risk.md#pam-007--administração-somente-a-partir-de-dispositivos-gerenciados-e-endurecidos-paw-em-p3) | Administração somente a partir de dispositivos gerenciados e endurecidos; PAW em P3 | OBRIG. | P2, P3 |  |  |  |
| [PAM-008](../modules/M04-pam-sod-insider-risk.md#pam-008--tiering-de-diretório-e-modelo-de-acesso-corporativo) | Tiering de diretório e modelo de acesso corporativo | OBRIG. | P2, P3 |  |  |  |
| [PAM-009](../modules/M04-pam-sod-insider-risk.md#pam-009--proteção-reforçada-de-ativos-tier-0) | Proteção reforçada de ativos Tier 0 | OBRIG. | P2, P3 |  |  |  |
| [PAM-010](../modules/M04-pam-sod-insider-risk.md#pam-010--matriz-de-segregação-de-funções-e-combinações-tóxicas) | Matriz de segregação de funções e combinações tóxicas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-011](../modules/M04-pam-sod-insider-risk.md#pam-011--quatro-olhos-para-operações-críticas) | Quatro olhos para operações críticas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-012](../modules/M04-pam-sod-insider-risk.md#pam-012--revisão-periódica-de-acesso-privilegiado) | Revisão periódica de acesso privilegiado | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-013](../modules/M04-pam-sod-insider-risk.md#pam-013--registro-e-alerta-de-atividade-privilegiada) | Registro e alerta de atividade privilegiada | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-014](../modules/M04-pam-sod-insider-risk.md#pam-014--acesso-de-desenvolvedores-à-produção) | Acesso de desenvolvedores à produção | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-015](../modules/M04-pam-sod-insider-risk.md#pam-015--rotação-e-governança-de-credenciais-de-nhis-privilegiadas) | Rotação e governança de credenciais de NHIs privilegiadas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-016](../modules/M04-pam-sod-insider-risk.md#pam-016--ferramentas-de-suporte-impersonação-e-acesso-administrativo-a-dados-de-clientes) | Ferramentas de suporte, impersonação e acesso administrativo a dados de clientes | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-017](../modules/M04-pam-sod-insider-risk.md#pam-017--revogação-imediata-de-privilégios-no-desligamento-e-na-mudança-de-função) | Revogação imediata de privilégios no desligamento e na mudança de função | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-018](../modules/M04-pam-sod-insider-risk.md#pam-018--triagem-de-pessoal-para-funções-privilegiadas-conforme-a-lei) | Triagem de pessoal para funções privilegiadas, conforme a lei | OBRIG. | P2, P3 |  |  |  |
| [PAM-019](../modules/M04-pam-sod-insider-risk.md#pam-019--governança-do-programa-de-insider-risk-com-validação-jurídica) | Governança do programa de insider risk com validação jurídica | OBRIG. | P2, P3 |  |  |  |
| [PAM-020](../modules/M04-pam-sod-insider-risk.md#pam-020--acesso-privilegiado-de-terceiros-e-msp) | Acesso privilegiado de terceiros e MSP | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-C02](../modules/M04-pam-sod-insider-risk.md#pam-c02--análise-de-caminhos-de-ataque-em-diretório-e-cloud) | Análise de caminhos de ataque em diretório e cloud | COND. | P2, P3 |  |  |  |

## M05 — APP

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [APP-001](../modules/M05-aplicacoes-logica-negocio.md#app-001--validação-de-entrada-no-servidor-por-allowlist-e-esquema) | Validação de entrada no servidor por allowlist e esquema | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-005](../modules/M05-aplicacoes-logica-negocio.md#app-005--política-csp-básica-em-p1-nonce-ou-hash-a-partir-de-p2-e-implantação-via-report-only) | Política CSP (básica em P1; nonce ou hash a partir de P2) e implantação via report-only | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-008](../modules/M05-aplicacoes-logica-negocio.md#app-008--ssrf-no-código-allowlist-de-destino-e-resolução-controlada) | SSRF no código: allowlist de destino e resolução controlada | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-011](../modules/M05-aplicacoes-logica-negocio.md#app-011--upload-de-arquivos-tipo-tamanho-e-armazenamento-fora-da-raiz-web) | Upload de arquivos: tipo, tamanho e armazenamento fora da raiz web | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-015](../modules/M05-aplicacoes-logica-negocio.md#app-015--fluxo-de-negócio-e-valores-calculados-impostos-no-servidor) | Fluxo de negócio e valores calculados impostos no servidor | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-017](../modules/M05-aplicacoes-logica-negocio.md#app-017--limites-de-uso-e-controles-contra-abuso-de-funcionalidades) | Limites de uso e controles contra abuso de funcionalidades | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-018](../modules/M05-aplicacoes-logica-negocio.md#app-018--casos-de-abuso-testáveis-e-testes-negativos-automatizados) | Casos de abuso testáveis e testes negativos automatizados | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-019](../modules/M05-aplicacoes-logica-negocio.md#app-019--segredos-chaves-privilegiadas-e-dados-sensíveis-fora-do-cliente) | Segredos, chaves privilegiadas e dados sensíveis fora do cliente | OBRIG. | P1, P2, P3 |  |  |  |
| [APP-C04](../modules/M05-aplicacoes-logica-negocio.md#app-c04--linguagens-memory-safe-e-hardening-para-código-nativo-novo) | Linguagens memory-safe e hardening para código nativo novo | COND. | P2, P3 |  |  |  |

## M06 — API

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [API-001](../modules/M06-apis-integracoes.md#api-001--inventário-de-apis-com-especificação-como-fonte-de-verdade) | Inventário de APIs com especificação como fonte de verdade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-002](../modules/M06-apis-integracoes.md#api-002--versionamento-descontinuação-e-eliminação-de-apis-sombra-e-zumbi) | Versionamento, descontinuação e eliminação de APIs sombra e zumbi | OBRIG. | P1, P2, P3 |  |  |  |
| [API-004](../modules/M06-apis-integracoes.md#api-004--autenticação-obrigatória-por-padrão-e-chaves-de-api-como-fator-único-proibidas-em-operações-sensíveis) | Autenticação obrigatória por padrão e chaves de API como fator único proibidas em operações sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [API-011](../modules/M06-apis-integracoes.md#api-011--rate-limiting-e-quotas-por-identidade) | Rate limiting e quotas por identidade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-013](../modules/M06-apis-integracoes.md#api-013--proteção-de-fluxos-sensíveis-de-negócio-contra-automação) | Proteção de fluxos sensíveis de negócio contra automação | OBRIG. | P2, P3 |  |  |  |
| [API-016](../modules/M06-apis-integracoes.md#api-016--gateway-ou-camada-equivalente-como-ponto-de-aplicação-sem-acesso-direto-ao-backend) | Gateway ou camada equivalente como ponto de aplicação, sem acesso direto ao backend | OBRIG. | P2, P3 |  |  |  |
| [API-017](../modules/M06-apis-integracoes.md#api-017--autenticação-serviço-a-serviço-e-identidade-de-workload) | Autenticação serviço-a-serviço e identidade de workload | OBRIG. | P1, P2, P3 |  |  |  |
| [API-018](../modules/M06-apis-integracoes.md#api-018--consumo-de-apis-de-terceiros-como-entrada-não-confiável) | Consumo de APIs de terceiros como entrada não confiável | OBRIG. | P1, P2, P3 |  |  |  |
| [API-C05](../modules/M06-apis-integracoes.md#api-c05--quotas-e-contratos-por-parceiro-portal-e-gestão-de-credenciais-de-consumidores) | Quotas e contratos por parceiro, portal e gestão de credenciais de consumidores | COND. | P2, P3 |  |  |  |
| [API-C06](../modules/M06-apis-integracoes.md#api-c06--apis-assíncronas-e-de-eventos-asyncapi-filas-streams) | APIs assíncronas e de eventos (AsyncAPI, filas, streams) | COND. | P2, P3 |  |  |  |

## M07 — DAT

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DAT-001](../modules/M07-dados-criptografia-chaves-segredos.md#dat-001--esquema-de-classificação-e-regras-de-manuseio) | Esquema de classificação e regras de manuseio | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-002](../modules/M07-dados-criptografia-chaves-segredos.md#dat-002--inventário-técnico-e-mapa-de-dados) | Inventário técnico e mapa de dados | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-003](../modules/M07-dados-criptografia-chaves-segredos.md#dat-003--criptografia-em-trânsito-para-todo-dado-não-público) | Criptografia em trânsito para todo dado não público | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-004](../modules/M07-dados-criptografia-chaves-segredos.md#dat-004--criptografia-em-repouso-proporcional-à-classificação) | Criptografia em repouso proporcional à classificação | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-007](../modules/M07-dados-criptografia-chaves-segredos.md#dat-007--kmshsm-hierarquia-de-chaves-e-envelope-encryption) | KMS/HSM, hierarquia de chaves e *envelope encryption* | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-009](../modules/M07-dados-criptografia-chaves-segredos.md#dat-009--separação-de-funções-e-registro-de-uso-de-chaves) | Separação de funções e registro de uso de chaves | OBRIG. | P2, P3 |  |  |  |
| [DAT-010](../modules/M07-dados-criptografia-chaves-segredos.md#dat-010--inventário-criptográfico-cbom-e-agilidade-criptográfica) | Inventário criptográfico (CBOM) e agilidade criptográfica | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-015](../modules/M07-dados-criptografia-chaves-segredos.md#dat-015--dados-mascarados-ou-sintéticos-fora-de-produção) | Dados mascarados ou sintéticos fora de produção | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-016](../modules/M07-dados-criptografia-chaves-segredos.md#dat-016--integridade-de-dados-críticos) | Integridade de dados críticos | OBRIG. | P2, P3 |  |  |  |
| [DAT-C01](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c01--byokhyok-e-controle-de-chaves-pelo-cliente) | BYOK/HYOK e controle de chaves pelo cliente | COND. | P2, P3 |  |  |  |
| [DAT-C02](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c02--módulos-criptográficos-validados-fips-140-3) | Módulos criptográficos validados (FIPS 140-3) | COND. | P3 |  |  |  |
| [DAT-C03](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c03--troca-de-chaves-híbrida-e-migração-pós-quântica) | Troca de chaves híbrida e migração pós-quântica | COND. | P2, P3 |  |  |  |
| [DAT-C05](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c05--criptografia-em-nível-de-campo-ou-no-cliente-e2ee-para-dados-de-maior-risco) | Criptografia em nível de campo ou no cliente (E2EE) para dados de maior risco | COND. | P2, P3 |  |  |  |
| [DAT-C06](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c06--hsm-dedicado-e-cerimônias-de-chaves-para-raízes-de-confiança) | HSM dedicado e cerimônias de chaves para raízes de confiança | COND. | P3 |  |  |  |

## M08 — DBS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DBS-001](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-001--inventário-de-serviços-de-dados-e-ausência-de-exposição-pública) | Inventário de serviços de dados e ausência de exposição pública | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-002](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-002--autenticação-forte-sem-credenciais-padrão-nem-acesso-anônimo) | Autenticação forte, sem credenciais padrão nem acesso anônimo | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-003](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-003--menor-privilégio-aplicação-distinta-de-donoddl-e-réplicas-read-only) | Menor privilégio: aplicação distinta de dono/DDL e réplicas read-only | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-004](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-004--tls-entre-clientes-e-serviços-de-dados) | TLS entre clientes e serviços de dados | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-005](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-005--criptografia-em-repouso-dos-serviços-de-dados-conforme-m07) | Criptografia em repouso dos serviços de dados conforme M07 | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-007](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-007--baseline-de-hardening-e-gestão-de-patches) | Baseline de hardening e gestão de patches | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-008](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-008--isolamento-multi-tenant-imposto-na-camada-de-armazenamento) | Isolamento multi-tenant imposto na camada de armazenamento | OBRIG. | P2, P3 |  |  |  |
| [DBS-010](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-010--caches-redis-e-memcached) | Caches: Redis e Memcached | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-011](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-011--filas-e-streams-autenticação-tls-e-acls) | Filas e streams: autenticação, TLS e ACLs | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-013](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-013--object-storage-bloqueio-de-acesso-público-e-políticas-mínimas) | Object storage: bloqueio de acesso público e políticas mínimas | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-015](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-015--compartilhamentos-de-arquivos-smb-e-nfs) | Compartilhamentos de arquivos: SMB e NFS | OBRIG. | P2, P3 |  |  |  |
| [DBS-016](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-016--motores-de-busca-e-bancos-vetoriais-sem-exposição-e-com-autenticação) | Motores de busca e bancos vetoriais sem exposição e com autenticação | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-017](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-017--data-lakes-e-warehouses-controle-por-linhacoluna-e-mascaramento) | Data lakes e warehouses: controle por linha/coluna e mascaramento | OBRIG. | P2, P3 |  |  |  |
| [DBS-018](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-018--acesso-administrativo-e-ad-hoc-a-dados-de-produção) | Acesso administrativo e ad hoc a dados de produção | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-C04](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c04--acesso-privado-ao-serviço-private-endpoints-e-controle-de-saída) | Acesso privado ao serviço (private endpoints) e controle de saída | COND. | P2, P3 |  |  |  |
| [DBS-C05](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c05--isolamento-forte-por-tenant-banco-conta-ou-chave-dedicada) | Isolamento forte por *tenant* (banco, conta ou chave dedicada) | COND. | P3 |  |  |  |

## M09 — SYS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SYS-006](../modules/M09-sistemas-operacionais-endpoints.md#sys-006--firmware-biosuefi-e-software-em-fim-de-vida) | *Firmware*, BIOS/UEFI e software em fim de vida | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-017](../modules/M09-sistemas-operacionais-endpoints.md#sys-017--iot-e-embarcados-inventário-credenciais-firmware-e-isolamento) | IoT e embarcados: inventário, credenciais, *firmware* e isolamento | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-C05](../modules/M09-sistemas-operacionais-endpoints.md#sys-c05--inventário-e-consulta-contínua-de-endpoints-osquery-e-equivalentes) | Inventário e consulta contínua de endpoints (osquery e equivalentes) | COND. | P2, P3 |  |  |  |
| [SYS-C06](../modules/M09-sistemas-operacionais-endpoints.md#sys-c06--sistemas-legados-que-não-podem-ser-corrigidos) | Sistemas legados que não podem ser corrigidos | COND. | P1, P2, P3 |  |  |  |

## M10 — NET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [NET-001](../modules/M10-redes-dns-tls-segmentacao.md#net-001--zonas-de-rede-definidas-e-fluxos-entre-zonas-documentados) | Zonas de rede definidas e fluxos entre zonas documentados | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-002](../modules/M10-redes-dns-tls-segmentacao.md#net-002--firewalls-com-default-deny-dono-e-revisão-periódica) | *Firewalls* com *default deny*, dono e revisão periódica | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-004](../modules/M10-redes-dns-tls-segmentacao.md#net-004--controle-leste-oeste-e-microssegmentação) | Controle leste-oeste e microssegmentação | OBRIG. | P2, P3 |  |  |  |
| [NET-005](../modules/M10-redes-dns-tls-segmentacao.md#net-005--paridade-de-controles-entre-ipv4-e-ipv6) | Paridade de controles entre IPv4 e IPv6 | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-007](../modules/M10-redes-dns-tls-segmentacao.md#net-007--interfaces-administrativas-não-expostas-à-internet) | Interfaces administrativas não expostas à internet | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-008](../modules/M10-redes-dns-tls-segmentacao.md#net-008--vpn-e-ztna-com-mfa-e-política-por-aplicação) | VPN e ZTNA com MFA e política por aplicação | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-010](../modules/M10-redes-dns-tls-segmentacao.md#net-010--mitigação-de-ddos-por-provedor-ou-cdn) | Mitigação de DDoS por provedor ou CDN | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-011](../modules/M10-redes-dns-tls-segmentacao.md#net-011--proteção-da-conta-do-registrador-e-dos-domínios) | Proteção da conta do registrador e dos domínios | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-012](../modules/M10-redes-dns-tls-segmentacao.md#net-012--caa-e-prevenção-de-dangling-dns-e-subdomain-takeover) | CAA e prevenção de *dangling* DNS e *subdomain takeover* | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-014](../modules/M10-redes-dns-tls-segmentacao.md#net-014--spf-dkim-e-dmarc-no-domínio) | SPF, DKIM e DMARC no domínio | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-015](../modules/M10-redes-dns-tls-segmentacao.md#net-015--trajetória-de-dmarc-até-preject) | Trajetória de DMARC até `p=reject` | OBRIG. | P2, P3 |  |  |  |
| [NET-019](../modules/M10-redes-dns-tls-segmentacao.md#net-019--redes-sem-fio-autenticação-forte-e-isolamento-de-convidados) | Redes sem fio: autenticação forte e isolamento de convidados | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-020](../modules/M10-redes-dns-tls-segmentacao.md#net-020--gestão-da-superfície-de-ataque-externa) | Gestão da superfície de ataque externa | OBRIG. | P2, P3 |  |  |  |
| [NET-C04](../modules/M10-redes-dns-tls-segmentacao.md#net-c04--pki-privada-para-mtls-interno) | PKI privada para mTLS interno | COND. | P2, P3 |  |  |  |

## M11 — CLD

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [CLD-001](../modules/M11-cloud-containers-kubernetes-iac.md#cld-001--organização-de-contas-separação-por-ambiente-responsabilidade-compartilhada-e-propriedade) | Organização de contas, separação por ambiente, responsabilidade compartilhada e propriedade | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-002](../modules/M11-cloud-containers-kubernetes-iac.md#cld-002--proteção-da-conta-raiz-e-do-administrador-global-do-tenant) | Proteção da conta raiz e do administrador global do tenant | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-003](../modules/M11-cloud-containers-kubernetes-iac.md#cld-003--guardrails-preventivos-na-organização) | Guardrails preventivos na organização | OBRIG. | P2, P3 |  |  |  |
| [CLD-004](../modules/M11-cloud-containers-kubernetes-iac.md#cld-004--menor-privilégio-em-iam-de-cloud-sem-curingas-em-ações-e-recursos-sensíveis) | Menor privilégio em IAM de cloud sem curingas em ações e recursos sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-005](../modules/M11-cloud-containers-kubernetes-iac.md#cld-005--boundaries-analisadores-de-acesso-e-prevenção-de-escalada-de-privilégio) | Boundaries, analisadores de acesso e prevenção de escalada de privilégio | OBRIG. | P2, P3 |  |  |  |
| [CLD-008](../modules/M11-cloud-containers-kubernetes-iac.md#cld-008--logs-de-auditoria-do-provedor-habilitados-na-organização-e-protegidos) | Logs de auditoria do provedor habilitados na organização e protegidos | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-009](../modules/M11-cloud-containers-kubernetes-iac.md#cld-009--sem-exposição-pública-não-intencional-e-criptografia-por-padrão) | Sem exposição pública não intencional e criptografia por padrão | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-010](../modules/M11-cloud-containers-kubernetes-iac.md#cld-010--cspm-contínuo-e-tratamento-de-achados) | CSPM contínuo e tratamento de achados | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-011](../modules/M11-cloud-containers-kubernetes-iac.md#cld-011--construções-de-rede-em-cloud-grupos-de-segurança-private-endpoints-e-sub-redes) | Construções de rede em cloud: grupos de segurança, *private endpoints* e sub-redes | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-015](../modules/M11-cloud-containers-kubernetes-iac.md#cld-015--api-server-do-kubernetes-privado-e-autenticado) | API server do Kubernetes privado e autenticado | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-016](../modules/M11-cloud-containers-kubernetes-iac.md#cld-016--rbac-mínimo-e-tokens-de-service-account) | RBAC mínimo e tokens de *service account* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-C02](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c02--multi-tenancy-em-clusters) | Multi-tenancy em clusters | COND. | P2, P3 |  |  |  |
| [CLD-C04](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c04--multi-nuvem-ou-nuvem-privada-guardrails-equivalentes) | Multi-nuvem ou nuvem privada: guardrails equivalentes | COND. | P2, P3 |  |  |  |
| [CLD-C06](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c06--redução-de-blast-radius-e-quotas-de-custo-em-contas-de-workload) | Redução de *blast radius* e quotas de custo em contas de workload | COND. | P2, P3 |  |  |  |

## M13 — SCM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SCM-002](../modules/M13-cadeia-suprimentos-dependencias.md#scm-002--inventário-completo-de-dependências-diretas-e-transitivas) | Inventário completo de dependências diretas e transitivas | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-011](../modules/M13-cadeia-suprimentos-dependencias.md#scm-011--dependências-em-fim-de-vida-abandonadas-ou-sem-mantenedor) | Dependências em fim de vida, abandonadas ou sem mantenedor | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-C06](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c06--consumo-de-sbom-e-vex-de-fornecedores) | Consumo de SBOM e VEX de fornecedores | COND. | P2, P3 |  |  |  |
| [SCM-C07](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c07--requisitos-de-fabricante-sob-o-eu-cyber-resilience-act) | Requisitos de fabricante sob o EU Cyber Resilience Act | COND. | P2, P3 |  |  |  |

## M14 — DET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DET-001](../modules/M14-logging-deteccao-resposta.md#det-001--catálogo-mínimo-de-eventos-de-segurança) | Catálogo mínimo de eventos de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-002](../modules/M14-logging-deteccao-resposta.md#det-002--campos-obrigatórios-e-formato-estruturado) | Campos obrigatórios e formato estruturado | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-004](../modules/M14-logging-deteccao-resposta.md#det-004--carimbo-de-tempo-utc-sincronizado) | Carimbo de tempo UTC sincronizado | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-005](../modules/M14-logging-deteccao-resposta.md#det-005--integridade-e-imutabilidade-dos-logs) | Integridade e imutabilidade dos logs | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-006](../modules/M14-logging-deteccao-resposta.md#det-006--acesso-restrito-aos-logs-e-à-plataforma-de-detecção) | Acesso restrito aos logs e à plataforma de detecção | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-007](../modules/M14-logging-deteccao-resposta.md#det-007--retenção-de-logs-conforme-lei-e-necessidade) | Retenção de logs conforme lei e necessidade | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-008](../modules/M14-logging-deteccao-resposta.md#det-008--centralização-de-logs-e-siem) | Centralização de logs e SIEM | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-010](../modules/M14-logging-deteccao-resposta.md#det-010--cobertura-de-detecção-para-cloud-e-endpoint) | Cobertura de detecção para cloud e endpoint | OBRIG. | P2, P3 |  |  |  |
| [DET-011](../modules/M14-logging-deteccao-resposta.md#det-011--engenharia-de-detecção-como-código-mapeada-ao-attck) | Engenharia de detecção como código mapeada ao ATT&CK | OBRIG. | P2, P3 |  |  |  |
| [DET-012](../modules/M14-logging-deteccao-resposta.md#det-012--casos-de-uso-mínimos-de-detecção) | Casos de uso mínimos de detecção | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-017](../modules/M14-logging-deteccao-resposta.md#det-017--plano-de-resposta-a-incidentes-e-papéis) | Plano de resposta a incidentes e papéis | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-019](../modules/M14-logging-deteccao-resposta.md#det-019--playbooks-por-cenário) | Playbooks por cenário | OBRIG. | P1, P2, P3 |  |  |  |

## M15 — RES

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [RES-001](../modules/M15-backup-continuidade-resiliencia.md#res-001--análise-de-impacto-no-negócio-bia) | Análise de impacto no negócio (BIA) | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-002](../modules/M15-backup-continuidade-resiliencia.md#res-002--metas-de-rtorpo-traduzidas-em-arquitetura-e-frequência-de-backup) | Metas de RTO/RPO traduzidas em arquitetura e frequência de backup | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-003](../modules/M15-backup-continuidade-resiliencia.md#res-003--escopo-completo-de-backup) | Escopo completo de backup | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-004](../modules/M15-backup-continuidade-resiliencia.md#res-004--estratégia-3-2-1-1-0) | Estratégia 3-2-1-1-0 | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-005](../modules/M15-backup-continuidade-resiliencia.md#res-005--criptografia-de-backups-e-separação-de-chaves) | Criptografia de backups e separação de chaves | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-006](../modules/M15-backup-continuidade-resiliencia.md#res-006--isolamento-do-acesso-aos-backups) | Isolamento do acesso aos backups | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-011](../modules/M15-backup-continuidade-resiliencia.md#res-011--resiliência-a-ransomware-e-recuperação-em-ambiente-limpo) | Resiliência a ransomware e recuperação em ambiente limpo | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-012](../modules/M15-backup-continuidade-resiliencia.md#res-012--planos-de-dr-e-runbooks) | Planos de DR e runbooks | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-014](../modules/M15-backup-continuidade-resiliencia.md#res-014--alta-disponibilidade-sem-ponto-único-de-falha) | Alta disponibilidade sem ponto único de falha | OBRIG. | P2, P3 |  |  |  |
| [RES-015](../modules/M15-backup-continuidade-resiliencia.md#res-015--capacidade-e-resiliência-a-picos) | Capacidade e resiliência a picos | OBRIG. | P2, P3 |  |  |  |
| [RES-016](../modules/M15-backup-continuidade-resiliencia.md#res-016--plano-de-continuidade-de-negócios-bcp-pessoas-processos-e-comunicação-alternativa) | Plano de continuidade de negócios (BCP): pessoas, processos e comunicação alternativa | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-017](../modules/M15-backup-continuidade-resiliencia.md#res-017--dependências-de-terceiros-na-continuidade) | Dependências de terceiros na continuidade | OBRIG. | P2, P3 |  |  |  |
| [RES-020](../modules/M15-backup-continuidade-resiliencia.md#res-020--retenção-de-backups-e-eliminação-de-dados-pessoais) | Retenção de backups e eliminação de dados pessoais | OBRIG. | P1, P2, P3 |  |  |  |

## M16 — PRV

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PRV-001](../modules/M16-privacidade-protecao-dados.md#prv-001--privacidade-por-concepção-e-por-padrão-com-linddun) | Privacidade por concepção e por padrão com LINDDUN | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-002](../modules/M16-privacidade-protecao-dados.md#prv-002--bases-legais-e-finalidade-por-operação-de-tratamento) | Bases legais e finalidade por operação de tratamento | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-003](../modules/M16-privacidade-protecao-dados.md#prv-003--necessidade-e-minimização-de-dados) | Necessidade e minimização de dados | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-005](../modules/M16-privacidade-protecao-dados.md#prv-005--registro-das-operações-de-tratamento-ropa) | Registro das operações de tratamento (RoPA) | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-006](../modules/M16-privacidade-protecao-dados.md#prv-006--ripddpia-gatilhos-e-conteúdo-mínimo) | RIPD/DPIA: gatilhos e conteúdo mínimo | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-007](../modules/M16-privacidade-protecao-dados.md#prv-007--processo-de-atendimento-a-direitos-dos-titulares) | Processo de atendimento a direitos dos titulares | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-009](../modules/M16-privacidade-protecao-dados.md#prv-009--consentimento-granular-informado-e-revogável) | Consentimento granular, informado e revogável | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-011](../modules/M16-privacidade-protecao-dados.md#prv-011--retenção-e-eliminação-de-dados-pessoais) | Retenção e eliminação de dados pessoais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-012](../modules/M16-privacidade-protecao-dados.md#prv-012--anonimização-e-pseudonimização-decisão-e-risco-de-reidentificação) | Anonimização e pseudonimização: decisão e risco de reidentificação | OBRIG. | P2, P3 |  |  |  |
| [PRV-013](../modules/M16-privacidade-protecao-dados.md#prv-013--transferências-internacionais) | Transferências internacionais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-014](../modules/M16-privacidade-protecao-dados.md#prv-014--encarregadodpo-e-requisitos-de-privacidade-em-contratos-com-operadores) | Encarregado/DPO e requisitos de privacidade em contratos com operadores | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-015](../modules/M16-privacidade-protecao-dados.md#prv-015--processo-de-comunicação-de-incidentes-com-dados-pessoais) | Processo de comunicação de incidentes com dados pessoais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-017](../modules/M16-privacidade-protecao-dados.md#prv-017--dados-de-crianças-e-adolescentes) | Dados de crianças e adolescentes | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-018](../modules/M16-privacidade-protecao-dados.md#prv-018--dados-pessoais-sensíveis-e-categorias-especiais) | Dados pessoais sensíveis e categorias especiais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-019](../modules/M16-privacidade-protecao-dados.md#prv-019--privacidade-em-logs-telemetria-e-analytics) | Privacidade em logs, telemetria e analytics | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-020](../modules/M16-privacidade-protecao-dados.md#prv-020--dados-pessoais-em-ambientes-de-teste-e-desenvolvimento) | Dados pessoais em ambientes de teste e desenvolvimento | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-021](../modules/M16-privacidade-protecao-dados.md#prv-021--privacidade-em-ia-base-legal-minimização-e-uso-de-dados-para-treinamento) | Privacidade em IA: base legal, minimização e uso de dados para treinamento | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-C01](../modules/M16-privacidade-protecao-dados.md#prv-c01--linddun-aprofundado-para-sistemas-de-alto-risco) | LINDDUN aprofundado para sistemas de alto risco | COND. | P2, P3 |  |  |  |
| [PRV-C05](../modules/M16-privacidade-protecao-dados.md#prv-c05--avaliação-de-transferência-com-medidas-suplementares) | Avaliação de transferência com medidas suplementares | COND. | P2, P3 |  |  |  |

## M17 — TPR

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TPR-001](../modules/M17-terceiros-fornecedores.md#tpr-001--inventário-de-fornecedores-com-dono-e-finalidade) | Inventário de fornecedores com dono e finalidade | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-002](../modules/M17-terceiros-fornecedores.md#tpr-002--classificação-de-criticidade-do-fornecedor) | Classificação de criticidade do fornecedor | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-003](../modules/M17-terceiros-fornecedores.md#tpr-003--due-diligence-proporcional-à-criticidade) | Due diligence proporcional à criticidade | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-004](../modules/M17-terceiros-fornecedores.md#tpr-004--verificação-de-atestações-independentes-escopo-período-e-exceções) | Verificação de atestações independentes (escopo, período e exceções) | OBRIG. | P2, P3 |  |  |  |
| [TPR-005](../modules/M17-terceiros-fornecedores.md#tpr-005--cláusulas-contratuais-mínimas-de-segurança) | Cláusulas contratuais mínimas de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-006](../modules/M17-terceiros-fornecedores.md#tpr-006--notificação-de-incidentes-pelo-fornecedor-com-prazo) | Notificação de incidentes pelo fornecedor com prazo | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-007](../modules/M17-terceiros-fornecedores.md#tpr-007--subprocessadores-quartas-partes-e-localização-de-dados) | Subprocessadores, quartas partes e localização de dados | OBRIG. | P2, P3 |  |  |  |
| [TPR-008](../modules/M17-terceiros-fornecedores.md#tpr-008--direito-de-auditoria-ou-de-avaliação-independente) | Direito de auditoria ou de avaliação independente | OBRIG. | P2, P3 |  |  |  |
| [TPR-009](../modules/M17-terceiros-fornecedores.md#tpr-009--acesso-de-fornecedores-nominal-com-mfa-temporário-e-monitorado) | Acesso de fornecedores: nominal, com MFA, temporário e monitorado | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-010](../modules/M17-terceiros-fornecedores.md#tpr-010--governança-de-aplicações-conectadas-e-consentimento-oauth-de-terceiros) | Governança de aplicações conectadas e consentimento OAuth de terceiros | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-011](../modules/M17-terceiros-fornecedores.md#tpr-011--postura-mínima-de-saas-sso-mfa-e-exportação-de-logs) | Postura mínima de SaaS: SSO, MFA e exportação de logs | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-013](../modules/M17-terceiros-fornecedores.md#tpr-013--risco-de-concentração-e-plano-de-saída) | Risco de concentração e plano de saída | OBRIG. | P2, P3 |  |  |  |
| [TPR-016](../modules/M17-terceiros-fornecedores.md#tpr-016--garantia-de-provedores-cloud-e-responsabilidade-compartilhada) | Garantia de provedores cloud e responsabilidade compartilhada | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-017](../modules/M17-terceiros-fornecedores.md#tpr-017--coordenação-de-incidentes-com-fornecedores) | Coordenação de incidentes com fornecedores | OBRIG. | P2, P3 |  |  |  |
| [TPR-C01](../modules/M17-terceiros-fornecedores.md#tpr-c01--registro-de-informações-e-requisitos-dora-para-terceiros-ict) | Registro de informações e requisitos DORA para terceiros ICT | COND. | P3 |  |  |  |
| [TPR-C04](../modules/M17-terceiros-fornecedores.md#tpr-c04--custódia-de-código-fonte-e-continuidade-de-fornecedor-de-software-crítico) | Custódia de código-fonte e continuidade de fornecedor de software crítico | COND. | P3 |  |  |  |
| [TPR-C05](../modules/M17-terceiros-fornecedores.md#tpr-c05--fornecedores-de-ia-modelos-e-agentes) | Fornecedores de IA, modelos e agentes | COND. | P2, P3 |  |  |  |

## M18 — AIS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [AIS-001](../modules/M18-ia-llm-agentes.md#ais-001--inventário-de-ativos-de-ia) | Inventário de ativos de IA | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-002](../modules/M18-ia-llm-agentes.md#ais-002--modelagem-de-ameaças-de-ia) | Modelagem de ameaças de IA | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-003](../modules/M18-ia-llm-agentes.md#ais-003--conteúdo-no-contexto-tratado-como-dado-não-confiável-injeção-direta-e-indireta) | Conteúdo no contexto tratado como dado não confiável (injeção direta e indireta) | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-005](../modules/M18-ia-llm-agentes.md#ais-005--guardrails-em-camadas-nunca-controle-único) | *Guardrails* em camadas, nunca controle único | OBRIG. | P2, P3 |  |  |  |
| [AIS-006](../modules/M18-ia-llm-agentes.md#ais-006--permissões-mínimas-por-ferramenta) | Permissões mínimas por ferramenta | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-007](../modules/M18-ia-llm-agentes.md#ais-007--aprovação-humana-para-ações-consequentes) | Aprovação humana para ações consequentes | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-008](../modules/M18-ia-llm-agentes.md#ais-008--delegação-entre-agentes-sem-escalonamento-confused-deputy) | Delegação entre agentes sem escalonamento (*confused deputy*) | OBRIG. | P2, P3 |  |  |  |
| [AIS-009](../modules/M18-ia-llm-agentes.md#ais-009--sandbox-para-execução-de-código-e-ferramentas-arriscadas) | Sandbox para execução de código e ferramentas arriscadas | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-011](../modules/M18-ia-llm-agentes.md#ais-011--dados-sensíveis-em-prompts-logs-e-provedores) | Dados sensíveis em prompts, logs e provedores | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-012](../modules/M18-ia-llm-agentes.md#ais-012--sem-treinamento-ou-ajuste-com-dados-de-clientes-sem-base-legal) | Sem treinamento ou ajuste com dados de clientes sem base legal | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-013](../modules/M18-ia-llm-agentes.md#ais-013--rag-com-autorização-por-documento-aplicada-na-recuperação) | RAG com autorização por documento aplicada na recuperação | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-014](../modules/M18-ia-llm-agentes.md#ais-014--isolamento-multi-tenant-e-integridade-de-índices-memórias-e-dados-de-ajuste) | Isolamento multi-tenant e integridade de índices, memórias e dados de ajuste | OBRIG. | P2, P3 |  |  |  |
| [AIS-015](../modules/M18-ia-llm-agentes.md#ais-015--cadeia-de-suprimentos-de-modelos-proveniência-formato-seguro-e-versões-fixadas) | Cadeia de suprimentos de modelos: proveniência, formato seguro e versões fixadas | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-016](../modules/M18-ia-llm-agentes.md#ais-016--servidores-mcp-e-plugins-confiança-autenticação-versões-e-consentimento) | Servidores MCP e *plugins*: confiança, autenticação, versões e consentimento | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-017](../modules/M18-ia-llm-agentes.md#ais-017--identidade-distinta-e-credenciais-de-curta-duração-para-agentes) | Identidade distinta e credenciais de curta duração para agentes | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-019](../modules/M18-ia-llm-agentes.md#ais-019--memória-persistente-protegida-contra-envenenamento) | Memória persistente protegida contra envenenamento | OBRIG. | P2, P3 |  |  |  |
| [AIS-021](../modules/M18-ia-llm-agentes.md#ais-021--revisão-humana-em-decisões-críticas-e-tratamento-de-desinformação) | Revisão humana em decisões críticas e tratamento de desinformação | OBRIG. | P2, P3 |  |  |  |
| [AIS-024](../modules/M18-ia-llm-agentes.md#ais-024--governança-de-ia-e-classificação-regulatória) | Governança de IA e classificação regulatória | OBRIG. | P2, P3 |  |  |  |
| [AIS-C02](../modules/M18-ia-llm-agentes.md#ais-c02--treino-ajuste-fino-ou-modelos-próprios) | Treino, ajuste fino ou modelos próprios | COND. | P2, P3 |  |  |  |
| [AIS-C06](../modules/M18-ia-llm-agentes.md#ais-c06--retenção-zero-e-residência-de-dados-no-provedor) | Retenção zero e residência de dados no provedor | COND. | P2, P3 |  |  |  |

## M19 — PHY

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PHY-001](../modules/M19-seguranca-fisica.md#phy-001--inventário-de-instalações-e-determinação-de-aplicabilidade) | Inventário de instalações e determinação de aplicabilidade | OBRIG. | P1, P2, P3 |  |  |  |
| [PHY-002](../modules/M19-seguranca-fisica.md#phy-002--perímetro-físico-e-controle-de-acesso) | Perímetro físico e controle de acesso | OBRIG. | P1, P2, P3 |  |  |  |
| [PHY-003](../modules/M19-seguranca-fisica.md#phy-003--registro-e-escolta-de-visitantes) | Registro e escolta de visitantes | OBRIG. | P1, P2, P3 |  |  |  |
| [PHY-004](../modules/M19-seguranca-fisica.md#phy-004--acesso-a-data-centers-e-salas-técnicas-críticas) | Acesso a data centers e salas técnicas críticas | OBRIG. | P2, P3 |  |  |  |
| [PHY-005](../modules/M19-seguranca-fisica.md#phy-005--cftv-com-retenção-compatível-com-privacidade) | CFTV com retenção compatível com privacidade | OBRIG. | P2, P3 |  |  |  |
| [PHY-006](../modules/M19-seguranca-fisica.md#phy-006--energia-ups-geradores-e-refrigeração) | Energia, UPS, geradores e refrigeração | OBRIG. | P1, P2, P3 |  |  |  |
| [PHY-007](../modules/M19-seguranca-fisica.md#phy-007--detecção-e-supressão-de-incêndio-detecção-de-água-e-monitoramento-ambiental) | Detecção e supressão de incêndio, detecção de água e monitoramento ambiental | OBRIG. | P2, P3 |  |  |  |
| [PHY-008](../modules/M19-seguranca-fisica.md#phy-008--segurança-de-equipamentos-racks-cabeamento-e-portas) | Segurança de equipamentos: racks, cabeamento e portas | OBRIG. | P1, P2, P3 |  |  |  |
| [PHY-009](../modules/M19-seguranca-fisica.md#phy-009--manuseio-de-ativos-envio-recebimento-e-cadeia-de-custódia) | Manuseio de ativos, envio, recebimento e cadeia de custódia | OBRIG. | P2, P3 |  |  |  |
| [PHY-010](../modules/M19-seguranca-fisica.md#phy-010--descarte-e-reutilização-de-equipamentos-e-mídias) | Descarte e reutilização de equipamentos e mídias | OBRIG. | P1, P2, P3 |  |  |  |
| [PHY-011](../modules/M19-seguranca-fisica.md#phy-011--garantia-de-colocation-e-de-provedor-de-instalações) | Garantia de colocation e de provedor de instalações | OBRIG. | P1, P2, P3 |  |  |  |
| [PHY-012](../modules/M19-seguranca-fisica.md#phy-012--resposta-a-incidentes-físicos) | Resposta a incidentes físicos | OBRIG. | P1, P2, P3 |  |  |  |
| [PHY-013](../modules/M19-seguranca-fisica.md#phy-013--mesa-limpa-e-bloqueio-de-tela) | Mesa limpa e bloqueio de tela | OBRIG. | P2, P3 |  |  |  |
| [PHY-C01](../modules/M19-seguranca-fisica.md#phy-c01--proteção-contra-adulteração-em-dispositivos-de-borda) | Proteção contra adulteração em dispositivos de borda | COND. | P2, P3 |  |  |  |
| [PHY-C02](../modules/M19-seguranca-fisica.md#phy-c02--barreiras-anti-tailgating-e-zonas-concêntricas-em-data-center) | Barreiras anti-*tailgating* e zonas concêntricas em data center | COND. | P3 |  |  |  |
| [PHY-C04](../modules/M19-seguranca-fisica.md#phy-c04--transporte-e-armazenamento-externo-de-mídias-de-backup) | Transporte e armazenamento externo de mídias de backup | COND. | P2, P3 |  |  |  |
