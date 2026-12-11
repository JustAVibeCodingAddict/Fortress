# Checklist do gate G7 — Operação contínua

> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos. Não edite manualmente: altere o módulo e gere de novo.

Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` ([core/evidencias-estados.md](../core/evidencias-estados.md)).

Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e `Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.

## M01 — GOV

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [GOV-001](../modules/M01-governanca-risco-politicas.md#gov-001--executivo-responsável-e-dono-da-segurança-nomeados) | Executivo responsável e dono da segurança nomeados | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-002](../modules/M01-governanca-risco-politicas.md#gov-002--raci-de-segurança-e-donos-de-risco) | RACI de segurança e donos de risco | OBRIG. | P2, P3 |  |  |  |
| [GOV-003](../modules/M01-governanca-risco-politicas.md#gov-003--política-de-segurança-com-dono-aprovação-e-versão) | Política de segurança com dono, aprovação e versão | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-004](../modules/M01-governanca-risco-politicas.md#gov-004--conjunto-mínimo-de-políticas-por-perfil) | Conjunto mínimo de políticas por perfil | OBRIG. | P2, P3 |  |  |  |
| [GOV-005](../modules/M01-governanca-risco-politicas.md#gov-005--ciclo-de-vida-de-políticas) | Ciclo de vida de políticas | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-007](../modules/M01-governanca-risco-politicas.md#gov-007--processo-periódico-de-gestão-de-riscos-com-registro-t04) | Processo periódico de gestão de riscos com registro T04 | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-008](../modules/M01-governanca-risco-politicas.md#gov-008--aceite-de-risco-e-exceções-com-autoridade-e-prazo) | Aceite de risco e exceções com autoridade e prazo | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-009](../modules/M01-governanca-risco-politicas.md#gov-009--registro-de-obrigações-regulatórias-por-jurisdição-e-setor) | Registro de obrigações regulatórias por jurisdição e setor | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-010](../modules/M01-governanca-risco-politicas.md#gov-010--processo-e-responsabilidade-do-inventário-de-ativos) | Processo e responsabilidade do inventário de ativos | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-011](../modules/M01-governanca-risco-politicas.md#gov-011--programa-de-segurança-com-roadmap-kpis-e-kris) | Programa de segurança com roadmap, KPIs e KRIs | OBRIG. | P2, P3 |  |  |  |
| [GOV-012](../modules/M01-governanca-risco-politicas.md#gov-012--revisão-pela-direção) | Revisão pela direção | OBRIG. | P2, P3 |  |  |  |
| [GOV-013](../modules/M01-governanca-risco-politicas.md#gov-013--conscientização-e-treinamento-por-função) | Conscientização e treinamento por função | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-014](../modules/M01-governanca-risco-politicas.md#gov-014--política-de-divulgação-de-vulnerabilidades-vdp-e-securitytxt) | Política de divulgação de vulnerabilidades (VDP) e security.txt | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-015](../modules/M01-governanca-risco-politicas.md#gov-015--ligação-com-auditoria-e-acompanhamento-de-achados) | Ligação com auditoria e acompanhamento de achados | OBRIG. | P2, P3 |  |  |  |
| [GOV-016](../modules/M01-governanca-risco-politicas.md#gov-016--alegações-de-conformidade-somente-com-base-em-auditoria) | Alegações de conformidade somente com base em auditoria | OBRIG. | P1, P2, P3 |  |  |  |
| [GOV-C01](../modules/M01-governanca-risco-politicas.md#gov-c01--isms-alinhado-à-isoiec-27001) | ISMS alinhado à ISO/IEC 27001 | COND. | P2, P3 |  |  |  |
| [GOV-C02](../modules/M01-governanca-risco-politicas.md#gov-c02--simulação-de-phishing) | Simulação de phishing | COND. | P2, P3 |  |  |  |
| [GOV-C03](../modules/M01-governanca-risco-politicas.md#gov-c03--comitê-de-risco-e-segurança) | Comitê de risco e segurança | COND. | P3 |  |  |  |
| [GOV-C04](../modules/M01-governanca-risco-politicas.md#gov-c04--mapeamento-indicativo-a-frameworks) | Mapeamento indicativo a frameworks | COND. | P2, P3 |  |  |  |
| [GOV-C05](../modules/M01-governanca-risco-politicas.md#gov-c05--plataforma-grc-ou-repositório-central-de-governança) | Plataforma GRC ou repositório central de governança | COND. | P2, P3 |  |  |  |
| [GOV-C06](../modules/M01-governanca-risco-politicas.md#gov-c06--programa-de-recompensa-por-vulnerabilidades) | Programa de recompensa por vulnerabilidades | COND. | P3 |  |  |  |

## M02 — TMA

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TMA-001](../modules/M02-modelagem-ameacas-arquitetura.md#tma-001--modelo-de-ameaças-registrado-antes-do-gate-de-arquitetura) | Modelo de ameaças registrado antes do gate de arquitetura | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-002](../modules/M02-modelagem-ameacas-arquitetura.md#tma-002--método-de-modelagem-adequado-ao-perfil-e-cobertura-sistemática) | Método de modelagem adequado ao perfil e cobertura sistemática | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-003](../modules/M02-modelagem-ameacas-arquitetura.md#tma-003--dfd-com-fronteiras-de-confiança-e-fluxos-de-dados-classificados) | DFD com fronteiras de confiança e fluxos de dados classificados | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-004](../modules/M02-modelagem-ameacas-arquitetura.md#tma-004--atores-de-ameaça-completos) | Atores de ameaça completos | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-006](../modules/M02-modelagem-ameacas-arquitetura.md#tma-006--zero-trust-aplicado-ao-desenho-nenhuma-confiança-por-localização-de-rede) | Zero Trust aplicado ao desenho: nenhuma confiança por localização de rede | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-007](../modules/M02-modelagem-ameacas-arquitetura.md#tma-007--defesa-em-profundidade-compartimentalização-e-menor-privilégio-no-desenho) | Defesa em profundidade, compartimentalização e menor privilégio no desenho | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-012](../modules/M02-modelagem-ameacas-arquitetura.md#tma-012--modelo-vivo-gatilhos-de-atualização-e-revisão-periódica) | Modelo vivo: gatilhos de atualização e revisão periódica | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-013](../modules/M02-modelagem-ameacas-arquitetura.md#tma-013--isolamento-multi-tenant-projetado-e-verificável) | Isolamento multi-tenant projetado e verificável | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-014](../modules/M02-modelagem-ameacas-arquitetura.md#tma-014--reconstruir-a-arquitetura-real-ah-a-partir-de-fontes-técnicas) | Reconstruir a arquitetura real (`AH`) a partir de fontes técnicas | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-015](../modules/M02-modelagem-ameacas-arquitetura.md#tma-015--divergências-entre-arquitetura-documentada-e-real-viram-achados) | Divergências entre arquitetura documentada e real viram achados | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-016](../modules/M02-modelagem-ameacas-arquitetura.md#tma-016--estado-honesto-das-mitigações-e-verificação-por-ameaça) | Estado honesto das mitigações e verificação por ameaça | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-017](../modules/M02-modelagem-ameacas-arquitetura.md#tma-017--risco-residual-registrado-com-dono-e-prazo) | Risco residual registrado com dono e prazo | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-018](../modules/M02-modelagem-ameacas-arquitetura.md#tma-018--revisão-de-arquitetura-e-adrs-de-segurança) | Revisão de arquitetura e ADRs de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-C05](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c05--modelo-como-código-e-verificação-automatizada-de-regras-de-arquitetura) | Modelo como código e verificação automatizada de regras de arquitetura | COND. | P2, P3 |  |  |  |
| [TMA-C06](../modules/M02-modelagem-ameacas-arquitetura.md#tma-c06--avaliação-de-maturidade-zero-trust-por-pilares) | Avaliação de maturidade Zero Trust por pilares | COND. | P3 |  |  |  |

## M03 — IAM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [IAM-001](../modules/M03-identidade-autenticacao-autorizacao.md#iam-001--inventário-de-identidades-e-nível-de-garantia-alvo-por-fluxo) | Inventário de identidades e nível de garantia alvo por fluxo | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-004](../modules/M03-identidade-autenticacao-autorizacao.md#iam-004--mfa-resistente-a-phishing-para-administradores) | MFA resistente a phishing para administradores | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-005](../modules/M03-identidade-autenticacao-autorizacao.md#iam-005--mfa-para-usuários-e-restrição-de-métodos-fracos) | MFA para usuários e restrição de métodos fracos | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-006](../modules/M03-identidade-autenticacao-autorizacao.md#iam-006--defesa-contra-credential-stuffing-e-força-bruta) | Defesa contra credential stuffing e força bruta | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-015](../modules/M03-identidade-autenticacao-autorizacao.md#iam-015--ciclo-de-vida-joinermoverleaver-integrado-à-fonte-de-verdade) | Ciclo de vida joiner/mover/leaver integrado à fonte de verdade | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-016](../modules/M03-identidade-autenticacao-autorizacao.md#iam-016--revisão-periódica-de-acessos) | Revisão periódica de acessos | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-017](../modules/M03-identidade-autenticacao-autorizacao.md#iam-017--identidades-não-humanas-inventário-dono-escopo-e-rotação) | Identidades não humanas: inventário, dono, escopo e rotação | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-018](../modules/M03-identidade-autenticacao-autorizacao.md#iam-018--eventos-de-identidade-registrados) | Eventos de identidade registrados | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-019](../modules/M03-identidade-autenticacao-autorizacao.md#iam-019--impersonação-login-como-aspecto-de-identidade-e-sessão) | Impersonação ("login como"): aspecto de identidade e sessão | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-020](../modules/M03-identidade-autenticacao-autorizacao.md#iam-020--pré-condição-de-emergência-antes-de-impor-mfa-e-mudanças-no-idp) | Pré-condição de emergência antes de impor MFA e mudanças no IdP | OBRIG. | P1, P2, P3 |  |  |  |
| [IAM-C03](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c03--acesso-condicional-e-confiança-de-dispositivo) | Acesso condicional e confiança de dispositivo | COND. | P2, P3 |  |  |  |
| [IAM-C04](../modules/M03-identidade-autenticacao-autorizacao.md#iam-c04--autenticação-adaptativa-baseada-em-risco) | Autenticação adaptativa baseada em risco | COND. | P2, P3 |  |  |  |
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
| [PAM-C01](../modules/M04-pam-sod-insider-risk.md#pam-c01--ueba-e-análise-comportamental-de-usuários-privilegiados) | UEBA e análise comportamental de usuários privilegiados | COND. | P2, P3 |  |  |  |
| [PAM-C02](../modules/M04-pam-sod-insider-risk.md#pam-c02--análise-de-caminhos-de-ataque-em-diretório-e-cloud) | Análise de caminhos de ataque em diretório e cloud | COND. | P2, P3 |  |  |  |
| [PAM-C03](../modules/M04-pam-sod-insider-risk.md#pam-c03--indicadores-de-insider-risk-baseados-em-eventos-objetivos) | Indicadores de insider risk baseados em eventos objetivos | COND. | P2, P3 |  |  |  |
| [PAM-C04](../modules/M04-pam-sod-insider-risk.md#pam-c04--credenciais-efêmeras-e-acesso-sem-segredo-secretless) | Credenciais efêmeras e acesso sem segredo (secretless) | COND. | P2, P3 |  |  |  |
| [PAM-C05](../modules/M04-pam-sod-insider-risk.md#pam-c05--gestão-de-direitos-de-infraestrutura-cloud-e-de-organização-cloud-ciem) | Gestão de direitos de infraestrutura cloud e de organização cloud (CIEM) | COND. | P2, P3 |  |  |  |
| [PAM-C06](../modules/M04-pam-sod-insider-risk.md#pam-c06--acesso-sob-coação-e-desligamento-de-risco-elevado) | Acesso sob coação e desligamento de risco elevado | COND. | P3 |  |  |  |

## M06 — API

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [API-001](../modules/M06-apis-integracoes.md#api-001--inventário-de-apis-com-especificação-como-fonte-de-verdade) | Inventário de APIs com especificação como fonte de verdade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-002](../modules/M06-apis-integracoes.md#api-002--versionamento-descontinuação-e-eliminação-de-apis-sombra-e-zumbi) | Versionamento, descontinuação e eliminação de APIs sombra e zumbi | OBRIG. | P1, P2, P3 |  |  |  |
| [API-003](../modules/M06-apis-integracoes.md#api-003--validação-de-tokens-no-servidor-de-recursos) | Validação de tokens no servidor de recursos | OBRIG. | P1, P2, P3 |  |  |  |
| [API-005](../modules/M06-apis-integracoes.md#api-005--autorização-por-objeto-com-contexto-de-tenant-em-cada-handler) | Autorização por objeto com contexto de tenant em cada handler | OBRIG. | P1, P2, P3 |  |  |  |
| [API-006](../modules/M06-apis-integracoes.md#api-006--autorização-por-função-em-cada-operação) | Autorização por função em cada operação | OBRIG. | P1, P2, P3 |  |  |  |
| [API-011](../modules/M06-apis-integracoes.md#api-011--rate-limiting-e-quotas-por-identidade) | Rate limiting e quotas por identidade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-012](../modules/M06-apis-integracoes.md#api-012--limites-de-payload-paginação-timeouts-e-complexidade) | Limites de payload, paginação, timeouts e complexidade | OBRIG. | P1, P2, P3 |  |  |  |
| [API-013](../modules/M06-apis-integracoes.md#api-013--proteção-de-fluxos-sensíveis-de-negócio-contra-automação) | Proteção de fluxos sensíveis de negócio contra automação | OBRIG. | P2, P3 |  |  |  |
| [API-017](../modules/M06-apis-integracoes.md#api-017--autenticação-serviço-a-serviço-e-identidade-de-workload) | Autenticação serviço-a-serviço e identidade de workload | OBRIG. | P1, P2, P3 |  |  |  |
| [API-019](../modules/M06-apis-integracoes.md#api-019--autorização-consistente-em-lote-exportações-e-canais-alternativos) | Autorização consistente em lote, exportações e canais alternativos | OBRIG. | P1, P2, P3 |  |  |  |
| [API-021](../modules/M06-apis-integracoes.md#api-021--logs-de-acesso-e-eventos-de-segurança-de-api) | Logs de acesso e eventos de segurança de API | OBRIG. | P1, P2, P3 |  |  |  |
| [API-022](../modules/M06-apis-integracoes.md#api-022--testes-de-segurança-de-api-no-pipeline) | Testes de segurança de API no pipeline | OBRIG. | P1, P2, P3 |  |  |  |
| [API-C05](../modules/M06-apis-integracoes.md#api-c05--quotas-e-contratos-por-parceiro-portal-e-gestão-de-credenciais-de-consumidores) | Quotas e contratos por parceiro, portal e gestão de credenciais de consumidores | COND. | P2, P3 |  |  |  |

## M07 — DAT

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DAT-001](../modules/M07-dados-criptografia-chaves-segredos.md#dat-001--esquema-de-classificação-e-regras-de-manuseio) | Esquema de classificação e regras de manuseio | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-002](../modules/M07-dados-criptografia-chaves-segredos.md#dat-002--inventário-técnico-e-mapa-de-dados) | Inventário técnico e mapa de dados | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-003](../modules/M07-dados-criptografia-chaves-segredos.md#dat-003--criptografia-em-trânsito-para-todo-dado-não-público) | Criptografia em trânsito para todo dado não público | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-004](../modules/M07-dados-criptografia-chaves-segredos.md#dat-004--criptografia-em-repouso-proporcional-à-classificação) | Criptografia em repouso proporcional à classificação | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-005](../modules/M07-dados-criptografia-chaves-segredos.md#dat-005--algoritmos-aprovados-e-proibidos) | Algoritmos aprovados e proibidos | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-007](../modules/M07-dados-criptografia-chaves-segredos.md#dat-007--kmshsm-hierarquia-de-chaves-e-envelope-encryption) | KMS/HSM, hierarquia de chaves e *envelope encryption* | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-008](../modules/M07-dados-criptografia-chaves-segredos.md#dat-008--ciclo-de-vida-de-chaves-rotação-revogação-backup-e-destruição) | Ciclo de vida de chaves: rotação, revogação, backup e destruição | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-009](../modules/M07-dados-criptografia-chaves-segredos.md#dat-009--separação-de-funções-e-registro-de-uso-de-chaves) | Separação de funções e registro de uso de chaves | OBRIG. | P2, P3 |  |  |  |
| [DAT-010](../modules/M07-dados-criptografia-chaves-segredos.md#dat-010--inventário-criptográfico-cbom-e-agilidade-criptográfica) | Inventário criptográfico (CBOM) e agilidade criptográfica | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-011](../modules/M07-dados-criptografia-chaves-segredos.md#dat-011--segredos-em-cofre-nunca-em-código-imagens-ou-arquivos-versionados) | Segredos em cofre, nunca em código, imagens ou arquivos versionados | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-012](../modules/M07-dados-criptografia-chaves-segredos.md#dat-012--segredos-de-curta-duração-menor-privilégio-e-rotação) | Segredos de curta duração, menor privilégio e rotação | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-013](../modules/M07-dados-criptografia-chaves-segredos.md#dat-013--playbook-de-vazamento-de-segredo-e-de-chave) | Playbook de vazamento de segredo e de chave | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-014](../modules/M07-dados-criptografia-chaves-segredos.md#dat-014--tokenização-mascaramento-e-pseudonimização-por-finalidade) | Tokenização, mascaramento e pseudonimização por finalidade | OBRIG. | P2, P3 |  |  |  |
| [DAT-015](../modules/M07-dados-criptografia-chaves-segredos.md#dat-015--dados-mascarados-ou-sintéticos-fora-de-produção) | Dados mascarados ou sintéticos fora de produção | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-016](../modules/M07-dados-criptografia-chaves-segredos.md#dat-016--integridade-de-dados-críticos) | Integridade de dados críticos | OBRIG. | P2, P3 |  |  |  |
| [DAT-017](../modules/M07-dados-criptografia-chaves-segredos.md#dat-017--retenção-técnica-exclusão-segura-e-crypto-shredding) | Retenção técnica, exclusão segura e *crypto-shredding* | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-018](../modules/M07-dados-criptografia-chaves-segredos.md#dat-018--sanitização-de-mídia-e-de-volumes-ao-descartar-ou-reaproveitar) | Sanitização de mídia e de volumes ao descartar ou reaproveitar | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-C02](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c02--módulos-criptográficos-validados-fips-140-3) | Módulos criptográficos validados (FIPS 140-3) | COND. | P3 |  |  |  |
| [DAT-C03](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c03--troca-de-chaves-híbrida-e-migração-pós-quântica) | Troca de chaves híbrida e migração pós-quântica | COND. | P2, P3 |  |  |  |
| [DAT-C04](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c04--dlp-controle-de-saída-de-dados-e-monitoramento-de-exfiltração) | DLP, controle de saída de dados e monitoramento de exfiltração | COND. | P2, P3 |  |  |  |
| [DAT-C06](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c06--hsm-dedicado-e-cerimônias-de-chaves-para-raízes-de-confiança) | HSM dedicado e cerimônias de chaves para raízes de confiança | COND. | P3 |  |  |  |

## M08 — DBS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DBS-001](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-001--inventário-de-serviços-de-dados-e-ausência-de-exposição-pública) | Inventário de serviços de dados e ausência de exposição pública | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-002](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-002--autenticação-forte-sem-credenciais-padrão-nem-acesso-anônimo) | Autenticação forte, sem credenciais padrão nem acesso anônimo | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-003](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-003--menor-privilégio-aplicação-distinta-de-donoddl-e-réplicas-read-only) | Menor privilégio: aplicação distinta de dono/DDL e réplicas read-only | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-004](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-004--tls-entre-clientes-e-serviços-de-dados) | TLS entre clientes e serviços de dados | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-005](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-005--criptografia-em-repouso-dos-serviços-de-dados-conforme-m07) | Criptografia em repouso dos serviços de dados conforme M07 | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-006](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-006--auditoria-de-operações-privilegiadas-e-de-acesso-a-dados-sensíveis) | Auditoria de operações privilegiadas e de acesso a dados sensíveis | OBRIG. | P2, P3 |  |  |  |
| [DBS-007](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-007--baseline-de-hardening-e-gestão-de-patches) | Baseline de hardening e gestão de patches | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-008](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-008--isolamento-multi-tenant-imposto-na-camada-de-armazenamento) | Isolamento multi-tenant imposto na camada de armazenamento | OBRIG. | P2, P3 |  |  |  |
| [DBS-009](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-009--baas-regras-do-firebase-rls-do-supabase-e-chaves-anônima-vs-de-serviço) | BaaS: regras do Firebase, RLS do Supabase e chaves anônima vs. de serviço | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-010](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-010--caches-redis-e-memcached) | Caches: Redis e Memcached | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-011](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-011--filas-e-streams-autenticação-tls-e-acls) | Filas e streams: autenticação, TLS e ACLs | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-012](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-012--validação-de-mensagens-mensagens-envenenadas-dlq-e-replay) | Validação de mensagens, mensagens envenenadas, DLQ e replay | OBRIG. | P2, P3 |  |  |  |
| [DBS-013](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-013--object-storage-bloqueio-de-acesso-público-e-políticas-mínimas) | Object storage: bloqueio de acesso público e políticas mínimas | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-014](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-014--object-storage-urls-pré-assinadas-cors-logs-versionamento-e-retenção) | Object storage: URLs pré-assinadas, CORS, logs, versionamento e retenção | OBRIG. | P2, P3 |  |  |  |
| [DBS-015](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-015--compartilhamentos-de-arquivos-smb-e-nfs) | Compartilhamentos de arquivos: SMB e NFS | OBRIG. | P2, P3 |  |  |  |
| [DBS-016](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-016--motores-de-busca-e-bancos-vetoriais-sem-exposição-e-com-autenticação) | Motores de busca e bancos vetoriais sem exposição e com autenticação | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-017](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-017--data-lakes-e-warehouses-controle-por-linhacoluna-e-mascaramento) | Data lakes e warehouses: controle por linha/coluna e mascaramento | OBRIG. | P2, P3 |  |  |  |
| [DBS-018](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-018--acesso-administrativo-e-ad-hoc-a-dados-de-produção) | Acesso administrativo e ad hoc a dados de produção | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-C02](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c02--monitoramento-de-atividade-de-banco-dam-e-mascaramento-dinâmico) | Monitoramento de atividade de banco (DAM) e mascaramento dinâmico | COND. | P3 |  |  |  |
| [DBS-C03](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c03--imutabilidade-e-object-lock-para-dados-e-logs-críticos) | Imutabilidade e *object lock* para dados e logs críticos | COND. | P2, P3 |  |  |  |
| [DBS-C04](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c04--acesso-privado-ao-serviço-private-endpoints-e-controle-de-saída) | Acesso privado ao serviço (private endpoints) e controle de saída | COND. | P2, P3 |  |  |  |
| [DBS-C06](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c06--segurança-de-backups-e-dumps-acessados-via-serviços-de-dados) | Segurança de *backups* e *dumps* acessados via serviços de dados | COND. | P2, P3 |  |  |  |

## M09 — SYS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SYS-001](../modules/M09-sistemas-operacionais-endpoints.md#sys-001--baseline-de-hardening-documentado-e-aplicado-por-classe-de-sistema) | Baseline de hardening documentado e aplicado por classe de sistema | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-002](../modules/M09-sistemas-operacionais-endpoints.md#sys-002--gestão-de-configuração-como-código-e-detecção-de-drift) | Gestão de configuração como código e detecção de *drift* | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-003](../modules/M09-sistemas-operacionais-endpoints.md#sys-003--imagens-douradas-e-reconstrução-em-vez-de-reparo) | Imagens douradas e reconstrução em vez de reparo | OBRIG. | P2, P3 |  |  |  |
| [SYS-004](../modules/M09-sistemas-operacionais-endpoints.md#sys-004--programa-de-patching-com-prazos-por-severidade-e-anéis-de-teste) | Programa de *patching* com prazos por severidade e anéis de teste | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-005](../modules/M09-sistemas-operacionais-endpoints.md#sys-005--resposta-de-emergência-para-vulnerabilidades-exploradas-cisa-kev) | Resposta de emergência para vulnerabilidades exploradas (CISA KEV) | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-006](../modules/M09-sistemas-operacionais-endpoints.md#sys-006--firmware-biosuefi-e-software-em-fim-de-vida) | *Firmware*, BIOS/UEFI e software em fim de vida | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-007](../modules/M09-sistemas-operacionais-endpoints.md#sys-007--edrantimalware-ativo-gerenciado-e-protegido-contra-desativação) | EDR/antimalware ativo, gerenciado e protegido contra desativação | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-008](../modules/M09-sistemas-operacionais-endpoints.md#sys-008--execução-de-código-restrita-no-endpoint) | Execução de código restrita no endpoint | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-009](../modules/M09-sistemas-operacionais-endpoints.md#sys-009--sem-administrador-local-permanente-e-senha-local-única-por-host) | Sem administrador local permanente e senha local única por host | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-010](../modules/M09-sistemas-operacionais-endpoints.md#sys-010--criptografia-de-disco-em-notebooks-estações-e-servidores-com-dados-sensíveis) | Criptografia de disco em notebooks, estações e servidores com dados sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-011](../modules/M09-sistemas-operacionais-endpoints.md#sys-011--firewall-de-host-serviços-mínimos-e-superfície-reduzida) | Firewall de host, serviços mínimos e superfície reduzida | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-012](../modules/M09-sistemas-operacionais-endpoints.md#sys-012--secure-boot-tpm-e-proteção-de-integridade-de-inicialização) | *Secure boot*, TPM e proteção de integridade de inicialização | OBRIG. | P2, P3 |  |  |  |
| [SYS-013](../modules/M09-sistemas-operacionais-endpoints.md#sys-013--ssh-e-rdp-sem-exposição-pública-e-com-autenticação-forte) | SSH e RDP: sem exposição pública e com autenticação forte | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-014](../modules/M09-sistemas-operacionais-endpoints.md#sys-014--mídia-removível-e-byod-sob-controle) | Mídia removível e BYOD sob controle | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-015](../modules/M09-sistemas-operacionais-endpoints.md#sys-015--agente-de-log-e-sincronização-de-tempo) | Agente de *log* e sincronização de tempo | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-016](../modules/M09-sistemas-operacionais-endpoints.md#sys-016--hardening-e-isolamento-de-hipervisores-e-plataforma-de-virtualização) | Hardening e isolamento de hipervisores e plataforma de virtualização | OBRIG. | P2, P3 |  |  |  |
| [SYS-017](../modules/M09-sistemas-operacionais-endpoints.md#sys-017--iot-e-embarcados-inventário-credenciais-firmware-e-isolamento) | IoT e embarcados: inventário, credenciais, *firmware* e isolamento | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-018](../modules/M09-sistemas-operacionais-endpoints.md#sys-018--mdm-e-conformidade-de-dispositivos-finais) | MDM e conformidade de dispositivos finais | OBRIG. | P2, P3 |  |  |  |
| [SYS-C01](../modules/M09-sistemas-operacionais-endpoints.md#sys-c01--allowlisting-de-aplicações) | *Allowlisting* de aplicações | COND. | P3 |  |  |  |
| [SYS-C02](../modules/M09-sistemas-operacionais-endpoints.md#sys-c02--hardening-de-navegador-corporativo) | *Hardening* de navegador corporativo | COND. | P2, P3 |  |  |  |
| [SYS-C03](../modules/M09-sistemas-operacionais-endpoints.md#sys-c03--certificados-ssh-de-curta-duração) | Certificados SSH de curta duração | COND. | P2, P3 |  |  |  |
| [SYS-C04](../modules/M09-sistemas-operacionais-endpoints.md#sys-c04--correção-a-quente-e-infraestrutura-imutável-completa) | Correção a quente e infraestrutura imutável completa | COND. | P3 |  |  |  |
| [SYS-C05](../modules/M09-sistemas-operacionais-endpoints.md#sys-c05--inventário-e-consulta-contínua-de-endpoints-osquery-e-equivalentes) | Inventário e consulta contínua de endpoints (osquery e equivalentes) | COND. | P2, P3 |  |  |  |
| [SYS-C06](../modules/M09-sistemas-operacionais-endpoints.md#sys-c06--sistemas-legados-que-não-podem-ser-corrigidos) | Sistemas legados que não podem ser corrigidos | COND. | P1, P2, P3 |  |  |  |

## M10 — NET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [NET-001](../modules/M10-redes-dns-tls-segmentacao.md#net-001--zonas-de-rede-definidas-e-fluxos-entre-zonas-documentados) | Zonas de rede definidas e fluxos entre zonas documentados | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-002](../modules/M10-redes-dns-tls-segmentacao.md#net-002--firewalls-com-default-deny-dono-e-revisão-periódica) | *Firewalls* com *default deny*, dono e revisão periódica | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-003](../modules/M10-redes-dns-tls-segmentacao.md#net-003--regras-temporárias-com-expiração-e-aprovação) | Regras temporárias com expiração e aprovação | OBRIG. | P2, P3 |  |  |  |
| [NET-005](../modules/M10-redes-dns-tls-segmentacao.md#net-005--paridade-de-controles-entre-ipv4-e-ipv6) | Paridade de controles entre IPv4 e IPv6 | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-006](../modules/M10-redes-dns-tls-segmentacao.md#net-006--egress-restrito-para-servidores) | *Egress* restrito para servidores | OBRIG. | P2, P3 |  |  |  |
| [NET-007](../modules/M10-redes-dns-tls-segmentacao.md#net-007--interfaces-administrativas-não-expostas-à-internet) | Interfaces administrativas não expostas à internet | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-008](../modules/M10-redes-dns-tls-segmentacao.md#net-008--vpn-e-ztna-com-mfa-e-política-por-aplicação) | VPN e ZTNA com MFA e política por aplicação | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-009](../modules/M10-redes-dns-tls-segmentacao.md#net-009--waf-em-aplicações-web-expostas-sem-substituir-correção) | WAF em aplicações web expostas, sem substituir correção | OBRIG. | P2, P3 |  |  |  |
| [NET-010](../modules/M10-redes-dns-tls-segmentacao.md#net-010--mitigação-de-ddos-por-provedor-ou-cdn) | Mitigação de DDoS por provedor ou CDN | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-011](../modules/M10-redes-dns-tls-segmentacao.md#net-011--proteção-da-conta-do-registrador-e-dos-domínios) | Proteção da conta do registrador e dos domínios | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-012](../modules/M10-redes-dns-tls-segmentacao.md#net-012--caa-e-prevenção-de-dangling-dns-e-subdomain-takeover) | CAA e prevenção de *dangling* DNS e *subdomain takeover* | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-013](../modules/M10-redes-dns-tls-segmentacao.md#net-013--dns-protetivo-interno-e-proteção-do-resolvedor) | DNS protetivo interno e proteção do resolvedor | OBRIG. | P2, P3 |  |  |  |
| [NET-014](../modules/M10-redes-dns-tls-segmentacao.md#net-014--spf-dkim-e-dmarc-no-domínio) | SPF, DKIM e DMARC no domínio | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-015](../modules/M10-redes-dns-tls-segmentacao.md#net-015--trajetória-de-dmarc-até-preject) | Trajetória de DMARC até `p=reject` | OBRIG. | P2, P3 |  |  |  |
| [NET-016](../modules/M10-redes-dns-tls-segmentacao.md#net-016--tls-moderno-12-apenas-suítes-fortes-e-validação-de-certificado) | TLS moderno: 1.2+ apenas, suítes fortes e validação de certificado | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-017](../modules/M10-redes-dns-tls-segmentacao.md#net-017--ciclo-de-vida-de-certificados-automação-expiração-e-certificate-transparency) | Ciclo de vida de certificados: automação, expiração e Certificate Transparency | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-018](../modules/M10-redes-dns-tls-segmentacao.md#net-018--hardening-de-dispositivos-de-rede-e-plano-de-gestão-isolado) | *Hardening* de dispositivos de rede e plano de gestão isolado | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-019](../modules/M10-redes-dns-tls-segmentacao.md#net-019--redes-sem-fio-autenticação-forte-e-isolamento-de-convidados) | Redes sem fio: autenticação forte e isolamento de convidados | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-020](../modules/M10-redes-dns-tls-segmentacao.md#net-020--gestão-da-superfície-de-ataque-externa) | Gestão da superfície de ataque externa | OBRIG. | P2, P3 |  |  |  |
| [NET-021](../modules/M10-redes-dns-tls-segmentacao.md#net-021--telemetria-de-rede-para-detecção) | Telemetria de rede para detecção | OBRIG. | P2, P3 |  |  |  |
| [NET-022](../modules/M10-redes-dns-tls-segmentacao.md#net-022--hsts-em-endpoints-web-servidos-por-https) | HSTS em endpoints web servidos por HTTPS | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-C02](../modules/M10-redes-dns-tls-segmentacao.md#net-c02--dnssec) | DNSSEC | COND. | P2, P3 |  |  |  |
| [NET-C03](../modules/M10-redes-dns-tls-segmentacao.md#net-c03--mta-sts-e-tls-rpt) | MTA-STS e TLS-RPT | COND. | P2, P3 |  |  |  |
| [NET-C04](../modules/M10-redes-dns-tls-segmentacao.md#net-c04--pki-privada-para-mtls-interno) | PKI privada para mTLS interno | COND. | P2, P3 |  |  |  |
| [NET-C05](../modules/M10-redes-dns-tls-segmentacao.md#net-c05--nac-e-autenticação-de-dispositivos-na-rede) | NAC e autenticação de dispositivos na rede | COND. | P3 |  |  |  |
| [NET-C06](../modules/M10-redes-dns-tls-segmentacao.md#net-c06--idsips-em-pontos-de-passagem) | IDS/IPS em pontos de passagem | COND. | P3 |  |  |  |

## M11 — CLD

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [CLD-001](../modules/M11-cloud-containers-kubernetes-iac.md#cld-001--organização-de-contas-separação-por-ambiente-responsabilidade-compartilhada-e-propriedade) | Organização de contas, separação por ambiente, responsabilidade compartilhada e propriedade | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-002](../modules/M11-cloud-containers-kubernetes-iac.md#cld-002--proteção-da-conta-raiz-e-do-administrador-global-do-tenant) | Proteção da conta raiz e do administrador global do tenant | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-004](../modules/M11-cloud-containers-kubernetes-iac.md#cld-004--menor-privilégio-em-iam-de-cloud-sem-curingas-em-ações-e-recursos-sensíveis) | Menor privilégio em IAM de cloud sem curingas em ações e recursos sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-006](../modules/M11-cloud-containers-kubernetes-iac.md#cld-006--identidade-de-workload-e-federação-oidc-sem-credenciais-de-longa-duração) | Identidade de workload e federação OIDC sem credenciais de longa duração | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-007](../modules/M11-cloud-containers-kubernetes-iac.md#cld-007--proteção-do-serviço-de-metadados-de-instância) | Proteção do serviço de metadados de instância | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-008](../modules/M11-cloud-containers-kubernetes-iac.md#cld-008--logs-de-auditoria-do-provedor-habilitados-na-organização-e-protegidos) | Logs de auditoria do provedor habilitados na organização e protegidos | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-009](../modules/M11-cloud-containers-kubernetes-iac.md#cld-009--sem-exposição-pública-não-intencional-e-criptografia-por-padrão) | Sem exposição pública não intencional e criptografia por padrão | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-010](../modules/M11-cloud-containers-kubernetes-iac.md#cld-010--cspm-contínuo-e-tratamento-de-achados) | CSPM contínuo e tratamento de achados | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-011](../modules/M11-cloud-containers-kubernetes-iac.md#cld-011--construções-de-rede-em-cloud-grupos-de-segurança-private-endpoints-e-sub-redes) | Construções de rede em cloud: grupos de segurança, *private endpoints* e sub-redes | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-014](../modules/M11-cloud-containers-kubernetes-iac.md#cld-014--varredura-de-imagens-e-de-configuração-no-build-e-no-registry) | Varredura de imagens e de configuração no build e no registry | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-015](../modules/M11-cloud-containers-kubernetes-iac.md#cld-015--api-server-do-kubernetes-privado-e-autenticado) | API server do Kubernetes privado e autenticado | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-016](../modules/M11-cloud-containers-kubernetes-iac.md#cld-016--rbac-mínimo-e-tokens-de-service-account) | RBAC mínimo e tokens de *service account* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-017](../modules/M11-cloud-containers-kubernetes-iac.md#cld-017--pod-security-standards-restricted-com-admission-control) | Pod Security Standards `restricted` com admission control | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-018](../modules/M11-cloud-containers-kubernetes-iac.md#cld-018--networkpolicy-com-default-deny) | NetworkPolicy com *default deny* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-019](../modules/M11-cloud-containers-kubernetes-iac.md#cld-019--secrets-do-kubernetes-criptografados-em-repouso-e-segredos-externos) | *Secrets* do Kubernetes criptografados em repouso e segredos externos | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-020](../modules/M11-cloud-containers-kubernetes-iac.md#cld-020--proteção-do-etcd-e-audit-logging-do-kubernetes) | Proteção do etcd e *audit logging* do Kubernetes | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-021](../modules/M11-cloud-containers-kubernetes-iac.md#cld-021--versões-suportadas-e-hardening-de-nós-conforme-cis-kubernetes-benchmark) | Versões suportadas e *hardening* de nós conforme CIS Kubernetes Benchmark | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-025](../modules/M11-cloud-containers-kubernetes-iac.md#cld-025--sem-segredos-em-iac-e-detecção-de-drift) | Sem segredos em IaC e detecção de *drift* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-C01](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c01--segurança-de-runtime-em-clusters-falco-ou-equivalente) | Segurança de *runtime* em clusters (Falco ou equivalente) | COND. | P2, P3 |  |  |  |
| [CLD-C02](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c02--multi-tenancy-em-clusters) | Multi-tenancy em clusters | COND. | P2, P3 |  |  |  |
| [CLD-C04](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c04--multi-nuvem-ou-nuvem-privada-guardrails-equivalentes) | Multi-nuvem ou nuvem privada: guardrails equivalentes | COND. | P2, P3 |  |  |  |
| [CLD-C06](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c06--redução-de-blast-radius-e-quotas-de-custo-em-contas-de-workload) | Redução de *blast radius* e quotas de custo em contas de workload | COND. | P2, P3 |  |  |  |

## M12 — DSO

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DSO-001](../modules/M12-devsecops-cicd-repositorios.md#dso-001--sdlc-seguro-documentado-e-mapeado-ao-nist-ssdf) | SDLC seguro documentado e mapeado ao NIST SSDF | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-002](../modules/M12-devsecops-cicd-repositorios.md#dso-002--acesso-ao-vcs-com-sso-mfa-e-menor-privilégio) | Acesso ao VCS com SSO, MFA e menor privilégio | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-006](../modules/M12-devsecops-cicd-repositorios.md#dso-006--secret-scanning-com-push-protection-e-varredura-de-histórico) | Secret scanning com push protection e varredura de histórico | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-012](../modules/M12-devsecops-cicd-repositorios.md#dso-012--segredos-de-ci-por-ambiente-indisponíveis-a-forks-e-com-higiene-de-credenciais) | Segredos de CI por ambiente, indisponíveis a forks e com higiene de credenciais | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-014](../modules/M12-devsecops-cicd-repositorios.md#dso-014--registries-de-artefatos-e-imagens-acesso-mínimo-imutabilidade-e-retenção) | Registries de artefatos e imagens: acesso mínimo, imutabilidade e retenção | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-017](../modules/M12-devsecops-cicd-repositorios.md#dso-017--higiene-de-logs-de-build-e-de-artefatos-de-ci) | Higiene de logs de build e de artefatos de CI | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-018](../modules/M12-devsecops-cicd-repositorios.md#dso-018--trilha-de-auditoria-de-vcs-cicd-e-registry) | Trilha de auditoria de VCS, CI/CD e registry | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-020](../modules/M12-devsecops-cicd-repositorios.md#dso-020--resposta-a-segredo-vazado-em-repositório-e-revogação-de-tokens-de-ci-com-autorização) | Resposta a segredo vazado em repositório e revogação de tokens de CI com autorização | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-C03](../modules/M12-devsecops-cicd-repositorios.md#dso-c03--verificação-contínua-da-postura-de-repositórios-scorecard-e-policy-as-code) | Verificação contínua da postura de repositórios (Scorecard e policy as code) | COND. | P2, P3 |  |  |  |
| [DSO-C04](../modules/M12-devsecops-cicd-repositorios.md#dso-c04--runners-auto-hospedados-hardening-adicional) | Runners auto-hospedados: hardening adicional | COND. | P2, P3 |  |  |  |
| [DSO-C05](../modules/M12-devsecops-cicd-repositorios.md#dso-c05--segurança-de-plataformas-de-cicd-autogeridas) | Segurança de plataformas de CI/CD autogeridas | COND. | P2, P3 |  |  |  |

## M13 — SCM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SCM-002](../modules/M13-cadeia-suprimentos-dependencias.md#scm-002--inventário-completo-de-dependências-diretas-e-transitivas) | Inventário completo de dependências diretas e transitivas | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-003](../modules/M13-cadeia-suprimentos-dependencias.md#scm-003--sca-contínuo-no-pr-no-build-e-em-agendamento) | SCA contínuo no PR, no build e em agendamento | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-009](../modules/M13-cadeia-suprimentos-dependencias.md#scm-009--detecção-de-pacotes-maliciosos-e-resposta) | Detecção de pacotes maliciosos e resposta | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-010](../modules/M13-cadeia-suprimentos-dependencias.md#scm-010--política-de-atualização-de-dependências-com-revisão) | Política de atualização de dependências com revisão | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-011](../modules/M13-cadeia-suprimentos-dependencias.md#scm-011--dependências-em-fim-de-vida-abandonadas-ou-sem-mantenedor) | Dependências em fim de vida, abandonadas ou sem mantenedor | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-013](../modules/M13-cadeia-suprimentos-dependencias.md#scm-013--sbom-por-release-armazenado-e-consultável) | SBOM por release, armazenado e consultável | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-016](../modules/M13-cadeia-suprimentos-dependencias.md#scm-016--imagens-base-confiáveis-mínimas-e-fixadas-por-digest) | Imagens base confiáveis, mínimas e fixadas por digest | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-017](../modules/M13-cadeia-suprimentos-dependencias.md#scm-017--prazos-de-correção-para-vulnerabilidades-em-dependências) | Prazos de correção para vulnerabilidades em dependências | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-018](../modules/M13-cadeia-suprimentos-dependencias.md#scm-018--resposta-a-componente-ou-pacote-comprometido) | Resposta a componente ou pacote comprometido | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-C01](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c01--análise-de-acessibilidade-reachability-para-priorização) | Análise de acessibilidade (reachability) para priorização | COND. | P2, P3 |  |  |  |
| [SCM-C04](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c04--vex-vulnerability-exploitability-exchange) | VEX (Vulnerability Exploitability eXchange) | COND. | P2, P3 |  |  |  |
| [SCM-C06](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c06--consumo-de-sbom-e-vex-de-fornecedores) | Consumo de SBOM e VEX de fornecedores | COND. | P2, P3 |  |  |  |
| [SCM-C07](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c07--requisitos-de-fabricante-sob-o-eu-cyber-resilience-act) | Requisitos de fabricante sob o EU Cyber Resilience Act | COND. | P2, P3 |  |  |  |

## M14 — DET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DET-001](../modules/M14-logging-deteccao-resposta.md#det-001--catálogo-mínimo-de-eventos-de-segurança) | Catálogo mínimo de eventos de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-002](../modules/M14-logging-deteccao-resposta.md#det-002--campos-obrigatórios-e-formato-estruturado) | Campos obrigatórios e formato estruturado | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-003](../modules/M14-logging-deteccao-resposta.md#det-003--logs-sem-segredos-e-com-dados-pessoais-minimizados) | Logs sem segredos e com dados pessoais minimizados | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-004](../modules/M14-logging-deteccao-resposta.md#det-004--carimbo-de-tempo-utc-sincronizado) | Carimbo de tempo UTC sincronizado | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-005](../modules/M14-logging-deteccao-resposta.md#det-005--integridade-e-imutabilidade-dos-logs) | Integridade e imutabilidade dos logs | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-006](../modules/M14-logging-deteccao-resposta.md#det-006--acesso-restrito-aos-logs-e-à-plataforma-de-detecção) | Acesso restrito aos logs e à plataforma de detecção | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-007](../modules/M14-logging-deteccao-resposta.md#det-007--retenção-de-logs-conforme-lei-e-necessidade) | Retenção de logs conforme lei e necessidade | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-008](../modules/M14-logging-deteccao-resposta.md#det-008--centralização-de-logs-e-siem) | Centralização de logs e SIEM | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-009](../modules/M14-logging-deteccao-resposta.md#det-009--monitoramento-da-saúde-das-fontes-de-log) | Monitoramento da saúde das fontes de log | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-010](../modules/M14-logging-deteccao-resposta.md#det-010--cobertura-de-detecção-para-cloud-e-endpoint) | Cobertura de detecção para cloud e endpoint | OBRIG. | P2, P3 |  |  |  |
| [DET-011](../modules/M14-logging-deteccao-resposta.md#det-011--engenharia-de-detecção-como-código-mapeada-ao-attck) | Engenharia de detecção como código mapeada ao ATT&CK | OBRIG. | P2, P3 |  |  |  |
| [DET-012](../modules/M14-logging-deteccao-resposta.md#det-012--casos-de-uso-mínimos-de-detecção) | Casos de uso mínimos de detecção | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-013](../modules/M14-logging-deteccao-resposta.md#det-013--testes-de-detecção-e-validação-contínua) | Testes de detecção e validação contínua | OBRIG. | P2, P3 |  |  |  |
| [DET-014](../modules/M14-logging-deteccao-resposta.md#det-014--triagem-de-alertas-slas-e-plantão) | Triagem de alertas, SLAs e plantão | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-015](../modules/M14-logging-deteccao-resposta.md#det-015--ajuste-de-alertas-e-ciclo-de-vida-das-regras) | Ajuste de alertas e ciclo de vida das regras | OBRIG. | P2, P3 |  |  |  |
| [DET-016](../modules/M14-logging-deteccao-resposta.md#det-016--inteligência-de-ameaças-operacionalizada) | Inteligência de ameaças operacionalizada | OBRIG. | P2, P3 |  |  |  |
| [DET-017](../modules/M14-logging-deteccao-resposta.md#det-017--plano-de-resposta-a-incidentes-e-papéis) | Plano de resposta a incidentes e papéis | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-018](../modules/M14-logging-deteccao-resposta.md#det-018--classificação-de-severidade-de-incidentes) | Classificação de severidade de incidentes | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-019](../modules/M14-logging-deteccao-resposta.md#det-019--playbooks-por-cenário) | Playbooks por cenário | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-020](../modules/M14-logging-deteccao-resposta.md#det-020--preservação-de-evidências-e-cadeia-de-custódia) | Preservação de evidências e cadeia de custódia | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-021](../modules/M14-logging-deteccao-resposta.md#det-021--contenção-autorizada-e-papel-do-agente-de-ia) | Contenção autorizada e papel do agente de IA | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-022](../modules/M14-logging-deteccao-resposta.md#det-022--comunicação-e-notificação-de-incidentes) | Comunicação e notificação de incidentes | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-023](../modules/M14-logging-deteccao-resposta.md#det-023--lições-aprendidas-e-exercícios) | Lições aprendidas e exercícios | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-024](../modules/M14-logging-deteccao-resposta.md#det-024--contatos-e-documentação-offline-e-comunicação-fora-de-banda) | Contatos e documentação offline e comunicação fora de banda | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-C01](../modules/M14-logging-deteccao-resposta.md#det-c01--honeytokens-e-iscas-de-detecção) | Honeytokens e iscas de detecção | COND. | P2, P3 |  |  |  |
| [DET-C02](../modules/M14-logging-deteccao-resposta.md#det-c02--cobertura-24x7-por-equipe-interna-ou-mssp) | Cobertura 24x7 por equipe interna ou MSSP | COND. | P2, P3 |  |  |  |
| [DET-C03](../modules/M14-logging-deteccao-resposta.md#det-c03--detecção-comportamental-e-anomalias) | Detecção comportamental e anomalias | COND. | P3 |  |  |  |
| [DET-C04](../modules/M14-logging-deteccao-resposta.md#det-c04--capacidade-forense-pré-autorizada) | Capacidade forense pré-autorizada | COND. | P2, P3 |  |  |  |
| [DET-C05](../modules/M14-logging-deteccao-resposta.md#det-c05--automação-de-resposta-soar) | Automação de resposta (SOAR) | COND. | P2, P3 |  |  |  |
| [DET-C06](../modules/M14-logging-deteccao-resposta.md#det-c06--telemetria-e-detecção-para-agentes-de-ia) | Telemetria e detecção para agentes de IA | COND. | P2, P3 |  |  |  |

## M15 — RES

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [RES-001](../modules/M15-backup-continuidade-resiliencia.md#res-001--análise-de-impacto-no-negócio-bia) | Análise de impacto no negócio (BIA) | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-002](../modules/M15-backup-continuidade-resiliencia.md#res-002--metas-de-rtorpo-traduzidas-em-arquitetura-e-frequência-de-backup) | Metas de RTO/RPO traduzidas em arquitetura e frequência de backup | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-003](../modules/M15-backup-continuidade-resiliencia.md#res-003--escopo-completo-de-backup) | Escopo completo de backup | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-004](../modules/M15-backup-continuidade-resiliencia.md#res-004--estratégia-3-2-1-1-0) | Estratégia 3-2-1-1-0 | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-005](../modules/M15-backup-continuidade-resiliencia.md#res-005--criptografia-de-backups-e-separação-de-chaves) | Criptografia de backups e separação de chaves | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-006](../modules/M15-backup-continuidade-resiliencia.md#res-006--isolamento-do-acesso-aos-backups) | Isolamento do acesso aos backups | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-007](../modules/M15-backup-continuidade-resiliencia.md#res-007--monitoramento-de-jobs-de-backup) | Monitoramento de jobs de backup | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-008](../modules/M15-backup-continuidade-resiliencia.md#res-008--testes-periódicos-de-restauração) | Testes periódicos de restauração | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-009](../modules/M15-backup-continuidade-resiliencia.md#res-009--restauração-completa-de-sistemas-críticos-e-rto-real) | Restauração completa de sistemas críticos e RTO real | OBRIG. | P2, P3 |  |  |  |
| [RES-010](../modules/M15-backup-continuidade-resiliencia.md#res-010--validação-da-recuperação-integridade-e-varredura) | Validação da recuperação (integridade e varredura) | OBRIG. | P2, P3 |  |  |  |
| [RES-011](../modules/M15-backup-continuidade-resiliencia.md#res-011--resiliência-a-ransomware-e-recuperação-em-ambiente-limpo) | Resiliência a ransomware e recuperação em ambiente limpo | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-012](../modules/M15-backup-continuidade-resiliencia.md#res-012--planos-de-dr-e-runbooks) | Planos de DR e runbooks | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-013](../modules/M15-backup-continuidade-resiliencia.md#res-013--failover-de-região-ou-site) | Failover de região ou site | OBRIG. | P3 |  |  |  |
| [RES-014](../modules/M15-backup-continuidade-resiliencia.md#res-014--alta-disponibilidade-sem-ponto-único-de-falha) | Alta disponibilidade sem ponto único de falha | OBRIG. | P2, P3 |  |  |  |
| [RES-015](../modules/M15-backup-continuidade-resiliencia.md#res-015--capacidade-e-resiliência-a-picos) | Capacidade e resiliência a picos | OBRIG. | P2, P3 |  |  |  |
| [RES-016](../modules/M15-backup-continuidade-resiliencia.md#res-016--plano-de-continuidade-de-negócios-bcp-pessoas-processos-e-comunicação-alternativa) | Plano de continuidade de negócios (BCP): pessoas, processos e comunicação alternativa | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-017](../modules/M15-backup-continuidade-resiliencia.md#res-017--dependências-de-terceiros-na-continuidade) | Dependências de terceiros na continuidade | OBRIG. | P2, P3 |  |  |  |
| [RES-018](../modules/M15-backup-continuidade-resiliencia.md#res-018--exercícios-de-continuidade-e-recuperação) | Exercícios de continuidade e recuperação | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-019](../modules/M15-backup-continuidade-resiliencia.md#res-019--documentação-de-recuperação-disponível-offline) | Documentação de recuperação disponível offline | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-020](../modules/M15-backup-continuidade-resiliencia.md#res-020--retenção-de-backups-e-eliminação-de-dados-pessoais) | Retenção de backups e eliminação de dados pessoais | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-021](../modules/M15-backup-continuidade-resiliencia.md#res-021--coordenação-da-recuperação-com-a-resposta-a-incidentes) | Coordenação da recuperação com a resposta a incidentes | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-C01](../modules/M15-backup-continuidade-resiliencia.md#res-c01--chaos-engineering-e-injeção-de-falhas) | Chaos engineering e injeção de falhas | COND. | P3 |  |  |  |
| [RES-C02](../modules/M15-backup-continuidade-resiliencia.md#res-c02--cópia-offline-em-mídia-desconectada-air-gap) | Cópia offline em mídia desconectada (air gap) | COND. | P2, P3 |  |  |  |
| [RES-C03](../modules/M15-backup-continuidade-resiliencia.md#res-c03--restauração-automatizada-contínua) | Restauração automatizada contínua | COND. | P2, P3 |  |  |  |
| [RES-C04](../modules/M15-backup-continuidade-resiliencia.md#res-c04--replicação-contínua-e-recuperação-por-ponto-no-tempo) | Replicação contínua e recuperação por ponto no tempo | COND. | P2, P3 |  |  |  |
| [RES-C05](../modules/M15-backup-continuidade-resiliencia.md#res-c05--imutabilidade-em-modo-de-conformidade) | Imutabilidade em modo de conformidade | COND. | P3 |  |  |  |

## M16 — PRV

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PRV-002](../modules/M16-privacidade-protecao-dados.md#prv-002--bases-legais-e-finalidade-por-operação-de-tratamento) | Bases legais e finalidade por operação de tratamento | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-004](../modules/M16-privacidade-protecao-dados.md#prv-004--transparência-aviso-de-privacidade) | Transparência: aviso de privacidade | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-005](../modules/M16-privacidade-protecao-dados.md#prv-005--registro-das-operações-de-tratamento-ropa) | Registro das operações de tratamento (RoPA) | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-007](../modules/M16-privacidade-protecao-dados.md#prv-007--processo-de-atendimento-a-direitos-dos-titulares) | Processo de atendimento a direitos dos titulares | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-008](../modules/M16-privacidade-protecao-dados.md#prv-008--execução-técnica-dos-direitos-localizar-exportar-corrigir-e-excluir) | Execução técnica dos direitos: localizar, exportar, corrigir e excluir | OBRIG. | P2, P3 |  |  |  |
| [PRV-009](../modules/M16-privacidade-protecao-dados.md#prv-009--consentimento-granular-informado-e-revogável) | Consentimento granular, informado e revogável | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-010](../modules/M16-privacidade-protecao-dados.md#prv-010--cookies-e-rastreadores) | Cookies e rastreadores | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-011](../modules/M16-privacidade-protecao-dados.md#prv-011--retenção-e-eliminação-de-dados-pessoais) | Retenção e eliminação de dados pessoais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-013](../modules/M16-privacidade-protecao-dados.md#prv-013--transferências-internacionais) | Transferências internacionais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-014](../modules/M16-privacidade-protecao-dados.md#prv-014--encarregadodpo-e-requisitos-de-privacidade-em-contratos-com-operadores) | Encarregado/DPO e requisitos de privacidade em contratos com operadores | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-015](../modules/M16-privacidade-protecao-dados.md#prv-015--processo-de-comunicação-de-incidentes-com-dados-pessoais) | Processo de comunicação de incidentes com dados pessoais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-016](../modules/M16-privacidade-protecao-dados.md#prv-016--gestão-de-violações-avaliação-de-dados-envolvidos-e-registro) | Gestão de violações: avaliação de dados envolvidos e registro | OBRIG. | P2, P3 |  |  |  |
| [PRV-017](../modules/M16-privacidade-protecao-dados.md#prv-017--dados-de-crianças-e-adolescentes) | Dados de crianças e adolescentes | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-018](../modules/M16-privacidade-protecao-dados.md#prv-018--dados-pessoais-sensíveis-e-categorias-especiais) | Dados pessoais sensíveis e categorias especiais | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-019](../modules/M16-privacidade-protecao-dados.md#prv-019--privacidade-em-logs-telemetria-e-analytics) | Privacidade em logs, telemetria e analytics | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-021](../modules/M16-privacidade-protecao-dados.md#prv-021--privacidade-em-ia-base-legal-minimização-e-uso-de-dados-para-treinamento) | Privacidade em IA: base legal, minimização e uso de dados para treinamento | OBRIG. | P1, P2, P3 |  |  |  |
| [PRV-C02](../modules/M16-privacidade-protecao-dados.md#prv-c02--plataforma-de-gestão-de-consentimento-e-preferências) | Plataforma de gestão de consentimento e preferências | COND. | P2, P3 |  |  |  |
| [PRV-C03](../modules/M16-privacidade-protecao-dados.md#prv-c03--ferramenta-de-mapeamento-de-dados-e-automação-do-ropa) | Ferramenta de mapeamento de dados e automação do RoPA | COND. | P2, P3 |  |  |  |
| [PRV-C04](../modules/M16-privacidade-protecao-dados.md#prv-c04--auditoria-periódica-de-privacidade-e-testes-de-direitos) | Auditoria periódica de privacidade e testes de direitos | COND. | P3 |  |  |  |
| [PRV-C05](../modules/M16-privacidade-protecao-dados.md#prv-c05--avaliação-de-transferência-com-medidas-suplementares) | Avaliação de transferência com medidas suplementares | COND. | P2, P3 |  |  |  |
| [PRV-C06](../modules/M16-privacidade-protecao-dados.md#prv-c06--programa-de-privacidade-com-métricas-e-treinamento-específico) | Programa de privacidade com métricas e treinamento específico | COND. | P2, P3 |  |  |  |

## M17 — TPR

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TPR-001](../modules/M17-terceiros-fornecedores.md#tpr-001--inventário-de-fornecedores-com-dono-e-finalidade) | Inventário de fornecedores com dono e finalidade | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-002](../modules/M17-terceiros-fornecedores.md#tpr-002--classificação-de-criticidade-do-fornecedor) | Classificação de criticidade do fornecedor | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-003](../modules/M17-terceiros-fornecedores.md#tpr-003--due-diligence-proporcional-à-criticidade) | Due diligence proporcional à criticidade | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-004](../modules/M17-terceiros-fornecedores.md#tpr-004--verificação-de-atestações-independentes-escopo-período-e-exceções) | Verificação de atestações independentes (escopo, período e exceções) | OBRIG. | P2, P3 |  |  |  |
| [TPR-006](../modules/M17-terceiros-fornecedores.md#tpr-006--notificação-de-incidentes-pelo-fornecedor-com-prazo) | Notificação de incidentes pelo fornecedor com prazo | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-007](../modules/M17-terceiros-fornecedores.md#tpr-007--subprocessadores-quartas-partes-e-localização-de-dados) | Subprocessadores, quartas partes e localização de dados | OBRIG. | P2, P3 |  |  |  |
| [TPR-008](../modules/M17-terceiros-fornecedores.md#tpr-008--direito-de-auditoria-ou-de-avaliação-independente) | Direito de auditoria ou de avaliação independente | OBRIG. | P2, P3 |  |  |  |
| [TPR-009](../modules/M17-terceiros-fornecedores.md#tpr-009--acesso-de-fornecedores-nominal-com-mfa-temporário-e-monitorado) | Acesso de fornecedores: nominal, com MFA, temporário e monitorado | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-010](../modules/M17-terceiros-fornecedores.md#tpr-010--governança-de-aplicações-conectadas-e-consentimento-oauth-de-terceiros) | Governança de aplicações conectadas e consentimento OAuth de terceiros | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-011](../modules/M17-terceiros-fornecedores.md#tpr-011--postura-mínima-de-saas-sso-mfa-e-exportação-de-logs) | Postura mínima de SaaS: SSO, MFA e exportação de logs | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-012](../modules/M17-terceiros-fornecedores.md#tpr-012--monitoramento-contínuo-de-fornecedores) | Monitoramento contínuo de fornecedores | OBRIG. | P2, P3 |  |  |  |
| [TPR-013](../modules/M17-terceiros-fornecedores.md#tpr-013--risco-de-concentração-e-plano-de-saída) | Risco de concentração e plano de saída | OBRIG. | P2, P3 |  |  |  |
| [TPR-014](../modules/M17-terceiros-fornecedores.md#tpr-014--offboarding-do-fornecedor-revogação-e-exclusão-comprovada) | Offboarding do fornecedor: revogação e exclusão comprovada | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-015](../modules/M17-terceiros-fornecedores.md#tpr-015--fornecedores-de-software-sbom-vulnerabilidades-e-atualização) | Fornecedores de software: SBOM, vulnerabilidades e atualização | OBRIG. | P2, P3 |  |  |  |
| [TPR-016](../modules/M17-terceiros-fornecedores.md#tpr-016--garantia-de-provedores-cloud-e-responsabilidade-compartilhada) | Garantia de provedores cloud e responsabilidade compartilhada | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-017](../modules/M17-terceiros-fornecedores.md#tpr-017--coordenação-de-incidentes-com-fornecedores) | Coordenação de incidentes com fornecedores | OBRIG. | P2, P3 |  |  |  |
| [TPR-C01](../modules/M17-terceiros-fornecedores.md#tpr-c01--registro-de-informações-e-requisitos-dora-para-terceiros-ict) | Registro de informações e requisitos DORA para terceiros ICT | COND. | P3 |  |  |  |
| [TPR-C02](../modules/M17-terceiros-fornecedores.md#tpr-c02--sspm-para-postura-contínua-de-saas) | SSPM para postura contínua de SaaS | COND. | P2, P3 |  |  |  |
| [TPR-C03](../modules/M17-terceiros-fornecedores.md#tpr-c03--uso-cauteloso-de-security-ratings-e-inteligência-externa-de-fornecedores) | Uso cauteloso de *security ratings* e inteligência externa de fornecedores | COND. | P2, P3 |  |  |  |
| [TPR-C04](../modules/M17-terceiros-fornecedores.md#tpr-c04--custódia-de-código-fonte-e-continuidade-de-fornecedor-de-software-crítico) | Custódia de código-fonte e continuidade de fornecedor de software crítico | COND. | P3 |  |  |  |

## M18 — AIS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [AIS-001](../modules/M18-ia-llm-agentes.md#ais-001--inventário-de-ativos-de-ia) | Inventário de ativos de IA | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-005](../modules/M18-ia-llm-agentes.md#ais-005--guardrails-em-camadas-nunca-controle-único) | *Guardrails* em camadas, nunca controle único | OBRIG. | P2, P3 |  |  |  |
| [AIS-006](../modules/M18-ia-llm-agentes.md#ais-006--permissões-mínimas-por-ferramenta) | Permissões mínimas por ferramenta | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-010](../modules/M18-ia-llm-agentes.md#ais-010--segredos-nunca-em-prompts-system-prompt-não-é-segredo-nem-controle) | Segredos nunca em prompts; system prompt não é segredo nem controle | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-011](../modules/M18-ia-llm-agentes.md#ais-011--dados-sensíveis-em-prompts-logs-e-provedores) | Dados sensíveis em prompts, logs e provedores | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-014](../modules/M18-ia-llm-agentes.md#ais-014--isolamento-multi-tenant-e-integridade-de-índices-memórias-e-dados-de-ajuste) | Isolamento multi-tenant e integridade de índices, memórias e dados de ajuste | OBRIG. | P2, P3 |  |  |  |
| [AIS-016](../modules/M18-ia-llm-agentes.md#ais-016--servidores-mcp-e-plugins-confiança-autenticação-versões-e-consentimento) | Servidores MCP e *plugins*: confiança, autenticação, versões e consentimento | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-017](../modules/M18-ia-llm-agentes.md#ais-017--identidade-distinta-e-credenciais-de-curta-duração-para-agentes) | Identidade distinta e credenciais de curta duração para agentes | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-018](../modules/M18-ia-llm-agentes.md#ais-018--trilha-de-auditoria-de-agentes-com-proteção-de-privacidade) | Trilha de auditoria de agentes com proteção de privacidade | OBRIG. | P2, P3 |  |  |  |
| [AIS-019](../modules/M18-ia-llm-agentes.md#ais-019--memória-persistente-protegida-contra-envenenamento) | Memória persistente protegida contra envenenamento | OBRIG. | P2, P3 |  |  |  |
| [AIS-020](../modules/M18-ia-llm-agentes.md#ais-020--limites-de-consumo-e-proteção-contra-denial-of-wallet) | Limites de consumo e proteção contra *denial of wallet* | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-021](../modules/M18-ia-llm-agentes.md#ais-021--revisão-humana-em-decisões-críticas-e-tratamento-de-desinformação) | Revisão humana em decisões críticas e tratamento de desinformação | OBRIG. | P2, P3 |  |  |  |
| [AIS-022](../modules/M18-ia-llm-agentes.md#ais-022--avaliação-evals-de-regressão-e-red-teaming-de-ia-autorizado) | Avaliação, *evals* de regressão e *red teaming* de IA autorizado | OBRIG. | P2, P3 |  |  |  |
| [AIS-023](../modules/M18-ia-llm-agentes.md#ais-023--monitoramento-de-abuso-e-playbook-de-incidente-de-ia) | Monitoramento de abuso e playbook de incidente de IA | OBRIG. | P2, P3 |  |  |  |
| [AIS-024](../modules/M18-ia-llm-agentes.md#ais-024--governança-de-ia-e-classificação-regulatória) | Governança de IA e classificação regulatória | OBRIG. | P2, P3 |  |  |  |
| [AIS-C03](../modules/M18-ia-llm-agentes.md#ais-c03--modelos-hospedados-localmente-self-hosted-inference) | Modelos hospedados localmente (*self-hosted inference*) | COND. | P2, P3 |  |  |  |
| [AIS-C04](../modules/M18-ia-llm-agentes.md#ais-c04--gateway-de-llm-com-políticas) | Gateway de LLM com políticas | COND. | P2, P3 |  |  |  |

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
| [PHY-C03](../modules/M19-seguranca-fisica.md#phy-c03--testes-periódicos-de-geradores-ups-e-alarmes-sob-carga) | Testes periódicos de geradores, UPS e alarmes sob carga | COND. | P2, P3 |  |  |  |
| [PHY-C04](../modules/M19-seguranca-fisica.md#phy-c04--transporte-e-armazenamento-externo-de-mídias-de-backup) | Transporte e armazenamento externo de mídias de backup | COND. | P2, P3 |  |  |  |

## M20 — TST

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TST-001](../modules/M20-testes-validacao-auditoria.md#tst-001--plano-de-testes-de-segurança-por-perfil-e-declaração-de-cobertura) | Plano de testes de segurança por perfil e declaração de cobertura | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-002](../modules/M20-testes-validacao-auditoria.md#tst-002--autorização-prévia-para-qualquer-teste-ativo-e-proibição-de-alvos-de-terceiros) | Autorização prévia para qualquer teste ativo e proibição de alvos de terceiros | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-004](../modules/M20-testes-validacao-auditoria.md#tst-004--critérios-de-parada-e-tratamento-de-ocorrências-durante-testes) | Critérios de parada e tratamento de ocorrências durante testes | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-005](../modules/M20-testes-validacao-auditoria.md#tst-005--sast-em-todas-as-alterações-de-código-com-cobertura-declarada) | SAST em todas as alterações de código com cobertura declarada | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-006](../modules/M20-testes-validacao-auditoria.md#tst-006--varreduras-de-dependências-segredos-iac-e-containers-execução-e-cobertura) | Varreduras de dependências, segredos, IaC e containers: execução e cobertura | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-007](../modules/M20-testes-validacao-auditoria.md#tst-007--dast-baseline-passivo-dast-autenticado-e-escopo-de-rotas) | DAST: baseline passivo, DAST autenticado e escopo de rotas | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-008](../modules/M20-testes-validacao-auditoria.md#tst-008--matriz-de-autorização-papel--endpoint--objeto-e-testes-negativos) | Matriz de autorização (papel × endpoint × objeto) e testes negativos | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-009](../modules/M20-testes-validacao-auditoria.md#tst-009--lógica-de-negócio-e-casos-de-abuso-testados) | Lógica de negócio e casos de abuso testados | OBRIG. | P2, P3 |  |  |  |
| [TST-010](../modules/M20-testes-validacao-auditoria.md#tst-010--evidência-de-configuração-e-qualidade-das-ferramentas-de-teste) | Evidência de configuração e qualidade das ferramentas de teste | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-011](../modules/M20-testes-validacao-auditoria.md#tst-011--triagem-de-falsos-positivos-e-supressões-com-justificativa-e-expiração) | Triagem de falsos positivos e supressões com justificativa e expiração | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-012](../modules/M20-testes-validacao-auditoria.md#tst-012--cobertura-explícita-not_tested-e-limites-de-sem-achados) | Cobertura explícita, `NOT_TESTED` e limites de "sem achados" | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-013](../modules/M20-testes-validacao-auditoria.md#tst-013--verificação-por-amostragem-contra-owasp-asvs-50) | Verificação por amostragem contra OWASP ASVS 5.0 | OBRIG. | P2, P3 |  |  |  |
| [TST-014](../modules/M20-testes-validacao-auditoria.md#tst-014--pentest-escopo-via-t12-metodologia-qualidade-e-independência) | Pentest: escopo via T12, metodologia, qualidade e independência | OBRIG. | P2, P3 |  |  |  |
| [TST-015](../modules/M20-testes-validacao-auditoria.md#tst-015--verificação-de-correções-reteste-e-testes-de-regressão-de-segurança) | Verificação de correções, reteste e testes de regressão de segurança | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-016](../modules/M20-testes-validacao-auditoria.md#tst-016--programa-contínuo-de-varredura-de-vulnerabilidades-e-acompanhamento-de-prazos) | Programa contínuo de varredura de vulnerabilidades e acompanhamento de prazos | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-017](../modules/M20-testes-validacao-auditoria.md#tst-017--gestão-de-evidências-de-teste-t11-hash-retenção-e-redação) | Gestão de evidências de teste: T11, hash, retenção e redação | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-018](../modules/M20-testes-validacao-auditoria.md#tst-018--relatórios-de-teste-e-recomendação-de-gate) | Relatórios de teste e recomendação de gate | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-019](../modules/M20-testes-validacao-auditoria.md#tst-019--auditorias-internas-e-externas-independência-escopo-amostragem-e-limitações) | Auditorias internas e externas: independência, escopo, amostragem e limitações | OBRIG. | P2, P3 |  |  |  |
| [TST-020](../modules/M20-testes-validacao-auditoria.md#tst-020--recebimento-e-triagem-de-relatos-externos-de-vulnerabilidade) | Recebimento e triagem de relatos externos de vulnerabilidade | OBRIG. | P2, P3 |  |  |  |
| [TST-C01](../modules/M20-testes-validacao-auditoria.md#tst-c01--red-team-e-purple-team-com-regras-de-engajamento) | Red team e purple team com regras de engajamento | COND. | P3 |  |  |  |
| [TST-C02](../modules/M20-testes-validacao-auditoria.md#tst-c02--fuzzing-de-parsers-protocolos-e-apis) | Fuzzing de parsers, protocolos e APIs | COND. | P2, P3 |  |  |  |
| [TST-C05](../modules/M20-testes-validacao-auditoria.md#tst-c05--programa-de-bug-bounty) | Programa de bug bounty | COND. | P2, P3 |  |  |  |
| [TST-C07](../modules/M20-testes-validacao-auditoria.md#tst-c07--revisão-de-configuração-cloud-e-kubernetes-por-varredura-de-benchmarks) | Revisão de configuração cloud e Kubernetes por varredura de benchmarks | COND. | P2, P3 |  |  |  |
| [TST-C08](../modules/M20-testes-validacao-auditoria.md#tst-c08--coordenação-de-testes-de-ia-e-testes-físicos) | Coordenação de testes de IA e testes físicos | COND. | P2, P3 |  |  |  |
