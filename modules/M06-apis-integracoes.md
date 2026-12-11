# M06 — Segurança de APIs e integrações

| Campo | Valor |
|---|---|
| ID | M06 |
| Código de requisitos | API |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: API & Identity Security |
| Autor | Subagente API & Identity Security — instância APIs (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Inventário, contrato, autenticação no servidor de recursos, autorização por objeto/função/propriedade, limites de consumo, GraphQL, gRPC, WebSockets, webhooks, CORS, serviço-a-serviço e consumo de APIs de terceiros |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), M03, M05, M10, M14 |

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

**Objetivo.** Garantir que toda interface programática (REST, GraphQL, gRPC, WebSocket, webhooks, filas/eventos expostos, APIs internas e de parceiros) seja inventariada, descrita por contrato, autenticada, autorizada por objeto, função e propriedade, limitada em consumo e testada, e que o consumo de APIs de terceiros trate as respostas como entrada não confiável.

**Cobre:** inventário e especificação (OpenAPI/AsyncAPI/proto) como fonte de verdade; APIs sombra e zumbi; versionamento e descontinuação; validação de esquema de requisição e resposta; validação de *tokens* no servidor de recursos; autorização por objeto/função/propriedade em cada *handler*; limites de consumo; GraphQL, gRPC e WebSockets; *webhooks* (entrada e saída); CORS; autenticação serviço-a-serviço; *gateways*; erros sem vazamento; proteção de fluxos sensíveis contra automação; testes de API.

**Não cobre (módulo dono):**
- Emissão de *tokens*, fluxos OAuth/OIDC, sessões, MFA e o modelo de autorização (RBAC/ABAC/ReBAC): M03.
- Injeções, XSS, CSRF, SSRF em código, desserialização, *upload*, cabeçalhos HTTP de segurança e tratamento geral de erros na aplicação: M05 (aqui só o que é específico de API).
- TLS, WAF, DDoS, DNS e segmentação: M10. Gestão de segredos e chaves (inclui o armazenamento do segredo de *webhook*): M07. Infraestrutura de *logs*, detecção e resposta: M14. Programa de testes (SAST/DAST/*pentest*): M20. Fornecedores como entidade contratual: M17.

**Sistemas abrangidos:** APIs públicas, privadas, de parceiros e internas (leste-oeste); *backends* de aplicações web/móveis; funções *serverless* expostas; integrações B2B; consumidores de APIs de terceiros.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Acesso a objeto de outro usuário/tenant (BOLA/IDOR) | Trocar `/orders/1001` por `/orders/1002` e ler pedido alheio | Vazamento e adulteração de dados | API-005, API-019 |
| Autenticação quebrada | JWT aceito com `alg=none`, sem `aud`, ou chave de API como único fator em operação de saque | Tomada de conta, fraude | API-003, API-004, API-017 |
| Exposição excessiva e atribuição em massa de propriedades | Resposta devolve `password_hash`; `PATCH` aceita `"role":"admin"` | Escalada de privilégio, vazamento | API-007, API-008 |
| Consumo irrestrito de recursos | Consulta GraphQL aninhada, página de 1 milhão de itens, SMS/OTP em *loop* | Indisponibilidade, custo | API-011, API-012 |
| Acesso a função sem autorização (BFLA) | Usuário comum chama `DELETE /admin/users/{id}` | Escalada de privilégio | API-006 |
| Abuso de fluxo sensível de negócio | *Bot* compra todo o estoque, cria contas em massa | Perda financeira | API-013 |
| SSRF | Campo `callback_url` aponta para metadados de nuvem ou rede interna | Roubo de credenciais, pivô | API-014 |
| Configuração insegura | CORS `*` com credenciais, *stack trace* em erro, métodos HTTP extras | Vazamento, execução cross-origin | API-010, API-015 |
| Inventário inadequado (sombra/zumbi) | `/v1` esquecida sem correções; *endpoint* de *debug* em produção | Superfície invisível | API-001, API-002, API-016 |
| Consumo inseguro de APIs de terceiros | Resposta de parceiro inserida em consulta SQL sem validação | Injeção, corrupção de dados | API-018 |
| Falsificação e repetição de *webhook* | Evento "pagamento aprovado" forjado ou reenviado | Fraude | API-020 |
| Impersonação serviço-a-serviço | Serviço interno aceita chamadas sem identidade de *workload* | Movimento lateral | API-017 |
| Evasão do *gateway* | Chamada direta ao *backend* ignora autenticação e limites | Perda de controles | API-016 |
| Falta de visibilidade | Negações de autorização sem registro | Ataque não detectado | API-021 |

### 2.1 Correspondência com o OWASP API Security Top 10 2023

| Item OWASP (2023) | Requisitos API-NNN |
|---|---|
| API1 — Broken Object Level Authorization | API-005, API-019, API-021 |
| API2 — Broken Authentication | API-003, API-004, API-017 |
| API3 — Broken Object Property Level Authorization (inclui exposição excessiva e *mass assignment*) | API-007, API-008, API-010 |
| API4 — Unrestricted Resource Consumption | API-011, API-012, API-C01 |
| API5 — Broken Function Level Authorization | API-006, API-004 |
| API6 — Unrestricted Access to Sensitive Business Flows | API-013 |
| API7 — Server Side Request Forgery | API-014, API-C04 |
| API8 — Security Misconfiguration | API-009, API-010, API-015, API-016, API-C02, API-C03 |
| API9 — Improper Inventory Management | API-001, API-002, API-016 |
| API10 — Unsafe Consumption of APIs | API-018, API-020 |

Testes (API-022) e *logs* (API-021) são transversais aos dez itens.

## 3. Critérios de aplicabilidade

- **Aplica-se** quando o sistema expõe ou consome qualquer interface programática, inclusive APIs internas e *backends* de aplicativos móveis/SPA.
- **`NOT_APPLICABLE`** apenas com justificativa factual, por exemplo: "o sistema é um *job* em lote sem *listener* de rede e sem consumo de APIs externas (verificado por inspeção do manifesto de implantação e do código de entrada)". "Só usuários internos usam" não é justificativa. Requisitos de GraphQL, gRPC, WebSocket e *webhooks* são `NOT_APPLICABLE` quando o protocolo não é usado (comprovado no inventário, API-001).
- **Profundidade por perfil:**
  - `P1`: inventário simples (planilha ou a própria especificação no repositório) com reconciliação rota×especificação a cada *release*, registrada (CI bloqueante a partir de `P2`), autenticação e autorização por objeto em cada *handler*, validação de esquema, limites básicos, CORS restrito, erros genéricos. Controles fundamentais valem em `P1`.
  - `P2`: acrescenta *gateway* ou camada equivalente, limites por identidade, DTOs de resposta verificados por teste, testes de autorização negativos (`E3`) no pipeline, *logs* de negação e proteção de fluxos sensíveis.
  - `P3`: acrescenta mTLS/identidade de *workload* entre serviços, *fuzzing* baseado em esquema por *release*, detecção de APIs sombra por tráfego, revisão independente de autorização e quotas por contrato de parceiro.
- **Modos:** `SB` define o contrato e a autorização antes do código; `AH` descobre o inventário real (incluindo o que não está documentado) antes de corrigir.

## 4. Requisitos obrigatórios

#### API-001 — Inventário de APIs com especificação como fonte de verdade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema que expõe ou consome APIs.
- **Requisito:** Manter inventário de todas as APIs (nome, protocolo, ambiente, exposição pública/parceiro/interna, dono, classificação dos dados, versão, estado de ciclo de vida) e uma especificação versionada no repositório (OpenAPI, AsyncAPI ou `.proto`) para cada uma; a especificação é a fonte de verdade; a partir de `P2`, o CI deve falhar quando a implementação divergir dela (rota ou método não declarados); em `P1`, reconciliar rota×especificação a cada *release* e registrar o resultado.
- **Verificação:** ACT-1: comparar o inventário com a especificação, o roteamento do código e a configuração do *gateway*/*ingress*; comparar rotas registradas no código com as declaradas; ACT-2: executar *linter* de especificação (ex.: Spectral) pelo agente (ACT-1 se o relatório for fornecido); consulta somente leitura à configuração de *gateway* em execução, com credencial, também é ACT-2 com autorização escrita. Inventário de ativos geral: T02.
- **Evidência:** Inventário (T02) e especificação no repositório (E1); relatório de *linter* e de divergência rota×especificação (E2).
- **PASS:** Toda rota ativa em código e *gateway* consta na especificação e no inventário com dono e classificação; em `P2`/`P3`, o CI bloqueia divergência; em `P1`, a reconciliação por *release* está registrada.
- **FAIL:** Existe rota ativa não declarada, API sem dono ou sem especificação. PARTIAL quando a especificação existe mas não é verificada (no CI em `P2`/`P3`; por reconciliação registrada em `P1`).
- **Gates:** G1, G2, G7
- **Referências:** OWASP API Security Top 10 2023 (API9); OpenAPI Specification; OWASP ASVS 5.0 (API and Web Service)

#### API-002 — Versionamento, descontinuação e eliminação de APIs sombra e zumbi
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com mais de uma versão de API, *endpoints* de teste/*debug* ou consumidores externos.
- **Requisito:** Definir política de versionamento e descontinuação (aviso prévio, data de desligamento, cabeçalhos `Deprecation`/`Sunset` ou equivalente) e executar, a cada *release* e pelo menos trimestralmente em `P2`/`P3`, reconciliação entre o inventário e o tráfego/rotas reais; versões sem dono ou sem suporte de segurança e *endpoints* não inventariados são desligados ou formalmente inventariados.
- **Verificação:** ACT-1: comparar inventário com lista de rotas do *gateway*, DNS de subdomínios de API e *logs* de acesso exportados; ACT-2 (com autorização do proprietário): confirmar que versões descontinuadas respondem com erro.
- **Evidência:** Relatório de reconciliação com data e itens tratados (E2); política de ciclo de vida (E1).
- **PASS:** Nenhuma rota com tráfego fora do inventário; versões descontinuadas desligadas ou com exceção válida.
- **FAIL:** Rota com tráfego sem dono, versão antiga sem correções ativa sem exceção. PARTIAL quando a política existe mas a reconciliação não foi executada no período.
- **Gates:** G1, G6, G7
- **Referências:** OWASP API Security Top 10 2023 (API9); OWASP Cheat Sheet Series (REST Security)

#### API-003 — Validação de tokens no servidor de recursos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** APIs que aceitam *tokens* de acesso assinados (JWT/JWS) ou *tokens* opacos validados por introspecção.
- **Requisito:** Validar em toda requisição, no servidor de recursos e usando biblioteca mantida: assinatura com allowlist explícita de algoritmos por emissor (rejeitar `none` e confusão simétrica/assimétrica), `iss` igual ao emissor esperado, `aud` contendo esta API, `exp` e `nbf` com tolerância de relógio de no máximo 60 s, `typ` esperado e escopos/claims exigidos pela operação; obter chaves por JWKS do emissor confiável com *cache* e rotação por `kid`, sem aceitar `jwk`/`jku`/`x5u` vindos do próprio *token*. A emissão e os fluxos OAuth/OIDC são de M03.
- **Verificação:** ACT-1: inspecionar o código/configuração de validação e a lista de algoritmos; ACT-3 (com T12, em homologação): enviar *tokens* de teste inválidos (`alg=none`, assinatura adulterada, `aud` errado, expirado, `iss` desconhecido, `kid` inexistente) e confirmar `401`.
- **Evidência:** Configuração do validador (E2); registro dos testes negativos com cada caso rejeitado e um positivo aceito (E3).
- **PASS:** Todos os *tokens* inválidos são recusados e o *token* válido é aceito; algoritmos em allowlist; chaves apenas via JWKS confiável.
- **FAIL:** Qualquer *token* inválido aceito, `none` ou algoritmo fora da allowlist aceito, `aud`/`iss` não verificados. PARTIAL quando a configuração está correta mas faltam testes negativos.
- **Gates:** G2, G5, G7
- **Referências:** OWASP API Security Top 10 2023 (API2); OWASP Cheat Sheet Series (JSON Web Token); OWASP ASVS 5.0 (Self-contained Tokens)

#### API-004 — Autenticação obrigatória por padrão e chaves de API como fator único proibidas em operações sensíveis
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as APIs.
- **Requisito:** Aplicar autenticação por padrão (negar por padrão) a toda rota, com exceções públicas listadas explicitamente na especificação (`security: []` justificado); chaves de API identificam o cliente/aplicação, mas não podem ser o único fator para operações sensíveis (financeiras, administrativas, alteração de credenciais, exportação em massa), que exigem *token* de usuário/serviço com escopo e, quando houver ação humana, o nível de autenticação definido em M03; chaves não trafegam em URL.
- **Verificação:** ACT-1: extrair da especificação e do *gateway* as rotas sem esquema de segurança e as operações sensíveis protegidas só por chave; ACT-3 (com T12, em homologação): chamar rotas protegidas sem credencial e com apenas a chave de API em operação sensível.
- **Evidência:** Lista de rotas públicas com justificativa (E2); resultado dos testes negativos (E3).
- **PASS:** Rotas sem credencial retornam `401`/`403` salvo exceções registradas; nenhuma operação sensível aceita só chave de API.
- **FAIL:** Rota não pública acessível sem credencial; operação sensível aceita somente chave de API; chave aceita em *query string*.
- **Gates:** G1, G2, G5
- **Referências:** OWASP API Security Top 10 2023 (API2, API5); OWASP ASVS 5.0 (Authentication); NIST SP 800-53 Rev. 5 (IA-2)

#### API-005 — Autorização por objeto com contexto de tenant em cada handler
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer operação que receba identificador de objeto (caminho, corpo, *query*, cabeçalho ou argumento GraphQL/gRPC).
- **Requisito:** Verificar, no servidor e em cada *handler* (inclusive leitura, listagem, exportação e operações em lote), que o sujeito autenticado tem direito sobre o objeto específico e que o `tenant_id` do objeto é igual ao do contexto autenticado, usando a verificação central definida em M03; o `tenant_id` do contexto vem da identidade autenticada conforme M03 IAM-014 (dono do requisito de tenant derivado da identidade; desenho do isolamento em M02 TMA-013; armazenamento em M08), e este requisito verifica a aplicação em cada *endpoint*, em todos os perfis; negar com `404` o acesso a objeto de outro *tenant*, para não revelar existência (DEC-037), e, dentro do próprio *tenant*, `403` quando faltar permissão (ou `404` por política), registrando `authz.denied` em ambos os casos; identificadores vêm do *token*/sessão sempre que possível e IDs imprevisíveis não substituem a verificação.
- **Verificação:** ACT-1: revisar *handlers* e filtros de consulta por escopo de tenant/proprietário; ACT-3 (com T12, em homologação, com duas contas de teste de tenants distintos): acessar, alterar e excluir objetos do outro tenant em cada rota com identificador.
- **Evidência:** Matriz rota×operação×teste cruzado com resultado (E3); trecho de código de verificação centralizada (E2).
- **PASS:** Todas as tentativas cruzadas entre *tenants* retornam `404` e são registradas; toda rota com identificador consta na matriz.
- **FAIL:** Qualquer acesso cruzado bem-sucedido (leitura, escrita ou exclusão). PARTIAL quando há verificação central mas rotas sem cobertura de teste.
- **Gates:** G2, G5, G7
- **Referências:** OWASP API Security Top 10 2023 (API1); OWASP ASVS 5.0 (Authorization); OWASP Cheat Sheet Series (Authorization, IDOR Prevention)

#### API-006 — Autorização por função em cada operação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** APIs com mais de um papel, rotas administrativas ou métodos que alteram estado.
- **Requisito:** Declarar na especificação o papel/escopo exigido por operação (método HTTP incluído) e aplicá-lo no servidor por política central, negando por padrão; rotas administrativas e de gestão ficam separadas (prefixo, *host* ou *gateway* distinto) e nunca dependem de ocultação de URL ou de controle no cliente; métodos não declarados retornam `405` e cabeçalhos de *override* de método (`X-HTTP-Method-Override` e equivalentes) não declarados na especificação são rejeitados.
- **Verificação:** ACT-1: comparar papéis exigidos na especificação com as políticas no código/*gateway*; ACT-3 (com T12, em homologação): com conta de menor privilégio, invocar cada operação privilegiada e variar o método HTTP.
- **Evidência:** Matriz função×operação (E2); resultados de teste negativo por papel (E3).
- **PASS:** Conta de menor privilégio é negada em todas as operações privilegiadas, em todos os métodos.
- **FAIL:** Qualquer operação privilegiada executada por papel inferior; política ausente numa rota nova. PARTIAL quando a política existe mas só há teste positivo.
- **Gates:** G2, G5, G7
- **Referências:** OWASP API Security Top 10 2023 (API5); OWASP ASVS 5.0 (Authorization); NIST SP 800-53 Rev. 5 (AC-3, AC-6)

#### API-007 — DTOs de resposta e prevenção de exposição excessiva
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda API que retorna objetos de domínio ou resultados de consulta.
- **Requisito:** Construir cada resposta a partir de DTO/esquema de resposta explícito com allowlist de propriedades (nunca serializar o objeto de persistência inteiro); campos sensíveis (hashes, segredos, dados pessoais não necessários, campos internos) ficam fora por padrão e a visibilidade de propriedades que dependem de papel é decidida no servidor; filtros do cliente (`fields`, `select`) só reduzem o conjunto autorizado.
- **Verificação:** ACT-1: revisar serializadores e esquemas de resposta; ACT-3 (com T12, em homologação): comparar respostas reais com o esquema e procurar campos extras para papéis distintos.
- **Evidência:** Esquemas de resposta (E2); teste de contrato que falha com campo não declarado (E3).
- **PASS:** Nenhuma resposta contém propriedade fora do esquema; campos sensíveis ausentes para todos os papéis não autorizados.
- **FAIL:** Resposta com campo sensível ou interno; serialização direta de entidade. PARTIAL quando há DTO mas sem teste de contrato.
- **Gates:** G2, G5
- **Referências:** OWASP API Security Top 10 2023 (API3); OWASP Cheat Sheet Series (REST Security); OWASP ASVS 5.0 (API and Web Service)

#### API-008 — Prevenção de mass assignment e autorização por propriedade na escrita
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Operações `POST`, `PUT`, `PATCH` e mutações GraphQL/gRPC que gravam objetos.
- **Requisito:** Vincular a entrada apenas a DTO de requisição com allowlist de propriedades graváveis; rejeitar (`400`) propriedades desconhecidas (`additionalProperties: false` ou equivalente); propriedades privilegiadas (`role`, `tenant_id`, `owner_id`, `is_admin`, `balance`, estados de fluxo) só mudam por operação e papel autorizados, nunca por vínculo automático do corpo.
- **Verificação:** ACT-1: revisar vinculação de entrada e esquemas de requisição; ACT-3 (com T12, em homologação): enviar propriedades privilegiadas extras com conta comum e confirmar recusa e ausência de efeito.
- **Evidência:** Esquema de requisição com propriedades fechadas (E2); testes negativos de propriedade extra (E3).
- **PASS:** Propriedades extras e privilegiadas são recusadas e não alteram o estado.
- **FAIL:** Propriedade privilegiada alterada por usuário sem direito; vínculo automático de modelo completo. PARTIAL quando esquema é fechado mas sem teste.
- **Gates:** G2, G5
- **Referências:** OWASP API Security Top 10 2023 (API3); OWASP Cheat Sheet Series (Mass Assignment); CWE (Improperly Controlled Modification of Dynamically-Determined Object Attributes)

#### API-009 — Validação de esquema de requisição no servidor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as APIs.
- **Requisito:** Validar no servidor, antes da lógica de negócio, cada requisição contra o esquema da especificação (tipos, formatos, enumerações, comprimentos, intervalos, campos obrigatórios, `Content-Type` permitido), rejeitando com `400`/`415`/`422`, inclusive corpo JSON com chaves duplicadas (ambiguidade de *parser*); a validação independe do cliente e do *gateway* ser a única camada; a semântica de injeção e *encoding* é tratada em M05.
- **Verificação:** ACT-1: confirmar o *middleware* de validação em todas as rotas; ACT-3 (com T12, em homologação): enviar tipos errados, campos ausentes, `Content-Type` inesperado, valores fora de faixa e JSON com chave duplicada.
- **Evidência:** Configuração do validador ligada à especificação (E2); resultados de teste negativo (E3).
- **PASS:** Entradas fora do esquema são recusadas com erro de cliente sem efeito colateral.
- **FAIL:** Rota sem validação; entrada inválida processada ou causando erro `5xx`. PARTIAL quando só parte das rotas valida.
- **Gates:** G2, G5
- **Referências:** OWASP ASVS 5.0 (Validation and Business Logic); OWASP API Security Top 10 2023 (API8); OpenAPI Specification

#### API-010 — Validação de resposta e erros sem vazamento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as APIs.
- **Requisito:** Retornar erros padronizados (ex.: RFC 9457 *problem details* ou formato definido na especificação) com código, mensagem genérica e identificador de correlação, sem *stack trace*, nomes de classe, consultas, caminhos internos, versões de componentes nem distinção explorável entre "usuário inexistente" e "senha inválida"; validar respostas contra o esquema em testes de contrato; desligar modo *debug*, páginas de erro padrão do *framework* e cabeçalhos que revelam tecnologia.
- **Verificação:** ACT-1: revisar o tratador global de erros e a configuração de *debug*; ACT-3 (com T12, em homologação): provocar erros de validação, `404`, `500` simulado e métodos inválidos e inspecionar o corpo e os cabeçalhos.
- **Evidência:** Configuração do tratador (E2); amostras redigidas de respostas de erro (E3).
- **PASS:** Nenhuma resposta de erro expõe detalhes internos; respostas conformes ao esquema.
- **FAIL:** *Stack trace*, consulta ou detalhe interno em resposta; modo *debug* ativo fora de desenvolvimento.
- **Gates:** G2, G5, G6
- **Referências:** OWASP API Security Top 10 2023 (API8); RFC 9457 (Problem Details for HTTP APIs); OWASP Cheat Sheet Series (Error Handling)

#### API-011 — Rate limiting e quotas por identidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as APIs acessíveis por rede, em especial as públicas e de parceiros.
- **Requisito:** Aplicar limite de taxa e quota por identidade (usuário, cliente OAuth, chave de API, *tenant*) com limite adicional por IP/origem para chamadas não autenticadas, com limites mais estritos para rotas custosas ou sensíveis (autenticação, redefinição de senha, envio de SMS/e-mail, pesquisa, exportação); responder `429` com `Retry-After`; os valores constam na especificação ou na política do *gateway*; o limite nunca depende de cabeçalhos controlados pelo cliente (ex.: `X-Forwarded-For` sem *proxy* confiável).
- **Verificação:** ACT-1: inspecionar a política de limites e a lista de rotas custosas; ACT-3 (com T12, somente homologação, volume baixo e acordado, sem estresse): ultrapassar o limite configurado de uma rota e confirmar `429` e recuperação após a janela.
- **Evidência:** Configuração de limites por rota/identidade (E2); registro do teste de limite (E3).
- **PASS:** Limite por identidade ativo nas rotas definidas e o teste produz `429` ao excedê-lo.
- **FAIL:** Rota custosa ou de autenticação sem limite; limite contornável por cabeçalho do cliente. PARTIAL quando só há limite global por IP.
- **Gates:** G1, G5, G7
- **Referências:** OWASP API Security Top 10 2023 (API4); OWASP Cheat Sheet Series (REST Security); NIST SP 800-53 Rev. 5 (SC-5)

#### API-012 — Limites de payload, paginação, timeouts e complexidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as APIs.
- **Requisito:** Definir e impor, no *gateway* e no servidor: tamanho máximo de corpo e de *upload*, número máximo de itens por coleção e em operações em lote, paginação com `limit` máximo (por exemplo 100) e padrão baixo, tempo máximo de requisição e de chamadas a dependências, número máximo de conexões/streams concorrentes por cliente, e limite de custo de consultas de busca/filtragem; excedentes retornam `413`, `400` ou `408` sem processar o conteúdo.
- **Verificação:** ACT-1: inspecionar configurações de limite e valores máximos nos esquemas; ACT-3 (com T12, somente homologação, sem estresse): enviar corpo acima do limite, `limit` excessivo e lote acima do máximo.
- **Evidência:** Configuração dos limites (E2); resultados dos testes de limite (E3).
- **PASS:** Todos os limites existem, têm valor numérico documentado e os excedentes são recusados.
- **FAIL:** Coleção sem paginação máxima, corpo sem limite, ausência de *timeout*. PARTIAL quando limites existem só no *gateway* e o *backend* acessível diretamente não os aplica.
- **Gates:** G2, G5, G7
- **Referências:** OWASP API Security Top 10 2023 (API4); OWASP Cheat Sheet Series (REST Security); OWASP ASVS 5.0 (API and Web Service)

#### API-013 — Proteção de fluxos sensíveis de negócio contra automação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** APIs que sustentam fluxos com valor de negócio abusável (compra de estoque limitado, cadastro, cupons/promoções, reservas, transferências, envio de mensagens, recuperação de conta).
- **Requisito:** Os limites de negócio por fluxo sensível (por conta, organização e recurso, aprovação para alto valor) são do M05 APP-017 (dono); este requisito os referencia e acrescenta só o específico de API: identificar no inventário (API-001) os fluxos sensíveis expostos pela API, marcar cada um na especificação e aplicar quotas por cliente de API/consumidor, além dos controles de APP-017 e, quando o abuso for automatizado, atrito para automação (APP-C07) e detecção de sequência anômala por chave/*token*, sem prejudicar acessibilidade; a lógica de negócio em si é tratada em M05.
- **Verificação:** ACT-1: revisar os casos de abuso (T03, `AB-`) e os controles por fluxo; ACT-3 (com T12, em homologação): repetir o fluxo em volume baixo acordado e confirmar que a quota por cliente e os limites de APP-017 são acionados.
- **Evidência:** Lista de fluxos sensíveis e controles (E1/E2); registro do teste de limite de fluxo (E3).
- **PASS:** Cada fluxo sensível listado está marcado no inventário, tem quota por cliente de API e os limites de APP-017 ativos, e o teste demonstra o bloqueio (E3).
- **FAIL:** Fluxo sensível fora do inventário, sem quota por cliente ou sem os limites de APP-017; limite apenas no cliente.
- **Gates:** G1, G5, G7
- **Referências:** OWASP API Security Top 10 2023 (API6); OWASP Automated Threats to Web Applications; OWASP ASVS 5.0 (Validation and Business Logic)

#### API-014 — Proteção contra SSRF em funcionalidades que buscam URLs
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** APIs que aceitam URL, *host* ou identificador de recurso remoto fornecido pelo cliente (importação, pré-visualização de link, *callbacks*, *webhooks* de saída, imagens por URL).
- **Requisito:** A política de SSRF em código (modos allowlist e URLs cadastradas por clientes, resolução e fixação do IP, redirecionamentos, limites) é do M05 APP-008 (dono, DEC-031); este requisito exige que cada função de API que aceite URL, *host* ou identificador remoto do cliente aplique o modo de APP-008 aplicável, com o específico de API: validar a URL no cadastro (campo `callback_url` ou equivalente) e de novo a cada entrega ou busca, rejeitar com erro de cliente padronizado (API-010) sem eco do destino, registrar `ssrf.blocked` (API-021) e restringir a saída de rede (*egress*, M10).
- **Verificação:** ACT-1: confirmar que o código remete à validação de APP-008 no cadastro e a cada entrega, e revisar as regras de *egress*; ACT-3 (com T12, em homologação): cadastrar destinos de teste internos fictícios e um *host* controlado de teste que redireciona para endereço interno, confirmando recusa no cadastro e na entrega (testes de SSRF em código: APP-008).
- **Evidência:** Código/configuração de validação e *egress* (E2); testes negativos de destino interno e redirecionamento (E3).
- **PASS:** O requisito APP-008 está `PASS` para o código da API e destinos internos, esquemas não permitidos e redirecionamentos para endereços internos são recusados no cadastro e na entrega.
- **FAIL:** A API busca URLs arbitrárias sem validação de IP resolvido; metadados de nuvem alcançáveis; validação apenas no cadastro e não a cada entrega. PARTIAL quando valida só o texto da URL, sem checar IP resolvido.
- **Gates:** G2, G5
- **Referências:** OWASP API Security Top 10 2023 (API7); OWASP Cheat Sheet Series (Server-Side Request Forgery Prevention); CWE (Server-Side Request Forgery); APP-008 (M05)

#### API-015 — CORS restritivo e configuração segura do ponto de acesso
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** APIs consumidas por navegadores e todas as APIs expostas por HTTP.
- **Requisito:** Configurar CORS com allowlist exata de origens (sem `*` quando houver credenciais, sem refletir o cabeçalho `Origin` sem validação, sem `null`), métodos e cabeçalhos mínimos; desabilitar métodos HTTP não usados (`TRACE` e outros), listagem de diretório, documentação interativa e *endpoints* de gestão (`/actuator`, `/debug`, `/metrics`) em produção quando o público não precisa deles ou protegê-los por autenticação; exigir TLS conforme a política de M10. Cabeçalhos HTTP de segurança de navegador são de M05.
- **Verificação:** ACT-1: inspecionar a configuração CORS e a lista de rotas de gestão; ACT-2 (com autorização do proprietário): enviar poucas requisições `OPTIONS` e com `Origin` não confiável e verificar os cabeçalhos de resposta.
- **Evidência:** Configuração CORS e de rotas de gestão (E2); amostra redigida de cabeçalhos de resposta (E2).
- **PASS:** Origens não listadas não recebem permissão; nenhuma combinação `*` com credenciais; rotas de gestão e documentação não expostas sem autenticação em produção.
- **FAIL:** `Access-Control-Allow-Origin` refletido/curinga com credenciais; *endpoint* de gestão exposto sem autenticação. PARTIAL quando a allowlist contém padrões amplos (ex.: qualquer subdomínio sem necessidade).
- **Gates:** G2, G5, G6
- **Referências:** OWASP API Security Top 10 2023 (API8); OWASP Cheat Sheet Series (CORS, HTTP Headers); WHATWG Fetch Standard (CORS protocol)

#### API-016 — Gateway ou camada equivalente como ponto de aplicação, sem acesso direto ao backend
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** APIs expostas fora da rede do serviço (internet, parceiros, outras redes/contas) com *gateway* ou *ingress* de API.
- **Requisito:** Rotear todo tráfego externo por *gateway*/*ingress* que centraliza autenticação, limites, validação básica e registro, e impedir o acesso direto ao *backend* (regras de rede, mTLS entre *gateway* e *backend* ou verificação de *token*/cabeçalho assinado pelo *gateway*); o *backend* continua validando autenticação e autorização (defesa em profundidade); mudanças de política do *gateway* seguem o fluxo de mudança (ACT-5/ACT-6).
- **Verificação:** ACT-1: revisar regras de rede e a configuração do *gateway*; ACT-3 (com T12, em homologação): tentar alcançar o *backend* sem passar pelo *gateway* a partir de um ponto de rede não autorizado e confirmar bloqueio.
- **Evidência:** Diagrama e regras de rede/mTLS (E1/E2); teste de acesso direto bloqueado (E3).
- **PASS:** O acesso direto ao *backend* é bloqueado e o *backend* recusa chamadas sem credencial válida.
- **FAIL:** *Backend* acessível diretamente da origem externa; *backend* confia cegamente em cabeçalhos de identidade não assinados.
- **Gates:** G1, G5, G6
- **Referências:** OWASP API Security Top 10 2023 (API8, API9); NIST SP 800-207 (Zero Trust Architecture); CIS Controls v8.1 (12)

#### API-017 — Autenticação serviço-a-serviço e identidade de workload
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Chamadas entre serviços, *jobs*, *pipelines* e integrações máquina-a-máquina.
- **Requisito:** Autenticar cada chamada entre serviços com identidade própria do *workload* (mTLS com certificados de curta duração/SPIFFE, *client credentials* OAuth com escopo mínimo, ou identidade federada do provedor de nuvem); proibir chaves estáticas compartilhadas entre serviços, a propagação de *token* de usuário sem restrição de audiência e a ausência de autenticação "porque a rede é interna"; segredos e rotação seguem M07 e a emissão de identidades de máquina, M03.
- **Verificação:** ACT-1: listar chamadas entre serviços no inventário e o mecanismo de autenticação de cada uma; ACT-3 (com T12, em homologação): chamar um serviço interno sem credencial e com credencial de outro serviço sem o escopo.
- **Evidência:** Matriz serviço×serviço×mecanismo×escopo (E2); testes negativos (E3).
- **PASS:** Toda chamada interna é autenticada com identidade própria e escopo mínimo; chamadas sem credencial ou fora de escopo são recusadas.
- **FAIL:** Serviço aceita chamadas anônimas; chave estática compartilhada; escopo amplo único para todos os serviços. PARTIAL quando a autenticação existe mas sem verificação de escopo/destinatário.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-207 (Zero Trust Architecture); OWASP API Security Top 10 2023 (API2); OWASP Non-Human Identities Top 10 2025; SPIFFE Specification

#### API-018 — Consumo de APIs de terceiros como entrada não confiável
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que chamam APIs de terceiros ou recebem dados de parceiros.
- **Requisito:** Tratar toda resposta, redirecionamento e dado de API de terceiro como entrada não confiável: validar contra esquema esperado, limitar tamanho e tempo, validar TLS e destino (sem aceitar redirecionamento para outro *host* sem revalidação), não repassar a resposta a consultas, comandos ou *templates* sem tratamento, aplicar *timeouts*, *retries* com *backoff* e *circuit breaker*, guardar credenciais de terceiros em cofre (M07), restringir escopos solicitados ao mínimo e manter inventário das integrações com plano de contingência para indisponibilidade ou comprometimento do terceiro (gestão contratual em M17).
- **Verificação:** ACT-1: revisar o código cliente, o inventário de integrações e a validação de respostas; ACT-3 (com T12, em homologação, usando *mock* do terceiro): devolver respostas malformadas, grandes, lentas e com campos inesperados.
- **Evidência:** Esquemas de resposta esperada e configuração de *timeouts* (E2); resultado do teste com *mock* hostil (E3).
- **PASS:** Respostas fora do esquema são rejeitadas ou isoladas sem corromper dados; há *timeouts* e limites em todas as integrações inventariadas.
- **FAIL:** Resposta de terceiro usada sem validação em consulta/comando; integração sem *timeout* ou sem inventário. PARTIAL quando a validação cobre só parte das integrações.
- **Gates:** G1, G2, G5
- **Referências:** OWASP API Security Top 10 2023 (API10); OWASP Cheat Sheet Series (Third Party Javascript Management, REST Security); OWASP ASVS 5.0 (API and Web Service)

#### API-019 — Autorização consistente em lote, exportações e canais alternativos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** APIs com operações em lote, exportações/relatórios, busca, GraphQL, gRPC, WebSocket, filas ou *webhooks* que acessam os mesmos dados de outra interface.
- **Requisito:** Aplicar a mesma verificação de objeto, função e tenant (API-005, API-006) a todos os canais que alcançam o mesmo dado — operações em lote (por item), exportações assíncronas (reverificar na geração e no *download*), busca/agregação (filtro de tenant na consulta), *subscriptions*, consumidores de fila e *endpoints* de versões antigas — por política compartilhada, e não por reimplementação por canal.
- **Verificação:** ACT-1: mapear no inventário os canais por dado e a política aplicada em cada um; ACT-3 (com T12, em homologação, duas contas de tenants distintos): acessar o mesmo objeto do outro tenant por cada canal alternativo e por versão antiga.
- **Evidência:** Mapa canal×dado×política (E2); testes cruzados por canal (E3).
- **PASS:** Todos os canais recusam acesso cruzado; nenhum canal tem política própria divergente.
- **FAIL:** Algum canal alternativo retorna ou altera dado de outro tenant ou de função superior. PARTIAL quando a política compartilhada existe mas um canal não foi testado.
- **Gates:** G2, G5, G7
- **Referências:** OWASP API Security Top 10 2023 (API1, API5); OWASP ASVS 5.0 (Authorization); OWASP Cheat Sheet Series (Authorization)

#### API-020 — Recebimento seguro de webhooks
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que recebem *webhooks* ou *callbacks* de terceiros ou de outros sistemas.
- **Requisito:** Verificar em cada entrega, antes de processar: assinatura HMAC (ou assinatura assimétrica do emissor) calculada sobre o corpo bruto com comparação em tempo constante, *timestamp* dentro de janela curta (por exemplo 5 minutos) incluído na assinatura, e rejeição de repetição por identificador de evento (anti-*replay*) armazenado pelo menos pela janela; processar de forma idempotente (deduplicação por ID do evento); responder rápido e tratar o payload como entrada não confiável (API-018); suportar rotação de segredo com sobreposição de dois segredos válidos e armazenar o segredo conforme M07.
- **Verificação:** ACT-1: revisar o código do receptor e a política de rotação; ACT-3 (com T12, em homologação): enviar eventos de teste com assinatura inválida, *timestamp* antigo, corpo alterado e evento repetido, e um válido.
- **Evidência:** Código/configuração do receptor (E2); registro dos testes negativos e positivo (E3).
- **PASS:** Eventos inválidos, antigos ou repetidos são recusados ou ignorados sem efeito; o válido é processado uma vez.
- **FAIL:** Receptor sem verificação de assinatura, sem janela de tempo ou com efeito duplicado em reentrega. PARTIAL quando há assinatura mas sem anti-*replay* ou sem rotação.
- **Gates:** G2, G5
- **Referências:** OWASP API Security Top 10 2023 (API10); OWASP Cheat Sheet Series (Web Service Security); RFC 2104 (HMAC)

#### API-021 — Logs de acesso e eventos de segurança de API
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as APIs.
- **Requisito:** Registrar para cada requisição: carimbo UTC, identificador de correlação, identidade autenticada (sujeito/cliente/tenant), método e rota (sem corpo e sem *tokens*, segredos ou dados pessoais desnecessários), código de resposta e latência, além de eventos de segurança distintos (`authn.failed`, `authz.denied`, `rate.limited`, `schema.rejected`, `webhook.sig_invalid`); enviar à plataforma central de M14 e alertar em picos de negações por identidade (indício de enumeração de objetos). Formato, retenção e detecção seguem M14.
- **Verificação:** ACT-1: inspecionar a configuração de *logs* e amostras redigidas; ACT-3 (com T12, em homologação): provocar uma negação de autorização e uma de limite e localizar os eventos correspondentes.
- **Evidência:** Esquema de campos de *log* e amostras redigidas (E2); correlação do teste com os eventos gerados (E3).
- **PASS:** Eventos de segurança gerados e localizáveis no repositório central; nenhum segredo/*token* nos *logs*.
- **FAIL:** Negações não registradas; *token* ou corpo sensível presente em *log*. PARTIAL quando os eventos existem mas não chegam ao repositório central.
- **Gates:** G2, G5, G7
- **Referências:** OWASP Cheat Sheet Series (Logging); OWASP ASVS 5.0 (Security Logging and Error Handling); NIST SP 800-92

#### API-022 — Testes de segurança de API no pipeline
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as APIs com alterações liberadas por pipeline.
- **Requisito:** Executar a cada alteração de API: *lint* de segurança da especificação, teste de contrato que falha com rota/propriedade não declarada e testes automatizados de autorização (negativos entre tenants e papéis, API-005/006); em `P2`/`P3`, executar *fuzzing* baseado em esquema contra homologação antes de cada *release* e pelo menos semestralmente contra versões estáveis; testes ativos só com autorização (T12) e nunca contra produção, e achados entram no fluxo T05/T06. O bloqueio de *merge*/*release* e os limiares da integração dos testes no pipeline são do M12 DSO-016 (dono); o programa geral de testes é de M20.
- **Verificação:** ACT-1: inspecionar a configuração do pipeline e os resultados (a verificação do bloqueio no pipeline é a de DSO-016); ACT-3 (com T12, somente homologação): executar a ferramenta de *fuzzing* de esquema com limite de taxa e parada acordados.
- **Evidência:** Configuração do pipeline e relatórios de execução com data e versão (E2); relatório do *fuzzing* com escopo e parada (E3).
- **PASS:** Os testes rodam e, conforme DSO-016, bloqueiam o *merge* ou o *release* em falha; achados abertos têm tratamento registrado.
- **FAIL:** Ausência de testes de autorização automatizados; *fuzzing* executado fora do escopo autorizado ou contra produção. PARTIAL quando há *lint* sem testes de autorização.
- **Gates:** G2, G5, G7
- **Referências:** OWASP API Security Top 10 2023; NIST SP 800-115; OWASP WSTG 4.2 (API Testing)

## 5. Recomendações condicionais

#### API-C01 — GraphQL: profundidade, complexidade, introspecção, batching e autorização por campo
- **Nível:** CONDICIONAL
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Existe *endpoint* GraphQL.
- **Requisito:** Limitar profundidade e custo/complexidade de consulta, número de *aliases* e de operações por requisição (*batching*) e tempo de execução; desligar introspecção e sugestões de campos em produção para APIs não públicas (em APIs públicas, decisão registrada); aplicar autorização por campo e por objeto nos *resolvers* (API-005/007) e persistir consultas aprovadas quando viável; paginação com máximo em todas as listas.
- **Verificação:** ACT-1: inspecionar a configuração do servidor GraphQL; ACT-3 (com T12, em homologação): enviar consulta acima da profundidade e do custo, lote de *aliases* e consulta de introspecção.
- **Evidência:** Configuração de limites e introspecção (E2); resultados dos testes (E3).
- **PASS:** Consultas excedentes são recusadas e a introspecção está desligada ou justificada; *resolvers* aplicam autorização.
- **FAIL:** Sem limite de profundidade/custo; introspecção ativa em API não pública; campo sensível sem autorização.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (GraphQL); OWASP API Security Top 10 2023 (API3, API4); GraphQL Specification

#### API-C02 — gRPC: TLS/mTLS, reflection desligada e autorização por método
- **Nível:** CONDICIONAL
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Existem serviços gRPC.
- **Requisito:** Exigir TLS (mTLS entre serviços em `P2`/`P3`), desligar *server reflection* em produção, definir limites de tamanho de mensagem, *deadlines* e de *streams* concorrentes, autenticar por *interceptor* e autorizar por método/serviço, e validar mensagens `.proto` no servidor (campos obrigatórios e faixas).
- **Verificação:** ACT-1: revisar a configuração do servidor e dos *interceptors*; ACT-3 (com T12, em homologação): tentar chamada sem TLS, listagem por *reflection* e chamada sem credencial.
- **Evidência:** Configuração do servidor gRPC (E2); testes negativos (E3).
- **PASS:** Chamadas sem TLS/credencial e *reflection* em produção são recusadas; limites configurados.
- **FAIL:** gRPC em texto claro fora de ambiente local; *reflection* ativa em produção; método sem autorização.
- **Gates:** G2, G5, G6
- **Referências:** gRPC Authentication Guide; OWASP API Security Top 10 2023 (API8); NIST SP 800-52 Rev. 2

#### API-C03 — WebSockets: autenticação no handshake, origem e limites
- **Nível:** CONDICIONAL
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Existem conexões WebSocket ou SSE autenticadas.
- **Requisito:** Autenticar e autorizar no *handshake* (sem *token* em URL quando houver alternativa; se usado, de curta duração e de uso único), validar `Origin` por allowlist (proteção contra *cross-site WebSocket hijacking*), exigir `wss://`, reavaliar autorização por mensagem/canal e na expiração/revogação do *token*, e limitar tamanho de mensagem, taxa e conexões por identidade.
- **Verificação:** ACT-1: revisar o código de *handshake* e de assinatura de canais; ACT-3 (com T12, em homologação): conectar sem credencial, com `Origin` não permitido e assinar canal de outro tenant.
- **Evidência:** Código/configuração do *handshake* (E2); testes negativos (E3).
- **PASS:** Conexões sem credencial, de origem não permitida ou para canal alheio são recusadas.
- **FAIL:** *Handshake* sem autenticação ou sem validação de `Origin`; inscrição em canal sem autorização.
- **Gates:** G2, G5
- **Referências:** RFC 6455 (The WebSocket Protocol); OWASP Cheat Sheet Series (WebSocket Security); OWASP ASVS 5.0 (API and Web Service)

#### API-C04 — Webhooks de saída: SSRF, assinatura, idempotência e rotação
- **Nível:** CONDICIONAL
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** O sistema envia *webhooks* ou *callbacks* para URLs cadastradas por clientes.
- **Requisito:** Validar a URL cadastrada e a cada envio conforme API-014 e APP-008 modo 2 (esquema `https`, bloqueio de faixas internas após a resolução com IP fixado, *proxy* de saída, sem seguir redirecionamentos), assinar cada entrega com HMAC e *timestamp*, incluir ID de evento para idempotência, usar segredo por assinante com rotação e sobreposição, aplicar *timeouts*, *retries* limitados com *backoff* e desativar automaticamente assinaturas com falhas persistentes; não enviar dados além do necessário e permitir ao cliente verificar a entrega.
- **Verificação:** ACT-1: revisar o emissor e o cadastro de assinaturas; ACT-3 (com T12, em homologação): cadastrar URL de destino interno fictício e verificar recusa; verificar cabeçalhos de assinatura de uma entrega de teste.
- **Evidência:** Código/configuração do emissor (E2); testes de cadastro de destino interno e de assinatura (E3).
- **PASS:** Destinos internos recusados; entregas assinadas com *timestamp* e ID; rotação documentada.
- **FAIL:** Emissor segue redirecionamentos ou aceita destinos internos; entregas sem assinatura.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (Server-Side Request Forgery Prevention); OWASP API Security Top 10 2023 (API7); RFC 2104 (HMAC)

#### API-C05 — Quotas e contratos por parceiro, portal e gestão de credenciais de consumidores
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** APIs públicas ou de parceiros com credenciais emitidas a consumidores externos.
- **Requisito:** Emitir credenciais por consumidor e por aplicação com escopos mínimos, quotas e janelas contratadas, rotação e revogação imediata, armazenamento no servidor apenas do *hash* da chave de API (com prefixo identificável, exibida ao consumidor uma única vez), expiração de chaves inativas e painel/relatório de uso por consumidor; registrar o aceite de termos de uso e o contato de segurança do consumidor; alertar uso fora do padrão contratado.
- **Verificação:** ACT-1: revisar o processo de emissão/revogação, a lista de consumidores e o uso por consumidor; ACT-3 (com T12, em homologação): usar credencial revogada e confirmar recusa imediata.
- **Evidência:** Lista de consumidores com escopo e quota (E2); teste de revogação (E3).
- **PASS:** Credenciais têm dono, escopo e quota; revogada é recusada em até o prazo definido.
- **FAIL:** Credencial sem dono ou sem expiração; revogação sem efeito.
- **Gates:** G1, G7
- **Referências:** OWASP API Security Top 10 2023 (API2, API4); OWASP Non-Human Identities Top 10 2025

#### API-C06 — APIs assíncronas e de eventos (AsyncAPI, filas, streams)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** O sistema expõe ou consome canais de mensagens e eventos entre serviços ou com parceiros.
- **Requisito:** Descrever canais e esquemas de mensagem em AsyncAPI (ou equivalente), autenticar produtores e consumidores com identidade própria e autorização por canal/tópico, validar mensagens contra o esquema ao consumir (mensagem é entrada não confiável), definir tamanho máximo, política de reentrega e fila de mensagens mortas, e não incluir dados sensíveis desnecessários. O *hardening* do *broker*, mensagens envenenadas, DLQ e *replay* são de M08 DBS-012 (dono do tratamento no *broker*); este requisito cobre o contrato AsyncAPI, a autorização por canal e a validação de esquema no código consumidor, reaproveitando a mesma `EV-` quando a evidência for a mesma.
- **Verificação:** ACT-1: revisar especificação AsyncAPI, ACLs de tópicos e validação no consumidor; ACT-3 (com T12, em homologação): publicar mensagem fora do esquema e produzir com credencial sem permissão.
- **Evidência:** Especificação e ACLs (E2); resultados dos testes negativos (E3).
- **PASS:** Mensagens inválidas vão para tratamento sem efeito e produtores sem permissão são recusados.
- **FAIL:** Canal sem autenticação por identidade; consumidor processa mensagem sem validação.
- **Gates:** G1, G2, G5
- **Referências:** AsyncAPI Specification; OWASP API Security Top 10 2023 (API8, API10); NIST SP 800-207 (Zero Trust Architecture)

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. (`ACT-0`/`ACT-1`) Registrar a API no inventário (T02) com exposição, dono e classificação dos dados; escrever a especificação OpenAPI/AsyncAPI/proto **antes** do código, incluindo esquemas de requisição e resposta fechados, papéis/escopos por operação, limites e erros padronizados (API-001, API-007 a API-010).
2. (`ACT-0`) Incluir no modelo de ameaças (T03, com M02) os fluxos sensíveis, os canais alternativos e as integrações de terceiros; derivar casos de abuso `AB-` (API-013, API-019).
3. (`ACT-4`) Implementar autenticação por padrão, validação de *token* com allowlist de algoritmos e JWKS, verificação central de objeto/função/tenant, DTOs, limites e *logs* de segurança (API-003 a API-006, API-011, API-012, API-021).
4. (`ACT-4`) Configurar *gateway*/*ingress*, CORS, bloqueio de acesso direto ao *backend* e identidade de *workload* entre serviços (API-015 a API-017); aplicar os módulos condicionais pertinentes (GraphQL, gRPC, WebSocket, *webhooks*).
5. (`ACT-4`) Ligar ao CI: *lint* da especificação, teste de contrato, testes de autorização negativos e verificação de divergência rota×especificação (API-022); gate `G2`.
6. (`ACT-3`, homologação, com T12) ⛔ PARE: antes de executar testes de autorização cruzada, *fuzzing* de esquema ou testes de limite, obter T12 aprovado com escopo, janela, taxa máxima, contatos e critério de parada; preferir ambiente não produtivo. Registrar resultados em T09/T11 e decidir `G5`.
7. (`ACT-6`) ⛔ PARE: qualquer mudança de política de *gateway*, limites ou chaves em produção exige T07 aprovado, plano de *rollback* T08 e janela; decidir `G6`.
8. (`ACT-1`) Em operação (`G7`): reconciliar inventário × tráfego, revisar consumidores e rotacionar segredos conforme a política.

### 6.2 Assess & Harden

1. (`ACT-1`) Descobrir o inventário real: especificações no repositório, rotas no código, configuração de *gateway*/*ingress*, DNS, *logs* de acesso exportados e coleções de teste; registrar o que não consta em documentação como suspeita de API sombra (API-001, API-002).
2. (`ACT-1`) Avaliar cada API por requisito (API-003 a API-022): estados `PASS`/`FAIL`/`PARTIAL`/`NOT_TESTED`, sem inferir `PASS` de documentação (`E1`) para requisitos de comportamento.
3. (`ACT-2`) ⛔ PARE: qualquer teste contra API em execução (poucas requisições de configuração, CORS, cabeçalhos) exige autorização registrada do proprietário; testes de autorização, *fuzzing* ou carga exigem T12 (`ACT-3`) e preferência por homologação. Nunca executar contra produção sem T12 explícito, nem estresse ou DoS.
4. (`ACT-3`, com T12) Executar testes cruzados entre duas contas de teste por rota, testes de *token* inválido, de propriedade extra, de limite e de SSRF (API-003, API-005, API-006, API-008, API-011, API-014), registrando casos negativos e positivos (`E3`).
5. (`ACT-1`) Priorizar achados `F-` por risco (R-), com ênfase em BOLA/BFLA, *tokens* e exposição de dados; produzir plano T06 com mudanças pequenas e reversíveis (primeiro modo de observação/*log only* para limites e validação de resposta, depois bloqueio).
6. ⛔ PARE: apresentar o plano e aguardar aprovação antes de qualquer correção. Correções em desenvolvimento/homologação (`ACT-4`/`ACT-5`) seguem G2; em produção (`ACT-6`) exigem T07, T08 e janela.
7. (`ACT-3`/`ACT-1`) Revalidar cada correção com o teste negativo que a provou ausente; atualizar inventário e evidências (T11).

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| *Lint* de especificação | Spectral, 42Crunch (auditoria OpenAPI), Redocly CLI | `ACT-2` (`ACT-1` se o relatório for fornecido) | Avalia o contrato, não o comportamento; regras de segurança precisam ser habilitadas explicitamente |
| *Fuzzing* baseado em esquema | Schemathesis, RESTler, Dredd | `ACT-3` com T12 | Pode criar/alterar dados e gerar carga; usar homologação, taxa limitada e dados de teste |
| DAST/proxy de API | OWASP ZAP (importação OpenAPI), Burp Suite | `ACT-3` com T12 | Varredura ativa exige T12; não detecta bem BOLA/BFLA sem contas e papéis configurados |
| Testes de autorização | Testes automatizados próprios (duas contas de tenants), plugins de proxy | `ACT-3` com T12 | Cobertura depende da matriz rota×operação; automação não substitui revisão do modelo |
| Gateways e políticas | Kong, Apigee, AWS API Gateway, Azure API Management, Envoy/Istio | `ACT-1` (export fornecido pelo responsável); `ACT-2` (consulta *read-only* pelo agente com credencial, autorização escrita); mudança `ACT-5`/`ACT-6` | Exportar configuração *read-only*; mudanças só com T07/T08 |
| Descoberta de APIs | Análise de *logs* de acesso, inventário do *gateway*, DNS/CT de domínios próprios | `ACT-1` (logs exportados); `ACT-2` para consultas a ativos próprios; varredura ativa de portas/serviços é `ACT-3` com T12 | Só ativos do proprietário; tráfego criptografado pode ocultar rotas |
| Validação de tokens | Bibliotecas JWT/JOSE mantidas, *jwt* de teste, testes de unidade | `ACT-1`/`ACT-3` | *Tokens* de teste e chaves fictícias; nunca usar *tokens* reais |
| GraphQL/gRPC | Analisadores de custo/profundidade, `grpcurl` (somente homologação) | `ACT-3` com T12 | Introspecção e *reflection* são técnica de verificação; desligar em produção |
| Teste de webhooks | Receptor de teste, *mock* de emissor, geradores de assinatura de teste | `ACT-3` com T12 | Segredos de teste distintos dos de produção |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Inventário de APIs e especificações versionadas | E1 / E2 | Exportar do repositório e do *gateway*; *linter* de especificação | Não incluir URLs internas sensíveis em relatórios públicos |
| Relatório de reconciliação rota×especificação×tráfego | E2 | Comparação automatizada com data e versão | Redigir IPs e identificadores de clientes |
| Configuração de validação de *token* e allowlist de algoritmos | E2 | Trecho de código/config do validador | Nunca incluir chaves privadas ou segredos |
| Matriz rota×operação×papel×tenant com resultados de teste cruzado | E3 | Execução do teste com duas contas de teste (T12) | Identificar contas de teste como tais; sem dados reais |
| Esquemas de requisição/resposta e testes de contrato | E2 / E3 | Arquivos de especificação e saída do teste de contrato | Amostras com dados fictícios |
| Configuração de limites (taxa, quota, payload, paginação, *timeouts*) | E2 | Export *read-only* do *gateway*/servidor | Redigir tokens de gestão |
| Resultados de testes de limite, SSRF, *token* inválido, *mass assignment* | E3 | Registro do teste negativo e positivo com data, ambiente e T12 | Sem *payloads* armados; resumo da intenção e do resultado |
| Configuração CORS e cabeçalhos de resposta | E2 | Export de configuração e amostra de resposta | Redigir *cookies* e *tokens* |
| Amostras de *logs* de segurança | E2 / E3 | Consulta ao repositório central após teste | Remover dados pessoais e credenciais |
| Relatório de *fuzzing* de esquema | E3 | Saída da ferramenta com escopo e critério de parada | Não anexar corpos de resposta com dados reais |

## 9. Critérios PASS/FAIL

**Decisão de gate e agregação.** Algoritmo de [gates.md](../core/gates.md) §2 (`FAIL`/`PARTIAL` sem exceção levam a `REPROVADO`; qualquer obrigatório aplicável em `NOT_TESTED`/`BLOCKED` sem exceção leva a `BLOQUEADO`); este módulo não o redefine. O domínio M06 é `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil estão `PASS` com a força de evidência exigida e as recomendações condicionais disparadas estão adotadas ou têm decisão registrada. Em `P2`/`P3`, requisitos de comportamento (API-003 a API-006, API-008, API-011, API-014, API-019, API-020) só alcançam `PASS` com `E3`.

**Falhas que tipicamente são Crítico/Alto (orientação, não substitui a pontuação de [risco-excecoes.md](../core/risco-excecoes.md)):**
- Acesso cruzado entre tenants ou objetos (API-005) em dados sensíveis; operação privilegiada acessível por papel inferior (API-006).
- *Token* inválido aceito (`alg=none`, `aud`/`iss` não verificados) (API-003); rota sensível sem autenticação (API-004).
- Atribuição em massa que eleva privilégio (API-008); exposição de hashes, segredos ou dados pessoais em respostas (API-007).
- SSRF alcançando metadados de nuvem ou rede interna (API-014); *backend* acessível sem passar pelo *gateway* (API-016).
- Receptor de *webhook* sem verificação de assinatura em fluxo financeiro (API-020).
- Introspecção/*reflection* ativa em API não pública com autorização por campo ausente (API-C01, API-C02).

Ausência de limites (API-011, API-012) e de inventário (API-001) costuma ser `Médio` a `Alto` conforme exposição e custo; a classificação final usa impacto, probabilidade e contexto.

## 10. Exceções e escalonamento

- **Podem ser excepcionados (T10), com controles compensatórios e prazo:** limites de taxa mais altos para um parceiro específico (compensar com quota contratual e alerta); introspecção GraphQL em API pública documentada (compensar com limites de custo e autorização por campo); ausência temporária de mTLS interno (compensar com segmentação e *token* com `aud` restrito); *gateway* ausente em `P2` (compensar com validação e limites no próprio serviço).
- **Não podem ser excepcionados:** validação de assinatura/`aud`/`iss` de *tokens* (API-003); autorização por objeto e tenant (API-005) em dados de terceiros ou sensíveis; rota não pública sem autenticação; testes ativos sem T12; atacar APIs de terceiros sem autorização do proprietário.
- **Quem aprova:** autoridade mínima da tabela de [risco-excecoes.md](../core/risco-excecoes.md) §8 (por severidade residual e perfil); prazos e duração de exceções conforme as seções 6 e 9 do mesmo arquivo. Este módulo acrescenta: em `P2`/`P3`, parecer do responsável técnico da API, que não aprova a própria exceção.
- **Escalar** imediatamente (ver M14 para o processo de incidente) quando houver indício de exploração em curso de BOLA, SSRF ou abuso de *webhook* em produção: ⛔ PARE a execução de testes e acionar o fluxo de incidente (T13).

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Ativar *rate limiting*/quotas | Bloqueio de clientes legítimos e integrações | Iniciar em modo observação (*log only*), medir percentis, comunicar parceiros | Reverter limite no *gateway* (RB-) para o valor anterior |
| Fechar esquemas (`additionalProperties: false`) | Clientes que enviam campos extras passam a falhar (`400`) | Período de observação; versionar a API; avisar consumidores | Voltar ao modo tolerante com *log* de campos extras |
| Validar `aud`/`iss`/algoritmos | Rejeição de *tokens* de integrações mal configuradas | Inventariar emissores; testar em homologação com *tokens* reais de teste | Reverter config do validador mantendo o *log* de rejeições |
| Remover campos de respostas (DTOs) | Quebra de clientes dependentes de campos | Contrato versionado; descontinuação com aviso | Reativar versão anterior do DTO |
| Desligar versões antigas e rotas zumbi | Consumidores esquecidos perdem acesso | Medir tráfego; avisos `Sunset`; contato com consumidores | Reativar rota atrás de *feature flag* por tempo limitado |
| Restringir CORS | Aplicações legítimas deixam de funcionar no navegador | Levantar origens reais; lançar em homologação | Reverter allowlist anterior em janela |
| Bloquear acesso direto ao *backend* / mTLS | Interrupção de integrações internas e de *health checks* | Mapear chamadores; ativar por segmento | Reverter regra de rede/política |
| Desligar introspecção/*reflection* | Ferramentas de desenvolvimento deixam de funcionar | Manter ativas em dev/homologação | Reativar por configuração |
| Verificação de assinatura de *webhook* | Rejeição de eventos legítimos por relógio ou segredo | Janela de tolerância; sobreposição de segredos na rotação | Aceitar segredo anterior durante a rotação |
| *Fuzzing* de esquema em homologação | Dados de teste poluídos, carga indevida | T12, taxa máxima, dados descartáveis, janela | Restaurar *snapshot* do ambiente de teste |

## 12. Exemplos seguros e anti-padrões

**Faça — fixe algoritmos e valide claims (exemplo conceitual):**
```
validar_jwt(token,
  algoritmos_permitidos = ["RS256", "ES256"],   # nunca "none", nunca HS* com chave pública
  issuer   = "https://idp.example.com",
  audience = "api.example.com",
  jwks_uri = "https://idp.example.com/.well-known/jwks.json",  # URL fixa na config
  leeway_s = 60, exigir = ["exp", "nbf", "iss", "aud", "scope"])
```
**Não faça:** decodificar o *token* e confiar em `alg`, em `jku`/`jwk` do cabeçalho ou ignorar `aud`.

**Faça — verificação de objeto e tenant em toda consulta (pseudocódigo):**
```
obj = repo.buscar(id = id_da_rota, tenant_id = ctx.tenant_id)   # filtro no acesso a dados
se obj é nulo (inclui objeto de outro tenant): responder 404 + log authz.denied
se não policy.permite(ctx.sujeito, "ler", obj): responder 403 (mesmo tenant) + log authz.denied
```
**Não faça:** `repo.buscar(id)` seguido de retorno direto, ou confiar em ID imprevisível (UUID) como controle.

**Faça — esquema fechado de requisição e resposta (OpenAPI):**
```yaml
UsuarioAtualizar:
  type: object
  additionalProperties: false
  properties: { nome: {type: string, maxLength: 80} }   # role/tenant_id não são graváveis
```
**Não faça:** `Object.assign(usuario, req.body)` ou serializar a entidade inteira na resposta.

**Faça — CORS com allowlist:** `Access-Control-Allow-Origin: https://app.example.com` com `Vary: Origin`. **Não faça:** refletir `Origin` ou usar `*` com `Allow-Credentials: true`.

**Faça — assinatura de webhook com tolerância de tempo (conceitual):** `assinatura = HMAC-SHA256(segredo, timestamp + "." + corpo_bruto)`; comparar em tempo constante; recusar se `|agora - timestamp| > 300 s` ou se o ID do evento já foi visto. **Não faça:** comparar com `==`, ignorar *timestamp*, processar o evento duas vezes.

**Anti-padrões adicionais:** chave de API em URL; documentação interativa pública com ambiente de produção "Try it out" ativo; "segurança por obscuridade" de rotas administrativas; confiar em cabeçalho `X-User-Id` vindo do cliente; mesma chave para todos os serviços; erros com *stack trace*; paginação sem teto.

## 13. Exemplo de atuação do agente

> **Usuário:** Preciso saber se a nossa API de pedidos (SaaS multi-tenant, `P2`, produção) está segura. Tenho a especificação OpenAPI e acesso ao repositório.
>
> **Agente (`ACT-1`):** Vou começar pela análise passiva do repositório e da especificação, sem tocar a produção. Primeiro, confirme o escopo (G0): o repositório e os ambientes `dev` e `staging` são seus e posso analisá-los?
>
> **Usuário:** Sim, são nossos. Sou Rafael Lima, responsável técnico pela API.
>
> **Agente:** Registro a premissa de escopo (`ACT-1`, solicitante: Rafael Lima, responsável técnico; ativos: repositório, `dev` e `staging`), sem testes ativos nem acesso à produção.
>
> **Agente:** Resultado parcial (`ACT-1`, `E2`): a especificação declara 42 rotas; o roteador do código registra 47. Cinco rotas não declaradas (`/internal/export`, `/v1/orders/debug` e três em `/v0/`) — **API-001: FAIL**, hipótese de API sombra/zumbi a confirmar com o tráfego. O validador de JWT usa `algorithms=["RS256","HS256"]` e não verifica `aud` — **API-003: FAIL** (`E2`); o teste comportamental ainda não foi feito, então a severidade segue como confiança `Média`. Em `GET /orders/{id}` o filtro de tenant está na consulta — indício positivo, mas **API-005: NOT_TESTED** (sem evidência `E3`; não infiro `PASS`). Não há limite de taxa na rota de exportação — **API-011: FAIL**; **API-012: FAIL** (`E2`; paginação máxima existe, mas o corpo não tem limite, e "corpo sem limite" é `FAIL` pelo critério do requisito).
>
> Artefatos: rascunho de inventário (T02), achados `F-001` a `F-004` (T05) e plano de remediação (T06) com mudanças em modo observação primeiro.
>
> ⛔ **PARE.** Para validar BOLA/BFLA e `token` inválido preciso de testes ativos (`ACT-3`). Proponho executá-los somente em `staging`, com duas contas de teste de tenants distintos, taxa máxima de 5 req/s e sem *fuzzing* de carga. Isso exige um **T12 aprovado** (escopo, janela, contatos e critério de parada). Posso preparar o rascunho do T12 para aprovação pelo responsável pelo ativo, que conferirei campo a campo (alvos e exclusões, ações, janela, taxa, contas, contatos, critério de parada)? Não executarei nada ativo e não alterarei o *gateway* de produção sem T12/T07 aprovados.

## 14. Referências oficiais

- OWASP API Security Top 10 — edição 2023 — OWASP — https://owasp.org/API-Security/ — registro: REF-034. Estrutura a matriz da seção 2.1 e os requisitos API-001 a API-021.
- OWASP Application Security Verification Standard 5.0.0 — OWASP — https://owasp.org/www-project-application-security-verification-standard/ — registro: REF-031. Capítulos de autorização, *tokens* e API/serviços web alimentam os critérios de verificação.
- OWASP Cheat Sheet Series — contínuo — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. REST Security, JWT, GraphQL, CORS, SSRF Prevention, Mass Assignment e WebSocket Security.
- OWASP Web Security Testing Guide 4.2 — OWASP — https://owasp.org/www-project-web-security-testing-guide/ — registro: REF-035. Base dos testes de API de API-022.
- OWASP Non-Human Identities Top 10 2025 — OWASP — https://owasp.org/www-project-non-human-identities-top-10/ — registro: REF-044. Contexto de API-017 e API-C05.
- NIST SP 800-207, Zero Trust Architecture — NIST — https://csrc.nist.gov/pubs/sp/800/207/final — registro: REF-008. Autenticação por requisição e ausência de confiança por rede interna (API-016, API-017).
- NIST SP 800-53 Rev. 5 — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Famílias AC, IA e SC como mapeamento indicativo.
- NIST SP 800-115, Technical Guide to Information Security Testing and Assessment — NIST — https://csrc.nist.gov/pubs/sp/800/115/final — registro: REF-017. Método e cuidados para testes ativos (API-022).
- NIST SP 800-92, Guide to Computer Security Log Management — NIST — https://csrc.nist.gov/pubs/sp/800/92/final — registro: REF-016. Conteúdo de *logs* (API-021).
- NIST SP 800-52 Rev. 2, TLS Guidelines — NIST — https://csrc.nist.gov/pubs/sp/800/52/r2/final — registro: REF-013. TLS em APIs e gRPC (API-C02).
- MITRE CWE — versão vigente — MITRE — https://cwe.mitre.org/ — registro: REF-051. Classificação de BOLA, *mass assignment* e SSRF.
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls — registro: REF-046. Mapeamento indicativo para segmentação e inventário.
- OpenAPI Specification — OpenAPI Initiative — https://spec.openapis.org/ — registro: REF-102. Fonte de verdade do contrato (API-001).
- AsyncAPI Specification — AsyncAPI Initiative — https://www.asyncapi.com/ — registro: REF-103. Contrato de canais (API-C06).
- RFC 9457, Problem Details for HTTP APIs; RFC 6455, WebSocket Protocol; RFC 2104, HMAC — IETF — https://www.rfc-editor.org/ — registro: REF-104. Erros padronizados, WebSockets e assinatura de *webhooks*.
- SPIFFE — CNCF — https://spiffe.io/ — registro: REF-105. Identidade de *workload* (API-017).
- GraphQL Specification — GraphQL Foundation — https://graphql.org/ — registro: REF-106. Introspecção e execução (API-C01).
- gRPC Authentication Guide — gRPC Authors — https://grpc.io/ — registro: REF-107. Autenticação e TLS (API-C02).
- WHATWG Fetch Standard (protocolo CORS) — WHATWG — https://fetch.spec.whatwg.org/ — registro: REF-108. Semântica de CORS (API-015).

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M02 — Modelagem de ameaças e arquitetura | Fronteiras de confiança, fluxos de dados e casos de abuso que alimentam inventário e fluxos sensíveis | API-001, API-013, API-016 |
| M03 — Identidade, autenticação e autorização | Emissão de *tokens*, OAuth/OIDC, modelo de autorização e identidades de máquina; M06 valida e aplica no servidor de recursos | API-003, API-004, API-005, API-006, API-017 |
| M05 — Aplicações e lógica de negócio | Validação de entrada, injeções, SSRF em código (APP-008, dono), limites de negócio (APP-017, dono), CSRF, cabeçalhos HTTP e tratamento de erros da aplicação | API-009, API-010, API-013, API-014 |
| M07 — Dados, criptografia, chaves e segredos | Armazenamento e rotação de segredos de *webhook*, chaves de API e credenciais de terceiros | API-018, API-020, API-C04 |
| M08 — Bancos, caches, filas e armazenamento | *Hardening* de *brokers* e filas para APIs assíncronas | API-C06 |
| M10 — Redes, DNS, TLS e segmentação | TLS, WAF, DDoS, *egress* e segmentação que sustentam *gateway* e SSRF | API-014, API-015, API-016 |
| M11 — Cloud, containers e Kubernetes | Identidade de *workload*, *ingress* e *service mesh* | API-016, API-017 |
| M12 — DevSecOps, CI/CD | Dono do bloqueio de *merge*/*release* e da integração dos testes no pipeline (DSO-016) | API-001, API-022 |
| M14 — *Logging*, detecção e resposta | Infraestrutura de *logs*, alertas e resposta a incidentes | API-021 |
| M17 — Terceiros e fornecedores | Gestão contratual de fornecedores de APIs e aplicações conectadas | API-018, API-C05 |
| M18 — IA/LLM e agentes | APIs consumidas por agentes e ferramentas (MCP) seguem os mesmos requisitos de autenticação e autorização | API-004, API-005, API-006 |
| M20 — Testes, validação e auditoria | Programa de testes, DAST/*fuzzing* e gestão de evidências | API-022 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente API & Identity Security — instância APIs (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-B (RB-001, RB-004, RB-005, RB-006, RB-028, RB-055 a RB-059, RB-073) |
