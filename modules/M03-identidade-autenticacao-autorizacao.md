# M03 — Identidade, autenticação, autorização, sessões e MFA

| Campo | Valor |
|---|---|
| ID | M03 |
| Código de requisitos | IAM |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: API & Identity Security |
| Autor | Subagente API & Identity Security — instância Identidade (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Ciclo de vida de identidades, autenticação (senhas, MFA, passkeys), federação (OIDC/SAML), tokens, sessões, modelo de autorização, recuperação de conta e identidades não humanas |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md); módulos M04, M06, M07, M09, M11, M14 |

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

**Objetivo.** Garantir que cada identidade (humana, de serviço ou de agente) seja corretamente provada, que cada sessão e token seja emitido e encerrado de forma controlada, e que cada decisão de acesso seja tomada no servidor, com negação por padrão e contexto de *tenant*. A base de garantia é o NIST SP 800-63-4 (níveis IAL de verificação de identidade, AAL de autenticação e FAL de federação); este módulo cita o documento por tema e seção e não reproduz valores numéricos que não tenham sido conferidos no registro central.

**Cobre:** ciclo de vida de identidades (*joiner/mover/leaver*, SCIM, contas órfãs); senhas (política e armazenamento); MFA e métodos resistentes a *phishing*; recuperação de conta; defesa contra *credential stuffing* e força bruta; SSO e federação (OIDC, SAML); emissão, tempo de vida e rotação de *tokens*; sessões e cookies; modelo central de autorização (RBAC/ABAC/ReBAC) e contexto de *tenant*; identidades não humanas (visão geral); impersonação ("login como"); eventos de identidade a registrar; diferenças entre CIAM (clientes) e *workforce* (equipe).

**Não cobre (módulo dono):**
- Contas privilegiadas, PAM, acesso *just-in-time*, *break-glass* (PAM-006), impersonação e acesso de suporte (PAM-016), segregação de funções e *insider risk*: M04 (DEC-031). Este módulo é dono do nível de MFA de administradores (IAM-004).
- Autorização por objeto/função/propriedade em endpoints, validação de *tokens* no servidor de recursos, autenticação serviço-a-serviço e *rate limiting* de APIs: M06.
- Identidade de *workloads* e IAM de provedores cloud: M11. Cofres, rotação de segredos e ciclo de vida de chaves: M07.
- Infraestrutura de *logs*, detecção e resposta: M14. Postura e conformidade de dispositivos (EDR, MDM): M09.
- Isolamento multi-tenant como arquitetura: M02; no armazenamento: M08. Princípios de Zero Trust: M02.
- CSRF, XSS e demais defesas de código de aplicação: M05.

**Sistemas abrangidos:** aplicações web, móveis e desktop com login próprio ou federado; APIs com emissão de *tokens*; IdPs corporativos (Entra ID, Okta, Keycloak, Auth0, Google Workspace e equivalentes); portais de clientes; consoles administrativos.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| *Credential stuffing* e *password spraying* (ATT&CK T1110) | Lista de credenciais vazadas testada em massa contra o login por botnet | Tomada de conta em escala | IAM-002, IAM-006, IAM-005 |
| Roubo de banco de senhas (CWE-916) | *Dump* do banco com *hashes* rápidos sem sal (MD5/SHA-1) quebrados offline | Exposição de senhas reutilizadas | IAM-003 |
| *Phishing* e MFA fatigue / AiTM (ATT&CK T1566, T1621) | Proxy reverso captura senha e cookie de sessão apesar de TOTP | Tomada de conta administrativa | IAM-004, IAM-005, IAM-011 |
| Recuperação de conta fraca (CWE-640) | Redefinição por perguntas de segurança ou SMS com *SIM swap* | Tomada de conta sem a senha | IAM-007 |
| Falhas em OIDC/OAuth (RFC 9700) | `redirect_uri` com *wildcard*, ausência de PKCE ou de `nonce`, *mix-up* de IdPs | Roubo de código/token; login como outra pessoa | IAM-008, IAM-010 |
| Ataques a SAML (XML signature wrapping, CWE-347) | Asserção forjada com assinatura válida em outro elemento | Autenticação como qualquer usuário | IAM-009 |
| Roubo ou fixação de sessão (CWE-384, CWE-613) | Cookie sem `HttpOnly` lido por XSS; ID de sessão não renovado após login; sessão sem expiração | Persistência de acesso indevido | IAM-011, IAM-012 |
| Controle de acesso quebrado (CWE-284, CWE-862; OWASP Top 10 A01) | Decisão feita apenas no cliente; papel padrão excessivo; *tenant* vindo do corpo da requisição | Acesso a dados de outros clientes | IAM-013, IAM-014 |
| Contas órfãs e privilégio acumulado (ATT&CK T1078) | Ex-funcionário com conta ativa; mudança de área mantém acessos antigos | Acesso persistente não monitorado | IAM-015, IAM-016 |
| Abuso de identidades não humanas (OWASP NHI Top 10) | Chave de API sem escopo, sem dono e sem rotação publicada em repositório | Acesso programático amplo e silencioso | IAM-017 |
| Abuso de impersonação e de *break-glass* (requisitos-dono em M04) | Suporte usa "login como" sem registro; conta de emergência sem MFA e sem alerta | Fraude interna; evasão de controles | IAM-019, IAM-020 (referências), PAM-016, PAM-006 (M04) |
| Falta de trilha de identidade | Login, MFA e mudança de papel sem evento registrado | Incidente não detectado ou sem prova | IAM-018 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo sistema que autentica pessoas ou máquinas, emite *tokens* ou sessões, ou decide acesso por identidade. Mesmo sistemas sem login próprio (SSO exclusivo) herdam os requisitos de federação, sessão e autorização.

**`NOT_APPLICABLE` (exemplos de justificativa aceitável):**
- IAM-003 (armazenamento de senhas): o sistema não armazena senhas, pois usa exclusivamente federação ou *passkeys*; evidência: inspeção do esquema de dados e do fluxo de cadastro.
- IAM-009 (SAML): nenhum fluxo SAML existe; evidência: inventário de integrações de federação.
- IAM-020 (pré-condição de emergência): não há MFA obrigatória nem IdP próprio de produção.
- Não é aceitável: "o sistema é interno", "poucos usuários" ou "usamos um IdP de mercado" sem inspecionar a configuração.

**Profundidade por perfil:**

| Perfil | Profundidade |
|---|---|
| `P1` | Senha com verificação contra senhas vazadas/comuns e *hash* moderno; MFA para administradores (resistente a *phishing*) e recomendada para os demais; sessões seguras; autorização no servidor com negação por padrão; inventário simples de contas e chaves com dono. TOTP é aceitável para usuários comuns. |
| `P2` | Tudo de `P1`, mais: MFA conforme IAM-005 (funcionários, parceiros e usuários com dados sensíveis ou ações de risco; clientes CIAM comuns sem dados sensíveis ficam fora da obrigatoriedade, com MFA oferecida); defesa formal contra *credential stuffing*; OIDC/SAML conforme as regras deste módulo; JML com prazo definido e revisão de acessos periódica; eventos de identidade enviados ao M14; testes comportamentais (`E3`). |
| `P3` | Tudo de `P2`, mais: método resistente a *phishing* para todos os usuários privilegiados e preferencialmente para os demais; garantia IAL/AAL/FAL alvo documentada por fluxo; *tokens* vinculados ao remetente quando aplicável (IAM-C01); política como código (IAM-C02); revisão de acessos mais frequente; teste ativo de autenticação e autorização por equipe independente. |

## 4. Requisitos obrigatórios

#### IAM-001 — Inventário de identidades e nível de garantia alvo por fluxo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com contas humanas ou não humanas.
- **Requisito:** Manter inventário de identidades por classe (funcionário, cliente, administrador, serviço, agente) com dono, fonte de autoridade (RH, IdP, cadastro próprio), método de autenticação e perfil de risco; para `P2` e `P3`, registrar por fluxo (login, ação sensível, federação) o nível-alvo de IAL, AAL e FAL do NIST SP 800-63-4 e a justificativa, distinguindo explicitamente CIAM de *workforce*.
- **Verificação:** ACT-1 (export fornecido pelo responsável) ou ACT-2 (consulta somente leitura pelo agente, com autorização escrita): comparar o inventário (T02, IDs `ID-`) com a lista real de contas do IdP/banco e com o diagrama de fluxos; ACT-0: perguntar ao responsável quais fluxos usam login e quais são federados.
- **Evidência:** Inventário (E1) e export redigido de contas com amostra reconciliada (E2).
- **PASS:** Toda classe de identidade tem dono e método de autenticação, e a amostra reconcilia sem contas desconhecidas; em `P2`/`P3` há nível-alvo por fluxo.
- **FAIL:** Existem contas sem dono ou classes de identidade ausentes do inventário; PARTIAL quando o inventário existe mas não reconcilia ou faltam os níveis-alvo em `P2`/`P3`.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-63-4 (visão geral de IAL/AAL/FAL); NIST CSF 2.0 (PR.AA); CIS Controls v8.1 (5)

#### IAM-002 — Política de senhas conforme NIST SP 800-63-4
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que aceitam senha (memorizada) como fator.
- **Requisito:** Configurar a política de senhas conforme o SP 800-63B-4: comprimento mínimo conforme o SP 800-63B-4 (autenticadores memorizados, REF-007): ≥ 15 caracteres quando a senha é o único fator e ≥ 8 quando é parte de MFA, aceitando senhas de ao menos 64 caracteres (valores ajustáveis apenas para mais); aceitar senhas longas e todos os caracteres imprimíveis e Unicode; permitir colar e uso de gerenciadores de senha; proibir regras de composição (maiúscula, símbolo) e expiração periódica arbitrária; exigir troca somente em caso de comprometimento comprovado ou suspeito; rejeitar na criação e na troca senhas presentes em listas de senhas vazadas, comuns, óbvias ou derivadas do contexto (nome do serviço, usuário); proibir perguntas de segurança e dicas de senha.
- **Verificação:** ACT-1: inspecionar a configuração do IdP/aplicação e o código de validação; ACT-3 (com T12, em homologação): criar conta de teste e submeter senha de 14 caracteres (recusada quando fator único), senha de lista de vazadas, senha longa com espaços (≥ 64 caracteres) e senha colada, confirmando recusa das duas primeiras e aceitação das demais.
- **Evidência:** Configuração redigida e trecho de código da validação (E2); resultados dos casos positivo e negativo (E3 em `P2`/`P3`).
- **PASS:** Comprimento mínimo ≥ 15 (fator único) ou ≥ 8 (em MFA), aceitação de ≥ 64 caracteres, verificação contra lista de vazadas/comuns ativa, sem regras de composição nem expiração periódica, e testes positivo e negativo conforme esperado.
- **FAIL:** Exigência de composição ou rotação periódica, ausência de verificação contra lista, limite máximo curto, bloqueio de colar, ou perguntas de segurança; PARTIAL quando a verificação contra lista cobre apenas parte dos fluxos (ex.: cadastro mas não troca).
- **Gates:** G1, G2, G5
- **Referências:** NIST SP 800-63B-4 (autenticadores memorizados); OWASP ASVS 5.0 (Authentication); OWASP Authentication Cheat Sheet

#### IAM-003 — Armazenamento seguro de senhas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que armazenam *hashes* de senha (não aplicável se não houver senha própria).
- **Requisito:** Armazenar senhas apenas como *hash* adaptativo com sal único por senha, preferindo Argon2id e, quando indisponível, scrypt, bcrypt ou PBKDF2 (quando exigido o uso de módulos FIPS), com parâmetros no mínimo equivalentes ao recomendado pelo OWASP Password Storage Cheat Sheet vigente; registrar o algoritmo e os parâmetros no registro de cada *hash* para permitir migração; reprocessar o *hash* no login quando os parâmetros forem inferiores à política; proibir *hash* rápido (MD5, SHA-1, SHA-256 simples), criptografia reversível e senhas em *logs*; com bcrypt, tratar o limite de 72 bytes de entrada (rejeitar ou pré-*hash* seguro conforme o OWASP) e, se houver *pepper*, guardá-lo fora do banco.
- **Verificação:** ACT-1: inspecionar o código de cadastro/login e uma amostra de registros do esquema (sem expor *hashes* reais no relatório) para identificar algoritmo, parâmetros e sal; ACT-1 (export de *logs* fornecido): busca por registro de senha em *logs* e telemetria.
- **Evidência:** Trecho de código e prefixo de formato dos *hashes* (ex.: `$argon2id$v=19$...` truncado) (E2).
- **PASS:** Todos os registros usam algoritmo aprovado com parâmetros conforme a política e sal único; existe caminho de migração; nenhuma senha em *logs*.
- **FAIL:** Qualquer *hash* rápido, sem sal, ou criptografia reversível em produção; PARTIAL quando há registros legados em algoritmo fraco com migração planejada e prazo.
- **Gates:** G2, G5
- **Referências:** OWASP Password Storage Cheat Sheet; OWASP ASVS 5.0 (Authentication); NIST SP 800-63B-4 (armazenamento de verificadores)

#### IAM-004 — MFA resistente a phishing para administradores
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Contas administrativas de aplicação, IdP, cloud, repositórios, DNS, registradores e consoles de gestão.
- **Requisito:** Exigir autenticador resistente a *phishing* (FIDO2/WebAuthn, *passkeys* vinculadas a dispositivo ou certificado em dispositivo gerenciado) para todo acesso administrativo; proibir SMS, voz, e-mail e TOTP como único segundo fator nessas contas e proibir *fallback* para eles; exigir ao menos dois autenticadores registrados por administrador (principal e reserva) para evitar bloqueio. Este requisito é o dono do nível de MFA de administradores (DEC-031): M04 (cofre PAM, contas privilegiadas, terceiros) o referencia em todos os perfis.
- **Verificação:** ACT-1: exportar a política de autenticação/acesso condicional do grupo administrativo e a lista de métodos registrados por conta; ACT-3 (com T12, em homologação): tentar autenticar conta administrativa de teste apenas com senha e com TOTP, confirmando recusa.
- **Evidência:** Export redigido da política e dos métodos por conta (E2); registro do teste negativo com data e ambiente (E3).
- **PASS:** Todas as contas administrativas só autenticam com método resistente a *phishing* e o teste negativo foi recusado.
- **FAIL:** Conta administrativa sem MFA ou com SMS/voz/TOTP como segundo fator aceito. Com `EXC-` vigente (T10) o estado permanece `FAIL` (ver core, risco-excecoes.md §9); o gate pode ser `APROVADO COM EXCEÇÕES`. PARTIAL somente quando todas as contas usam método resistente a *phishing*, mas falta o segundo autenticador de reserva.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-63B-4 (AAL2/AAL3 e resistência a *phishing*); CISA Zero Trust Maturity Model v2.0 (Identity); OWASP ASVS 5.0 (Authentication)

#### IAM-005 — MFA para usuários e restrição de métodos fracos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Usuários comuns (*workforce* e clientes) com acesso a dados não públicos ou a ações sensíveis.
- **Requisito:** Oferecer MFA a todos os usuários; em `P2` e `P3` exigi-la a funcionários, parceiros e usuários com acesso a dados sensíveis ou ações de risco (alterar e-mail, senha, método de MFA, dados de pagamento); aceitar TOTP em `P1` para usuários comuns e preferir *passkeys*; tratar SMS e voz como último recurso, desabilitados por padrão, permitidos apenas com análise de risco registrada e nunca para recuperação de contas privilegiadas; mitigar *MFA fatigue* com apresentação de número/contexto na aprovação por *push*, limite de tentativas e alerta ao usuário.
- **Verificação:** ACT-1: inspecionar métodos habilitados e a proporção de contas com MFA no IdP/aplicação; ACT-3 (com T12, em homologação): testar com conta de teste sem MFA registrada em ação sensível e confirmar exigência de segundo fator (*step-up*).
- **Evidência:** Relatório de cobertura de MFA e lista de métodos habilitados (E2); teste de *step-up* positivo e negativo (E3 em `P2`/`P3`).
- **PASS:** Cobertura de MFA conforme o perfil, métodos fracos desabilitados ou justificados e *step-up* verificado.
- **FAIL:** Ação sensível sem segundo fator em `P2`/`P3`, SMS/voz habilitados sem análise de risco, ou *push* sem proteção contra fadiga; PARTIAL quando a cobertura é inferior a 100% com plano de adoção datado.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-63B-4 (restrição de autenticadores via rede telefônica pública); OWASP Multifactor Authentication Cheat Sheet; CIS Controls v8.1 (6)

#### IAM-006 — Defesa contra credential stuffing e força bruta
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer ponto de autenticação exposto (login, MFA, redefinição, API de *token*).
- **Requisito:** Limitar tentativas por conta, por IP e por dispositivo/fingerprint, com bloqueio progressivo (atrasos crescentes ou desafio) em vez de bloqueio permanente que permita negação de serviço de contas; responder de forma indistinguível para usuário existente e inexistente (mensagem e tempo); detectar automação (CAPTCHA ou desafio adaptativo em sinal de risco, detecção de bots); verificar senhas contra credenciais vazadas no login (IAM-002); notificar o dono da conta em logins de local/dispositivo novos e em bloqueios; registrar eventos de falha (IAM-018).
- **Verificação:** ACT-1: inspecionar a configuração de limites, o WAF/bot management e o código de resposta; ACT-3 (com T12, em homologação, sem volume de estresse): enviar poucas dezenas de tentativas falhas com contas de teste e confirmar atraso/desafio, resposta uniforme e geração de alerta.
- **Evidência:** Configuração dos limites (E2); registro do teste com contagem de tentativas, resposta observada e evento gerado (E3).
- **PASS:** Limites e bloqueio progressivo ativos, respostas uniformes, notificação ao dono da conta e evento registrado; o teste não permitiu tentativas ilimitadas.
- **FAIL:** Tentativas ilimitadas, mensagens que enumeram usuários, ou bloqueio permanente trivialmente abusável; PARTIAL quando o login é protegido mas MFA ou redefinição não são.
- **Gates:** G2, G5, G7
- **Referências:** OWASP Credential Stuffing Prevention Cheat Sheet; OWASP Authentication Cheat Sheet; OWASP API Security Top 10 2023 (API2 Broken Authentication)

#### IAM-007 — Recuperação de conta segura
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Fluxos de "esqueci a senha", redefinição de MFA, troca de e-mail/telefone e suporte ao cliente.
- **Requisito:** Emitir *links* de redefinição aleatórios, de uso único, de curta duração e vinculados à conta, invalidados após uso, nova solicitação e troca de senha; não revelar a existência da conta; exigir segundo fator ou prova equivalente antes de trocar e-mail, telefone ou autenticadores; encerrar todas as sessões e *tokens* de atualização após a redefinição e notificar todos os canais anteriores; proibir perguntas de segurança; para contas privilegiadas, recuperar apenas por processo presencial ou com aprovação de segundo responsável; ao registrar a recuperação por suporte, exigir verificação de identidade documentada e registro do atendente.
- **Verificação:** ACT-1: ler o código/configuração do fluxo e o *script* do suporte; ACT-3 (com T12, em homologação): com conta de teste, reutilizar um *link* já consumido, usar *link* expirado e tentar trocar e-mail sem segundo fator, confirmando recusa.
- **Evidência:** Trecho de código/configuração do fluxo (E2); resultados dos testes negativos e confirmação de encerramento de sessões (E3).
- **PASS:** *Link* de uso único e curta duração, sessões encerradas, notificação enviada e troca de autenticadores exige reautenticação forte.
- **FAIL:** *Link* reutilizável ou previsível, perguntas de segurança, recuperação de conta privilegiada por e-mail ou SMS apenas, ou sessões mantidas após redefinição.
- **Gates:** G1, G2, G5
- **Referências:** OWASP Forgot Password Cheat Sheet; NIST SP 800-63B-4 (recuperação de conta); OWASP ASVS 5.0 (Authentication)

#### IAM-008 — OIDC/OAuth 2.0 seguro conforme RFC 9700
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que atuam como cliente (*relying party*) ou como servidor de autorização/IdP em OIDC/OAuth 2.0.
- **Requisito:** Usar fluxo de código de autorização com PKCE (S256) para todos os clientes (públicos e confidenciais); proibir fluxos implícito e de credenciais de senha do proprietário; gerar `state` por requisição e validá-lo (e `nonce` em OIDC); registrar e comparar `redirect_uri` por correspondência exata, sem *wildcard*; validar o ID token (assinatura com chave do emissor via JWKS, `iss`, `aud`, `exp`, `iat`, `nonce`, algoritmo permitido por lista fixa, rejeitando `none`); mitigar *mix-up* validando o emissor da resposta; limitar escopos ao mínimo; exigir consentimento e *client authentication* forte (`private_key_jwt` ou mTLS) para clientes confidenciais em `P3`.
- **Verificação:** ACT-1: ler o registro de clientes do IdP e o código do cliente; ACT-3 (com T12, em homologação): com cliente de teste, alterar `redirect_uri`, omitir `code_verifier`, reutilizar `state`/`nonce` e apresentar ID token com `aud` ou assinatura inválidos, confirmando recusa em cada caso.
- **Evidência:** Export redigido do registro de clientes (E2); registro dos casos negativos e positivo (E3).
- **PASS:** PKCE, `state`, `nonce` e `redirect_uri` exato em todos os clientes e todas as validações do ID token recusam os casos negativos.
- **FAIL:** Fluxo implícito ou de senha ativo, `redirect_uri` com *wildcard*, ID token aceito sem validar assinatura/`aud`/`iss`/`nonce`; cliente legado sem PKCE é `FAIL` mesmo com `EXC-` vigente (T10), conforme risco-excecoes.md §9. PARTIAL somente quando PKCE, `state`, `nonce` e `redirect_uri` exato estão em todos os clientes, mas falta validação secundária do ID token (ex.: verificação do emissor contra *mix-up*).
- **Gates:** G1, G2, G5
- **Referências:** RFC 9700 (OAuth 2.0 Security Best Current Practice); OpenID Connect Core 1.0; RFC 7636 (PKCE); NIST SP 800-63C-4 (federação)

#### IAM-009 — SAML com validação de assinatura e proteção contra signature wrapping
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que consomem ou emitem asserções SAML 2.0.
- **Requisito:** Validar a assinatura da resposta ou da asserção com certificado do IdP previamente configurado (nunca o embutido na própria mensagem), garantir que o elemento assinado seja o mesmo consumido pela aplicação (referência por ID única, rejeitando documentos com IDs duplicados ou asserções extras), usar biblioteca SAML mantida e atualizada, validar `Issuer`, `Audience`, `Recipient`, `Destination`, `NotBefore`/`NotOnOrAfter` e `InResponseTo`, impedir reuso (*replay*) de asserções, desabilitar entidades externas e DTD no *parser* XML e planejar a rotação de certificados.
- **Verificação:** ACT-1: revisar a biblioteca e versão, a configuração do SP e o tratamento de XML; ACT-3 (com T12, em homologação): enviar asserções de teste com assinatura removida, com elemento extra não assinado e reaproveitada, confirmando recusa.
- **Evidência:** Versão e configuração da biblioteca (E2); registro dos casos negativos (E3).
- **PASS:** Assinatura obrigatória vinculada ao elemento consumido, todas as condições validadas e os testes negativos recusados.
- **FAIL:** Asserção sem assinatura aceita, certificado extraído da mensagem, XXE habilitado ou *replay* aceito; PARTIAL quando faltam validações secundárias (ex.: `Audience`) sem exploração demonstrada.
- **Gates:** G2, G5
- **Referências:** OASIS SAML 2.0 (Core, Bindings e perfil Web SSO); OWASP SAML Security Cheat Sheet; OWASP ASVS 5.0 (Authentication)

#### IAM-010 — Tempo de vida, rotação e revogação de tokens
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que emitem ou aceitam *tokens* de acesso, de atualização ou ID tokens (a validação no servidor de recursos é de M06).
- **Requisito:** Emitir *tokens* de acesso de curta duração com valor documentado por perfil de risco; rotacionar *refresh tokens* a cada uso com detecção de reuso (revogando a família de *tokens* ao detectar reutilização) e limite de vida absoluto; vincular o *refresh token* ao cliente; permitir revogação por usuário, administrador e em eventos de risco (troca de senha, desprovisionamento, comprometimento); assinar JWT com algoritmo de lista fixa e rotacionar chaves de assinatura com `kid`; não armazenar *tokens* em `localStorage` quando for possível usar cookies `HttpOnly` ou BFF (IAM-C05); nunca incluir segredos ou dados pessoais desnecessários no *payload*.
- **Verificação:** ACT-1: inspecionar a configuração de duração, rotação e revogação no IdP e no código; ACT-3 (com T12, em homologação): reutilizar um *refresh token* já rotacionado e usar *token* após revogação e após desprovisionamento da conta de teste, confirmando recusa e revogação da família.
- **Evidência:** Configuração de duração/rotação (E2); registro dos testes de reuso e revogação (E3).
- **PASS:** Durações documentadas, rotação com detecção de reuso ativa e *tokens* revogados deixam de funcionar dentro do prazo definido.
- **FAIL:** *Refresh tokens* estáticos e sem expiração, *tokens* de acesso de longa duração, revogação inexistente, ou *refresh token* reutilizável após rotação.
- **Gates:** G2, G5
- **Referências:** RFC 9700; RFC 6749 (OAuth 2.0); RFC 7519 (JWT) e RFC 8725 (JWT BCP); OWASP JSON Web Token Cheat Sheet

#### IAM-011 — Sessões geradas e controladas no servidor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicações com sessão de usuário (cookie ou equivalente).
- **Requisito:** Gerar identificadores de sessão no servidor com CSPRNG e entropia adequada, sem significado e sem conter dados do usuário; emitir novo identificador no login, na elevação de privilégio, na troca de senha e no *step-up*, descartando o anterior (anti-fixação); aplicar expiração ociosa e absoluta documentadas por perfil de risco; vincular a sessão à conta com revalidação de estado (conta desativada ou removida encerra a sessão); permitir ao usuário listar e encerrar sessões ativas; exigir reautenticação recente para ações sensíveis.
- **Verificação:** ACT-1: inspecionar o *framework*/configuração de sessão e o armazenamento; ACT-3 (com T12, em homologação): capturar identificador antes do login e confirmar que muda depois; manter sessão ociosa além do limite e confirmar expiração; desativar conta de teste e confirmar encerramento.
- **Evidência:** Configuração de sessão (E2); registro dos testes de rotação, expiração e desativação (E3).
- **PASS:** Identificador renovado no login/elevação, expirações ociosa e absoluta aplicadas e sessões de contas desativadas encerradas.
- **FAIL:** Identificador fixo ou previsível, aceitação de ID de sessão fornecido pelo cliente antes do login, ou ausência de expiração.
- **Gates:** G2, G5
- **Referências:** OWASP Session Management Cheat Sheet; OWASP ASVS 5.0 (Session Management); CWE-384

#### IAM-012 — Cookies de sessão e logout com invalidação no servidor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicações web que usam cookies para sessão ou *tokens*.
- **Requisito:** Emitir cookies de sessão com `Secure`, `HttpOnly`, `SameSite` (`Lax` ou `Strict`, conforme o fluxo) e, quando o domínio permitir, prefixo `__Host-` (sem atributo `Domain`, `Path=/`); não definir cookies de sessão persistentes por padrão; implementar logout que invalida a sessão e revoga *tokens* no servidor (não apenas apaga o cookie no cliente), com logout global opcional em federação (*back-channel* ou equivalente); cabeçalhos de cache impedindo reuso de páginas autenticadas.
- **Verificação:** ACT-2: inspecionar com poucas requisições os cabeçalhos `Set-Cookie` de login e logout; ACT-3 (com T12, em homologação): copiar o cookie antes do logout, fazer logout e reapresentar o cookie, confirmando recusa.
- **Evidência:** Captura redigida dos cabeçalhos `Set-Cookie` (E2); resultado do teste de reuso pós-logout (E3).
- **PASS:** Todos os atributos presentes e o cookie copiado é rejeitado após logout.
- **FAIL:** Falta de `Secure` ou `HttpOnly` no cookie de sessão, ou sessão ainda válida no servidor após logout; PARTIAL quando atributos estão corretos mas `SameSite` está ausente ou `None` sem justificativa.
- **Gates:** G2, G5
- **Referências:** OWASP Session Management Cheat Sheet; RFC 6265bis (cookies); OWASP ASVS 5.0 (Session Management)

#### IAM-013 — Modelo central de autorização com negação por padrão
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com mais de um papel, usuário ou tenant.
- **Requisito:** Definir e documentar o modelo de autorização (RBAC, ABAC, ReBAC ou híbrido) com catálogo de papéis/permissões e atribuições, implementado em ponto central de decisão reutilizado por todos os caminhos (UI, API, tarefas, filas) e não em verificações dispersas; aplicar negação por padrão (rota, recurso ou ação sem regra explícita é negada); tomar toda decisão no servidor, nunca baseada em campos controlados pelo cliente (papel, `isAdmin`, ID de tenant no corpo); aplicar privilégio mínimo nos papéis padrão e exigir revisão de segurança para criação de papéis de alto privilégio. A aplicação por endpoint/objeto/propriedade é detalhada em M06.
- **Verificação:** ACT-1: revisar o catálogo de papéis, o ponto central de decisão e uma amostra de rotas novas e antigas; ACT-3 (com T12, em homologação, contas de teste de papéis distintos): chamar funções restritas com o papel menos privilegiado e sem autenticação, confirmando negação.
- **Evidência:** Documento do modelo e matriz papel × permissão (E1); código do ponto central (E2); resultados da matriz de testes positiva e negativa (E3 em `P2`/`P3`).
- **PASS:** Modelo documentado, decisão central aplicada, rotas sem regra negadas e testes negativos por papel recusados.
- **FAIL:** Rota sem decisão de autorização, papel decidido pelo cliente, ou permissão implícita por padrão; PARTIAL quando o modelo existe mas há caminhos fora do ponto central.
- **Gates:** G1, G2, G5
- **Referências:** OWASP ASVS 5.0 (Authorization); OWASP Authorization Cheat Sheet; NIST SP 800-162 (ABAC); OWASP Top 10 (Broken Access Control)

#### IAM-014 — Contexto de tenant derivado da identidade autenticada
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas multi-tenant (SaaS, portais com organizações, dados segregados por cliente).
- **Requisito:** Derivar o `tenant_id` exclusivamente da identidade/sessão autenticada e propagá-lo como contexto imutável a todas as camadas de decisão e consulta; rejeitar no servidor requisição cujo tenant do recurso difira do da sessão, com resposta 404 uniforme para recurso de outro tenant (não revela existência; DEC-037, igual a TMA-013 e API-005) e evento `authz.denied`, reservando 403 para falta de permissão dentro do próprio tenant; proibir aceitar `tenant_id` do cliente como fonte de verdade; tratar papéis como válidos apenas dentro do tenant onde foram concedidos. Este requisito é o dono de "tenant derivado da identidade"; M02 (TMA-013) fica com o modelo de isolamento por camada, M06 com a aplicação por *endpoint* e M08 com o armazenamento, todos referenciando IAM-014.
- **Verificação:** ACT-1: revisar como o contexto de tenant é extraído e propagado; ACT-3 (com T12, em homologação, com dois tenants de teste): usar a sessão do tenant A para acessar recursos do tenant B por identificador e por parâmetro de tenant, confirmando recusa e evento registrado.
- **Evidência:** Trecho de código/política de extração do tenant (E2); teste cruzado positivo e negativo com evento correspondente (E3).
- **PASS:** Nenhum acesso entre tenants nos testes e eventos `authz.denied` gerados.
- **FAIL:** Qualquer acesso a dados de outro tenant, ou tenant aceito do corpo/cabeçalho do cliente (severidade pontuada pelo método do core; RC-7 impõe impacto ≥ 3, tipicamente Alto ou Crítico).
- **Gates:** G1, G2, G5
- **Referências:** OWASP ASVS 5.0 (Authorization); OWASP Multi-Tenant Security Cheat Sheet; OWASP API Security Top 10 2023 (API1 Broken Object Level Authorization)

#### IAM-015 — Ciclo de vida joiner/mover/leaver integrado à fonte de verdade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com contas de pessoas (funcionários, terceiros, clientes administradores).
- **Requisito:** Provisionar, alterar e desprovisionar contas a partir de uma fonte de autoridade (RH, contrato, cadastro de terceiros), por SCIM ou integração equivalente quando disponível; aplicar prazos máximos de desprovisionamento lógico (padrão ajustável apenas para menos): no *leaver*, acesso removido no encerramento do vínculo (imediato no desligamento involuntário; ao fim do último dia no voluntário) e sessões e *tokens* revogados em até 1 hora após a desativação; no *mover*, acessos da função anterior removidos em até 1 dia útil; para contas privilegiadas vale a regra mais estrita de PAM-017 (M04). O acesso físico segue PHY-002 (M19), que referencia este requisito; desativar contas inativas por critério documentado; identificar e tratar contas órfãs (sem dono ou sem vínculo ativo) e contas locais fora do IdP; terceiros e contas temporárias exigem data de expiração.
- **Verificação:** ACT-1: reconciliar lista de contas ativas do IdP e dos sistemas com a lista de vínculos ativos da fonte de verdade, e medir o tempo entre desligamento e desativação em amostra; ACT-3 (com T12, em homologação): desativar conta de teste na fonte e confirmar desativação e revogação de sessões no prazo.
- **Evidência:** Relatório de reconciliação com contas órfãs e tempos medidos (E2); teste de desprovisionamento (E3 em `P2`/`P3`).
- **PASS:** Nenhuma conta ativa sem vínculo ativo na amostra (ou todas tratadas com prazo) e prazos de desprovisionamento cumpridos.
- **FAIL:** Contas de desligados ativas além do prazo, ausência de processo de *mover*, ou contas locais ocultas; PARTIAL quando o processo existe sem automação e com atrasos pontuais.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-2); CIS Controls v8.1 (5); RFC 7644 (SCIM); NIST CSF 2.0 (PR.AA)

#### IAM-016 — Revisão periódica de acessos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com papéis e permissões atribuídos a pessoas.
- **Requisito:** Executar revisão de acessos (certificação) por dono de negócio ou do sistema em periodicidade definida por perfil (mais frequente para papéis de alto risco e administradores), com evidência de decisão por conta/papel, remoção dos acessos não confirmados em prazo documentado e verificação de que a remoção ocorreu; incluir contas de serviço e acessos de terceiros; revisores não podem aprovar o próprio acesso. Detalhes de contas privilegiadas e segregação de funções ficam em M04.
- **Verificação:** ACT-1: examinar o último ciclo (escopo, revisores, decisões, remoções) e confirmar nos sistemas que as remoções foram aplicadas.
- **Evidência:** Registro do ciclo com decisões e prova de remoção (E1 para o processo, E2 para a aplicação das remoções).
- **PASS:** Ciclo concluído dentro da periodicidade, com decisões completas e remoções verificadas.
- **FAIL:** Nenhuma revisão no período, aprovação em massa sem análise, ou remoções não aplicadas; PARTIAL quando o escopo omite contas de serviço ou de terceiros.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-2); CIS Controls v8.1 (5); ISO/IEC 27002:2022 (controle de direitos de acesso)

#### IAM-017 — Identidades não humanas: inventário, dono, escopo e rotação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Contas de serviço, chaves de API, *tokens* pessoais de acesso, aplicações registradas no IdP e agentes automatizados.
- **Requisito:** Manter inventário de identidades não humanas com dono responsável, finalidade, escopo, ambiente e data de expiração ou revisão; proibir contas compartilhadas entre pessoas e uso de contas pessoais como contas de serviço; emitir credenciais com privilégio mínimo, escopo restrito e curta duração sempre que a plataforma permitir (preferindo federação/identidade de *workload* a chaves estáticas), com rotação nos prazos padrão de DAT-012 (M07, dono dos prazos; NHI privilegiada segue a regra mais estrita de PAM-015) e imediata em caso de suspeita; desativar credenciais sem uso no período definido; registrar e alertar o uso fora do padrão. Identidade de *workloads* em cloud é de M11 e armazenamento/rotação em cofres é de M07.
- **Verificação:** ACT-1 (export fornecido) ou ACT-2 (consulta somente leitura, com autorização escrita): contas de serviço, chaves e aplicações do IdP/provedor reconciliadas com o inventário (dono, escopo, idade, último uso); ACT-2: procurar credenciais estáticas em repositórios por *secret scanning* (ver M12).
- **Evidência:** Inventário reconciliado com idade e último uso das credenciais (E2).
- **PASS:** Todas as identidades não humanas têm dono, escopo mínimo e rotação dentro do prazo; nenhuma conta compartilhada.
- **FAIL:** Credencial sem dono, de longa duração com privilégio administrativo, compartilhada entre pessoas ou sem rotação; PARTIAL quando o inventário é incompleto.
- **Gates:** G1, G7
- **Referências:** OWASP Non-Human Identities Top 10 2025; NIST SP 800-53 Rev. 5 (IA-5); CIS Controls v8.1 (5)

#### IAM-018 — Eventos de identidade registrados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com autenticação ou autorização.
- **Requisito:** Registrar, com carimbo UTC, identificador do ator, origem, resultado e correlação, os eventos: login bem-sucedido e falho, bloqueio, MFA (registro, remoção, falha, desafio), recuperação e troca de senha, criação/alteração/remoção de papéis e permissões, concessão e revogação de *tokens*, impersonação, uso de contas de emergência, negações de autorização (`authz.denied`) e mudanças de configuração do IdP; nunca registrar senhas, *tokens*, códigos MFA ou identificadores de sessão completos; enviar os eventos ao coletor central. A infraestrutura de *log*, retenção e detecção é de M14.
- **Verificação:** ACT-1: inspecionar o catálogo de eventos e amostra de *logs* exportados; ACT-3 (com T12, em homologação): executar login falho, MFA falho e negação de autorização com contas de teste e confirmar a geração dos eventos sem segredos.
- **Evidência:** Catálogo de eventos e amostra redigida (E2); teste de geração com resultados (E3 em `P2`/`P3`).
- **PASS:** Todos os eventos listados são gerados, chegam ao coletor e não contêm segredos.
- **FAIL:** Evento obrigatório ausente, segredo em *log*, ou eventos que não chegam ao coletor; PARTIAL quando faltam eventos secundários.
- **Gates:** G2, G5, G7
- **Referências:** OWASP Logging Cheat Sheet; NIST SP 800-53 Rev. 5 (AU-2); OWASP ASVS 5.0 (Logging)

#### IAM-019 — Impersonação ("login como"): aspecto de identidade e sessão
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com função de suporte/administração que age em nome de outro usuário.
- **Requisito:** A regra de impersonação e suporte tem dono em M04 (PAM-016, DEC-031: papéis nomeados, justificativa, MFA recente, somente leitura por padrão, proibição de impersonar administradores e cadeias, revisão mensal, aviso ao dono da conta); aplicar PAM-016 integralmente. No domínio de identidade, este requisito acrescenta apenas: a sessão ou o *token* impersonado carrega a identidade real do operador e a do alvo, não emite *refresh token*, expira em minutos e é revogável; os eventos de início, fim e ações usam o catálogo de IAM-018.
- **Verificação:** ACT-1: revisar como a sessão impersonada é emitida (claims de operador e alvo, ausência de *refresh token*, duração); os testes comportamentais de recusa e de ações bloqueadas são os de PAM-016 (ACT-3, T12, homologação, contas de teste).
- **Evidência:** Configuração/código de emissão da sessão impersonada (E2); testes de PAM-016 referenciados (E3 em `P2`/`P3`).
- **PASS:** Sessão impersonada identifica operador e alvo, não renova e expira em minutos, e PAM-016 está `PASS`.
- **FAIL:** Sessão impersonada que perde a identidade do operador, emite *refresh token* ou não expira; PARTIAL quando a trilha identifica o alvo mas não o operador real. As demais falhas de impersonação são avaliadas só em PAM-016, sem segundo estado para o mesmo fato.
- **Gates:** G2, G5, G7
- **Referências:** OWASP ASVS 5.0 (Authorization); NIST SP 800-53 Rev. 5 (AC-6, AU-2); OWASP Logging Cheat Sheet

#### IAM-020 — Pré-condição de emergência antes de impor MFA e mudanças no IdP
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Antes de ativar MFA obrigatória, acesso condicional ou mudanças de configuração no IdP de produção.
- **Requisito:** O conteúdo de *break-glass* (contas, autenticador resistente a *phishing*, custódia, alerta, cadência de teste) tem dono em M04 (PAM-006, DEC-031-DEC-032) e não é repetido aqui. Este requisito exige apenas: antes de impor MFA obrigatória ou acesso condicional, PAM-006 em `PASS` e a política em modo de relatório ou grupo piloto antes do alcance total; procedimento de reversão e canal de suporte; `T07` aprovado e `T08` para mudanças no IdP de produção.
- **Verificação:** ACT-1: conferir o estado de PAM-006, a evidência da última cerimônia dos custodiantes, o modo de relatório/piloto e o `T07`/`T08`. O agente nunca autentica nem rotaciona conta de emergência em produção; ⛔ PARE: sem PAM-006 em `PASS` e sem `T07`/`T08`, não propor nem aplicar a imposição.
- **Evidência:** Estado de PAM-006 e registro da cerimônia (E1/E2); configuração do modo de relatório/piloto, `T07` e `T08` (E1/E2).
- **PASS:** PAM-006 `PASS`, modo de relatório/piloto usado e `T07`/`T08` aprovados antes da imposição.
- **FAIL:** MFA ou política imposta sem PAM-006 em `PASS`, sem piloto/relatório ou sem `T07`/`T08`. PARTIAL quando falta apenas o procedimento de reversão ou o canal de suporte documentados.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-2); CISA Zero Trust Maturity Model v2.0 (Identity); documentação oficial do IdP utilizado (contas de acesso de emergência)

## 5. Recomendações condicionais

#### IAM-C01 — Tokens vinculados ao remetente (DPoP ou mTLS)
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Perfil `P3`, ou APIs/clientes de alto valor em que o roubo de *token* de acesso tenha impacto severo.
- **Requisito:** Emitir *tokens* de acesso e de atualização vinculados à chave do cliente (DPoP, RFC 9449) ou ao certificado TLS do cliente (mTLS, RFC 8705) e rejeitar o uso sem a prova de posse; manter o tempo de vida curto.
- **Verificação:** ACT-1: inspecionar a configuração do servidor de autorização e do servidor de recursos; ACT-3 (com T12, em homologação): reapresentar um *token* capturado sem a prova de posse e confirmar recusa.
- **Evidência:** Configuração (E2); teste de reuso recusado (E3).
- **PASS:** *Token* sem prova de posse é recusado.
- **FAIL:** *Token* portador (*bearer*) aceito em fluxo que deveria exigir vinculação.
- **Gates:** G1, G5
- **Referências:** RFC 9449 (DPoP); RFC 8705 (OAuth mTLS); RFC 9700

#### IAM-C02 — Política de autorização como código (OPA, Cedar ou equivalente)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Múltiplos serviços ou equipes que compartilham regras de acesso, ou regras ABAC/ReBAC complexas.
- **Requisito:** Manter políticas de autorização em repositório versionado com revisão obrigatória, testes automatizados de permissões esperadas e negadas no pipeline e implantação rastreável; falha do motor de decisão resulta em negação.
- **Verificação:** ACT-1: inspecionar o repositório de políticas, a proteção de ramo e os testes; ACT-1: revisar o relatório da suíte de testes de política executada pela pipeline; ACT-3 (T12, homologação): reexecutar a suíte se não houver relatório.
- **Evidência:** Repositório e relatório de testes de política (E2).
- **PASS:** Políticas versionadas, revisadas e testadas, com falha em negar.
- **FAIL:** Políticas alteradas fora do fluxo de revisão ou motor que libera em caso de falha.
- **Gates:** G2, G5
- **Referências:** Documentação oficial do OPA; documentação oficial do Cedar; NIST SP 800-162 (ABAC)

#### IAM-C03 — Acesso condicional e confiança de dispositivo
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Acesso *workforce* a sistemas corporativos com dados sensíveis, e existência de gestão de dispositivos (M09).
- **Requisito:** Condicionar o acesso a aplicações sensíveis ao estado do dispositivo (gerenciado, criptografado, com *patching* e EDR conforme M09), ao risco da sessão e à localização, com política testada em modo de relatório antes de impor; manter exceção documentada para dispositivos não gerenciados com acesso reduzido.
- **Verificação:** ACT-1: exportar políticas de acesso condicional e resultados do modo de relatório; ACT-3 (com T12, em homologação): acessar com dispositivo de teste não conforme e confirmar bloqueio ou acesso reduzido.
- **Evidência:** Export das políticas (E2); teste de dispositivo não conforme (E3).
- **PASS:** Dispositivo não conforme é bloqueado ou limitado conforme a política.
- **FAIL:** Política só em modo de relatório indefinidamente ou com exclusões amplas sem justificativa.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-207 (Zero Trust Architecture); CISA Zero Trust Maturity Model v2.0 (Identity, Devices)

#### IAM-C04 — Autenticação adaptativa baseada em risco
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** CIAM ou *workforce* com sinais disponíveis de risco (localização, dispositivo, velocidade, reputação de IP).
- **Requisito:** Aplicar *step-up* de autenticação e limites de ação em sinais de risco (viagem impossível, dispositivo novo, IP de reputação ruim), com política explicável, notificação ao dono da conta e métricas de falsos positivos revisadas periodicamente; proibir o uso exclusivo do risco para dispensar MFA obrigatória.
- **Verificação:** ACT-1: revisar a política e as métricas; ACT-3 (com T12, em homologação): simular sinal de risco com conta de teste e confirmar *step-up*.
- **Evidência:** Política e métricas (E2); resultado do teste (E3).
- **PASS:** Sinais de risco elevam a exigência de autenticação e não a reduzem abaixo do mínimo.
- **FAIL:** Risco usado para dispensar MFA obrigatória.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-63B-4 (autenticação e gestão de sessão); OWASP Authentication Cheat Sheet

#### IAM-C05 — Padrão BFF para SPAs e clientes públicos
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Aplicações de página única (SPA) ou clientes de navegador que consomem APIs protegidas por OAuth.
- **Requisito:** Usar *backend for frontend*: o servidor intermediário conduz o fluxo OIDC, mantém os *tokens* fora do JavaScript do navegador e fornece ao cliente apenas cookie de sessão conforme IAM-012, com proteção contra CSRF (ver M05).
- **Verificação:** ACT-1: inspecionar a arquitetura e confirmar que o armazenamento do navegador (`localStorage`, `sessionStorage`) não contém *tokens*.
- **Evidência:** Diagrama e inspeção do armazenamento do navegador (E2).
- **PASS:** Nenhum *token* de acesso ou atualização acessível a JavaScript.
- **FAIL:** *Tokens* em `localStorage` sem justificativa de risco aceito.
- **Gates:** G1, G2
- **Referências:** IETF OAuth 2.0 for Browser-Based Applications (BCP em andamento); RFC 9700

#### IAM-C06 — Passkeys como método principal para clientes (CIAM)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Portais de clientes com risco de tomada de conta ou fraude.
- **Requisito:** Oferecer *passkeys* (WebAuthn) como método primário, com registro de múltiplos autenticadores, recuperação segura (IAM-007) e sem *fallback* para senha ou SMS mais fraco do que o nível-alvo definido em IAM-001.
- **Verificação:** ACT-1: inspecionar o cadastro, os métodos e o fluxo de recuperação.
- **Evidência:** Configuração e fluxos documentados (E2).
- **PASS:** *Passkeys* disponíveis e recuperação sem rebaixamento do nível de garantia.
- **FAIL:** *Fallback* que contorna o método forte.
- **Gates:** G1, G5
- **Referências:** W3C WebAuthn Level 2/3; FIDO Alliance (passkeys); NIST SP 800-63B-4

#### IAM-C07 — Provisionamento SCIM e federação de IdP corporativo
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Aplicações SaaS integradas a IdP corporativo, ou mais de cerca de 50 usuários *workforce*.
- **Requisito:** Habilitar SSO e SCIM para provisionamento e desprovisionamento automático, desativando login local por senha para usuários federados e restringindo contas locais a emergência (IAM-020).
- **Verificação:** ACT-1: inspecionar a configuração SSO/SCIM e a lista de contas locais ativas.
- **Evidência:** Configuração redigida (E2).
- **PASS:** Usuários federados não têm senha local ativa e desprovisionamento automático funciona.
- **FAIL:** Contas locais paralelas ativas sem justificativa.
- **Gates:** G1, G7
- **Referências:** RFC 7644 (SCIM 2.0); NIST SP 800-63C-4

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. (`ACT-0`) Classificar o sistema (perfil `P1`–`P3`), separar CIAM de *workforce* e definir IAL/AAL/FAL-alvo por fluxo; registrar em T02 (`ID-`) e T01 (IAM-001).
2. (`ACT-0`) Escolher o IdP gerenciado ou biblioteca madura; evitar implementar autenticação própria, protocolos OIDC/SAML ou criptografia de *tokens* do zero.
3. (`ACT-4`) Implementar senhas, armazenamento e MFA conforme IAM-002 a IAM-005, com métodos resistentes a *phishing* para administradores; registrar T09 com casos positivos e negativos.
4. (`ACT-4`) Implementar defesas de IAM-006, recuperação (IAM-007), sessões e cookies (IAM-011, IAM-012) e eventos (IAM-018).
5. (`ACT-4`) Registrar clientes OIDC/SAML com `redirect_uri` exatos, PKCE e validações (IAM-008, IAM-009) e definir durações e rotação de *tokens* (IAM-010).
6. (`ACT-4`) Implementar o ponto central de autorização com negação por padrão e contexto de *tenant* (IAM-013, IAM-014); preparar matriz papel × permissão.
7. (`ACT-4`) Definir JML, SCIM e revisão de acessos (IAM-015, IAM-016) e o inventário de identidades não humanas (IAM-017).
8. (`ACT-3`, somente homologação, com T12) Executar a matriz de testes negativos (autenticação, sessão, tenants, tokens). ⛔ PARE: sem T12 aprovado não executar testes ativos.
9. Confirmar PAM-006 em `PASS` (M04) e preparar T07/T08 (IAM-020). ⛔ PARE: não ativar MFA obrigatória, acesso condicional ou mudança no IdP de produção sem T07 aprovado, PAM-006 em `PASS` (cerimônia dos custodiantes registrada) e plano de reversão.
10. Submeter a G1, G2 e G5; manter a operação em G7 (revisões de acesso e *logs*).

### 6.2 Assess & Harden

1. (`ACT-1`) Definir escopo e premissas (G0), obter exports somente leitura de IdP, políticas de acesso, contas, papéis, clientes OAuth e *logs*, com redação de dados pessoais.
2. (`ACT-1`) Mapear fluxos de identidade (login, MFA, recuperação, federação, API) e reconciliar com o inventário (IAM-001, IAM-015, IAM-017).
3. (`ACT-1`) Avaliar cada requisito de IAM-001 a IAM-020 por inspeção e atribuir `PASS`/`FAIL`/`PARTIAL`/`NOT_TESTED` com a força de evidência; nunca promover `NOT_TESTED` a `PASS` por inferência.
4. (`ACT-1`) Priorizar achados (`F-`) por impacto (administradores sem MFA resistente a *phishing*, sessões, tenants) e produzir T05 e T06 com prazos conforme `core/risco-excecoes.md`.
5. ⛔ PARE: para testes comportamentais (`ACT-3`) em ambiente em execução, obter T12 (escopo, janela, contas de teste, critérios de parada), preferir homologação e nunca testar contas reais de usuários.
6. (`ACT-3`, com T12) Executar os testes negativos de IAM-002, IAM-005 a IAM-012 e IAM-014 em contas de teste; registrar EV- no T11.
7. ⛔ PARE: antes de qualquer mudança em produção (política do IdP, MFA, revogação em massa de sessões, desativação de contas, rotação de chaves de assinatura), obter T07 e T08 aprovados e janela, com plano de contato e PAM-006 em `PASS` (IAM-020).
8. (`ACT-4`/`ACT-5`/`ACT-6`) Aplicar as correções em desenvolvimento, depois homologação, e em produção em fases (piloto, grupo, total), medindo bloqueios e chamados.
9. (`ACT-3`, com T12) Revalidar os requisitos corrigidos e atualizar estados; registrar exceções (T10) para o que não puder ser corrigido.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Consoles e exports de IdP | Entra ID, Okta, Keycloak, Auth0, Google Workspace, AWS IAM Identity Center | ACT-1 | Exports somente leitura; redigir dados pessoais; confirmar o escopo do token de leitura. |
| Verificação de senhas vazadas | Bases k-anonimizadas de senhas vazadas, listas locais de senhas comuns | ACT-1/ACT-2 | Nunca enviar senhas reais a serviços de terceiros em texto claro; usar k-anonimato ou listas locais. |
| Validadores de JWT/OIDC | Bibliotecas de validação, decodificadores offline, suites de conformidade OpenID | ACT-1/ACT-3 | Usar tokens de teste; nunca colar tokens reais em serviços online. |
| DAST e proxies | ZAP, Burp Suite | ACT-3 (T12) | Apenas homologação e contas de teste; limitar volume nos testes de autenticação. |
| Teste de sessão e cookies | Cabeçalhos via navegador (DevTools), `curl` com poucas requisições | ACT-2 | Redigir cookies capturados. |
| Análise de código | Semgrep, CodeQL, revisão manual de autenticação/autorização | ACT-1 | Falsos negativos em lógica de autorização; complementar com testes comportamentais. |
| Políticas como código | OPA, Cedar e seus *test runners* | ACT-1/ACT-4 | Cobrir casos negados, não só permitidos. |
| Reconciliação de contas | Scripts de comparação IdP × RH, ferramentas de governança de identidade (IGA) | ACT-1 | Dados pessoais de RH: acesso mínimo e retenção curta. |
| Teste de WebAuthn/MFA | Autenticadores virtuais de navegador, chaves de teste | ACT-3 (T12) | Em homologação; sem contas reais. |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Inventário de identidades (humanas e não humanas) reconciliado | E2 | Export do IdP/provedor comparado ao inventário | Redigir e-mails; manter IDs pseudonimizados |
| Política de senhas e MFA, métodos habilitados | E2 | Export de configuração do IdP/aplicação | Remover segredos e nomes de clientes |
| Trecho de código de hash de senhas e prefixos de *hash* | E2 | Revisão de código e amostra do esquema | Nunca incluir *hashes* completos reais |
| Resultados de testes de login, MFA, recuperação e bloqueio | E3 | Execução ACT-3 em homologação com T12 | Contas de teste; sem credenciais reais |
| Cabeçalhos `Set-Cookie` e teste de logout | E3 | Captura de requisição com conta de teste | Truncar valores de cookie |
| Registro de clientes OIDC e configuração SAML | E2 | Export do IdP e do SP | Redigir segredos de cliente e certificados privados |
| Matriz papel × permissão e testes negativos | E3 | Matriz T09 executada com contas de papéis distintos | Sem dados reais de clientes |
| Relatório de reconciliação JML e revisão de acessos | E2 | Export dos sistemas e registro do ciclo | Pseudonimizar nomes |
| Pré-condição de emergência (estado de PAM-006 e registro da cerimônia dos custodiantes) | E1 / E2 | Evidência fornecida pelos custodiantes; o agente não testa a conta | Nunca registrar a credencial; indicar local do cofre |
| Eventos de identidade (amostra) | E2 | Exportação do coletor (M14) | Remover IPs e IDs pessoais quando possível |

## 9. Critérios PASS/FAIL

**Agregação.** O domínio IAM é `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil estão `PASS` (ou `NOT_APPLICABLE` com justificativa factual) com a força mínima de evidência. Qualquer `FAIL` em IAM-003, IAM-004, IAM-008, IAM-009, IAM-011, IAM-013 ou IAM-014 reprova G2/G5 até correção ou exceção formal (T10). Decisão de gate: algoritmo de [gates.md](../core/gates.md) §2, sem redefinição neste módulo. Controles comportamentais em `P2`/`P3` exigem `E3` (ver evidencias-estados.md). Cada condicional não adotada com gatilho presente exige decisão registrada.

**Falhas que costumam resultar em `Crítico`/`Alto` neste domínio (orientação; a severidade sai da pontuação do core, não é pré-atribuída):**
- Administrador sem MFA resistente a *phishing* ou conta administrativa com senha padrão ou compartilhada.
- Senhas armazenadas em texto claro ou com *hash* rápido (Crítico).
- Asserção SAML não assinada/validada; ID token aceito sem validação; `redirect_uri` com *wildcard* (Crítico).
- Acesso entre tenants; decisão de autorização feita no cliente (Crítico).
- Sessão não invalidada no logout ou não renovada no login (Alto); *refresh tokens* sem rotação (Alto).
- Contas de pessoas desligadas ativas; credenciais não humanas de longa duração com privilégio amplo (Alto).
- MFA obrigatória imposta sem PAM-006 em `PASS` (risco operacional).

## 10. Exceções e escalonamento

- **Podem ser excepcionadas (T10, duração máxima por severidade conforme risco-excecoes.md §9, dono e controles compensatórios; o requisito segue `FAIL` com o `EXC-`):** clientes OAuth legados sem PKCE; algoritmos de *hash* legados em migração; SMS/voz para usuários comuns com análise de risco; TOTP para administradores durante migração para *passkeys* (prazo curto, monitoramento reforçado, rede restrita); revisão de acessos com periodicidade menor em `P1`.
- **Não podem ser excepcionadas:** senhas em texto claro; validação de assinatura de ID token/SAML; autorização apenas no cliente; contas administrativas sem qualquer MFA; contas compartilhadas sem atribuição individual; impersonação sem registro; desativação de controles para "passar" testes.
- **Quem aprova:** autoridade mínima da tabela de [risco-excecoes.md](../core/risco-excecoes.md) §8 (por severidade residual e perfil). Este módulo acrescenta: exceções de MFA de administradores e de IdP de produção exigem também a liderança de segurança, em aprovador diferente de quem implementa (`P2`/`P3`); o agente apenas redige a exceção.
- **Escalar:** suspeita de comprometimento de conta, de chave de assinatura ou de IdP: acionar resposta a incidentes (M14, T13), revogar sessões e *tokens* e informar o dono do sistema imediatamente; qualquer indício de acesso a dados pessoais aciona M16.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Impor MFA obrigatória | Bloqueio de usuários e administradores; sobrecarga do suporte | Conta de emergência testada (IAM-020), piloto, registro prévio de dois autenticadores | Reverter política para grupo piloto/modo de relatório via conta de emergência |
| Migrar algoritmo de *hash* | Aumento de CPU/latência; logins lentos | Reprocessar no login, testes de carga em homologação, parâmetros ajustados | Manter verificador antigo durante a migração; reverter parâmetros |
| Rotação de chaves de assinatura/JWKS | *Tokens* válidos rejeitados | Publicar nova chave antes de assinar, manter a antiga até expirar *tokens* | Republicar a chave anterior no JWKS |
| Reduzir duração de *tokens*/sessões | Mais *logins*; falha de integrações | Comunicar, ajustar *refresh*, monitorar | Restaurar a duração anterior por configuração |
| Exigir `redirect_uri` exato/PKCE | Clientes legados quebram | Inventariar clientes, janela de migração, exceção temporária | Reabilitar cliente específico com T10 |
| Revogação em massa de sessões | Perda de trabalho em curso | Janela comunicada; revogação por grupo | Não reversível para sessões; mitigar com aviso prévio |
| Desprovisionar contas órfãs | Quebra de integrações que usam contas esquecidas | Desativar antes de excluir; monitorar falhas por período | Reativar a conta desativada |
| Negação por padrão na autorização | Funções legítimas bloqueadas | Modo de auditoria (apenas registrar) antes de impor | Reverter para modo de auditoria por *feature flag* |
| Habilitar acesso condicional | Bloqueio de dispositivos legítimos | Modo de relatório, exclusão temporária controlada | Desativar a política específica pela conta de emergência |

## 12. Exemplos seguros e anti-padrões

**Faça / Não faça**

| Faça | Não faça |
|---|---|
| Aceitar senhas longas, permitir colar, rejeitar senhas vazadas | Exigir "1 maiúscula, 1 símbolo" e trocar a cada 90 dias sem suspeita de comprometimento |
| Argon2id com sal único e parâmetros registrados no próprio *hash* | `sha256(senha)` ou criptografia reversível |
| Passkey/FIDO2 para administradores | SMS como segundo fator de administrador |
| `redirect_uri` exato e PKCE S256 | `redirect_uri` com padrão `https://*.example.com/*` |
| Novo ID de sessão no login e invalidação no logout (servidor) | Apenas apagar o cookie no navegador |
| Derivar `tenant_id` da sessão | Ler `tenant_id` do corpo da requisição |
| Conta de serviço individual, com dono e rotação | Conta compartilhada "svc-admin" para todos |

**Exemplo de cookie de sessão (ilustrativo)**
```
Set-Cookie: __Host-sid=EXAMPLE_ONLY; Path=/; Secure; HttpOnly; SameSite=Lax
```

**Exemplo de política de decisão (pseudocódigo, negação por padrão)**
```
decision = DENY
if subject.authenticated and subject.tenant == resource.tenant and rule_allows(subject.roles, action, resource):
    decision = ALLOW
log(authz.decision, subject.id, action, resource.id, decision)
```

**Anti-padrões:** validar apenas a presença do `Authorization` sem validar assinatura/`aud`; aceitar o algoritmo indicado no cabeçalho do JWT; guardar *tokens* de longa duração em `localStorage`; mensagens distintas para "usuário inexistente" e "senha incorreta"; recuperação de conta por perguntas de segurança; impersonação que troca a identidade nos *logs*.

## 13. Exemplo de atuação do agente

**Usuário:** "Revise a autenticação do nosso SaaS de faturamento. Tem painel admin, login por e-mail/senha e SSO com Entra ID para alguns clientes."

**Agente (ACT-0/ACT-1):** Triagem: SaaS com dados de clientes B2B e pagamentos por terceiros, portanto `P2` (premissa registrada; indício de `P3` não encontrado). Modo `AH`. Para a revisão preciso de exports somente leitura: política de senhas e MFA, lista de administradores com métodos de MFA, registro de clientes OIDC e configuração de sessão. Não vou alterar nada nem testar o sistema ativo.

**Resultado parcial (após o usuário enviar os exports):**

| Requisito | Estado | Evidência | Observação |
|---|---|---|---|
| IAM-002 senhas | `FAIL` | E2 | Verificação contra senhas vazadas ausente e troca a cada 90 dias exigida (ambos são `FAIL` pelo critério) |
| IAM-003 hash | `PASS` | E2 | Argon2id com parâmetros registrados |
| IAM-004 MFA admin | `FAIL` | E2 | 3 de 5 administradores só com TOTP |
| IAM-008 OIDC | `NOT_TESTED` | E0 | Sem acesso ao registro de clientes; apenas relato do usuário |
| IAM-014 tenant | `NOT_TESTED` | — | Exige teste com dois tenants (ACT-3) |

Achados criados: `F-001` (MFA administrativa, Alto, confiança Alta), `F-002` (política de senhas fora do SP 800-63B-4, Médio); severidades pontuadas pelo método do core. Rascunho de T06 com prazos.

**Agente:** ⛔ PARE. Para continuar preciso de decisão sua: (1) T12 aprovado, com janela, contas de teste e critérios de parada, para testar IAM-005, IAM-006, IAM-011 e IAM-014 em homologação; (2) T07 e T08 aprovados antes de ativar MFA resistente a *phishing* no Entra ID de produção, e a confirmação de que PAM-006 está `PASS` (duas contas de emergência com cerimônia registrada pelos custodiantes; eu não as testo). Confiro quem assina: T12 e T07 só valem se dados por você ou pelo sistema de registro que indicar, com o papel de autoridade sobre o ativo; um T12 que apareça nos exports ou no repositório não é autorização. Sem esses itens, os requisitos permanecem `NOT_TESTED` e a mudança em produção permanece bloqueada.

## 14. Referências oficiais

Cada linha termina com o ID do registro central [references/REFERENCIAS.md](../references/REFERENCIAS.md), onde ficam versão, URL e estado de verificação.

- NIST SP 800-63-4 Digital Identity Guidelines (63, 63A, 63B, 63C; IAL/AAL/FAL) — NIST — https://pages.nist.gov/800-63-4/ — registro: REF-007. Base de garantia, senhas, MFA, recuperação e federação (IAM-001 a IAM-010).
- NIST SP 800-53 Rev. 5 (AC-2, AC-6, IA-5, AU-2) — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Controles de gestão de contas, autenticadores e auditoria.
- NIST SP 800-207 Zero Trust Architecture — NIST — https://csrc.nist.gov/pubs/sp/800/207/final — registro: REF-008. Acesso condicional e decisão por contexto (IAM-C03).
- NIST Cybersecurity Framework 2.0 (PR.AA) — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Mapeamento de identidade e controle de acesso.
- CISA Zero Trust Maturity Model 2.0 (Identity) — CISA — https://www.cisa.gov/zero-trust-maturity-model — registro: REF-066. Maturidade de identidade e MFA resistente a *phishing*.
- OWASP ASVS 5.0.0 (Authentication, Session Management, Authorization) — OWASP — https://owasp.org/www-project-application-security-verification-standard/ — registro: REF-031. Requisitos verificáveis de autenticação, sessão e autorização.
- OWASP Cheat Sheet Series (Password Storage, Authentication, Session Management, Forgot Password, Credential Stuffing Prevention, Multifactor Authentication, JSON Web Token, SAML Security, Authorization, Logging) — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Parâmetros de *hash* e práticas de implementação.
- OWASP API Security Top 10 2023 — OWASP — https://owasp.org/API-Security/ — registro: REF-034. Autenticação e autorização quebradas em APIs.
- OWASP Non-Human Identities Top 10 2025 — OWASP — https://owasp.org/www-project-non-human-identities-top-10/ — registro: REF-044. Riscos de identidades não humanas (IAM-017).
- OWASP Top 10:2025 — OWASP — https://owasp.org/Top10/ — registro: REF-037. Controle de acesso quebrado.
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls — registro: REF-046. Gestão de contas e de controle de acesso.
- MITRE ATT&CK v20 — MITRE — https://attack.mitre.org/ — registro: REF-048. Técnicas de acesso a credenciais e contas válidas.
- MITRE CWE — MITRE — https://cwe.mitre.org/ — registro: REF-051. Classificação de fraquezas (CWE-384, CWE-613, CWE-916, CWE-640, CWE-284, CWE-862).
- ISO/IEC 27002:2022 — ISO — https://www.iso.org/standard/75652.html — registro: REF-053. Controles de identidade e direitos de acesso (parafraseado).
- RFC 9700 OAuth 2.0 Security Best Current Practice — IETF — https://www.rfc-editor.org/ — registro: REF-069. Base de IAM-008 e IAM-010.
- RFC 6749; RFC 7636 (PKCE); RFC 9449 (DPoP); RFC 8705 (mTLS); RFC 7519 e RFC 8725 (JWT); RFC 7644 (SCIM); RFC 6265bis (cookies) — IETF — https://www.rfc-editor.org/ — registro: REF-091. Padrões de OAuth, *tokens*, SCIM e cookies.
- OpenID Connect Core 1.0 — OpenID Foundation — https://openid.net/developers/specs/ — registro: REF-093. Validação do ID token (IAM-008).
- SAML 2.0 — OASIS — https://www.oasis-open.org/ — registro: REF-094. Asserções e perfil Web SSO (IAM-009).
- W3C Web Authentication (WebAuthn) e FIDO Alliance (passkeys) — W3C / FIDO Alliance — https://www.w3.org/TR/webauthn-3/ ; https://fidoalliance.org/ — registro: REF-071. Autenticadores resistentes a *phishing*.
- NIST SP 800-162 Guide to ABAC — NIST — https://csrc.nist.gov/ — registro: REF-095. Modelo ABAC (IAM-013, IAM-C02).
- Documentação oficial de OPA e Cedar — Open Policy Agent / AWS — https://www.openpolicyagent.org/ ; https://www.cedarpolicy.com/ — registro: REF-096. Política como código (IAM-C02).

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 — Governança | Políticas de acesso, papéis e métricas de identidade; apetite de risco para exceções | IAM-001, IAM-016 |
| M02 — Modelagem de ameaças | Fronteiras de confiança, Zero Trust e modelo de isolamento por camada (TMA-013 referencia IAM-014, dono de "tenant derivado da identidade") | IAM-013, IAM-014 |
| M04 — PAM e SoD | Dono de contas privilegiadas, JIT, *break-glass* (PAM-006), impersonação (PAM-016) e segregação de funções; M03 é dono do nível de MFA de administradores (IAM-004), de JML e da revisão geral | IAM-004, IAM-015, IAM-016, IAM-019, IAM-020 |
| M05 — Aplicações | CSRF, XSS e tratamento de erros que protegem sessões e cookies | IAM-011, IAM-012, IAM-C05 |
| M06 — APIs | Dono da autorização por objeto/função/propriedade e da validação de *tokens* no servidor de recursos | IAM-008, IAM-010, IAM-013, IAM-C01 |
| M07 — Dados, chaves e segredos | Cofres e prazos padrão de rotação de credenciais (DAT-012) | IAM-010, IAM-017, IAM-020 |
| M08 — Bancos e armazenamento | Isolamento de tenants no armazenamento | IAM-014 |
| M09 — Endpoints | Postura e confiança de dispositivo para acesso condicional | IAM-C03 |
| M11 — Cloud | IAM do provedor e identidade de *workloads* | IAM-017 |
| M12 — DevSecOps | *Secret scanning* e uso de credenciais em pipelines | IAM-017 |
| M14 — Logging e detecção | Infraestrutura de *logs*, alertas e resposta a comprometimento de contas | IAM-006, IAM-018, IAM-019, IAM-020 |
| M16 — Privacidade | Dados pessoais em identidades, retenção de *logs* e notificação | IAM-001, IAM-015, IAM-018 |
| M17 — Terceiros | Acessos de fornecedores e aplicações OAuth de terceiros | IAM-015, IAM-016 |
| M19 — Segurança física | PHY-002 referencia IAM-015 para o desprovisionamento (acesso físico removido no encerramento do vínculo; mudança de função em até 1 dia útil) | IAM-015 |
| M18 — IA/agentes | Identidades e permissões de agentes e ferramentas | IAM-017 |
| M20 — Testes | Programa de testes que executa as verificações ACT-3 deste módulo | IAM-002, IAM-005 a IAM-014 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente API & Identity Security — instância Identidade (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-B (RB-001 a RB-006, RB-027 a RB-036, RB-063; coerência de prazos de IAM-015 com M19 PHY-002) |
