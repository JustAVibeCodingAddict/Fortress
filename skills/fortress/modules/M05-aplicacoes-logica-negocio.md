# M05 — Segurança de aplicações e lógica de negócio

| Campo | Valor |
|---|---|
| ID | M05 |
| Código de requisitos | APP |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Application Security |
| Autor | Subagente Application Security (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Codificação segura, validação de entrada, injeções, XSS, CSRF, SSRF em código, desserialização, arquivos, lógica de negócio, cabeçalhos HTTP de segurança, tratamento de erros e segurança de clientes web, mobile e desktop |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), [modo-secure-build.md](../core/modo-secure-build.md), M02, M03, M06, M07, M08, M10, M12, M18, M20 |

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

**Objetivo.** Garantir que o código que a organização escreve (ou gera com IA) trate entrada não confiável, produza saída segura por contexto, imponha as regras de negócio no servidor e entregue clientes (web, mobile, desktop) que não carreguem segredos nem confiem em si mesmos. O módulo complementa as regras para agentes de codificação da seção 10 de [modo-secure-build.md](../core/modo-secure-build.md) sem repeti-las.

**Cobre:** validação de entrada e encoding de saída; injeções (SQL, NoSQL, comando de SO, LDAP, *template*/SSTI); XSS (refletido, armazenado, DOM) e CSP; CSRF; SSRF no código da aplicação; desserialização insegura; XXE; *path traversal*; *upload* de arquivos; ReDoS e erros de inteiro/memória; lógica de negócio (fluxo, preço/quantidade, corridas/TOCTOU, limites de uso, abuso de funcionalidades); cabeçalhos HTTP de segurança (exceto HSTS, que é obrigatório em todos os perfis por DEC-036; dono: M10 NET-022); tratamento de erros; desativação de *debug*/diagnóstico/*feature flags* em produção; segurança de clientes web, mobile (OWASP MASVS 2.x/MASTG) e desktop (incl. Electron); *binding* seguro genérico de objetos.

**Não cobre (módulo dono):**
- Autenticação, sessões, atributos de *cookies* de sessão, armazenamento de *tokens* de sessão e modelo de autorização: [M03](M03-identidade-autenticacao-autorizacao.md).
- Autorização por objeto/função/propriedade em APIs, *mass assignment*/BOPLA em APIs, validação de esquema de API, *rate limiting* de API, CORS, *webhooks*, GraphQL: [M06](M06-apis-integracoes.md).
- Gestão de segredos, chaves e criptografia: [M07](M07-dados-criptografia-chaves-segredos.md). Regras de BaaS/RLS e armazenamento: [M08](M08-bancos-caches-filas-armazenamento.md).
- HSTS (obrigatório em todos os perfis, DEC-036; dono: M10 NET-022), TLS, WAF, controle de saída de rede: [M10](M10-redes-dns-tls-segmentacao.md). IMDS e metadados de instância: [M11](M11-cloud-containers-kubernetes-iac.md).
- Pipeline de SAST/DAST e proteção de repositórios: [M12](M12-devsecops-cicd-repositorios.md); estratégia de testes: [M20](M20-testes-validacao-auditoria.md); dependências: [M13](M13-cadeia-suprimentos-dependencias.md).
- Segurança de aplicações LLM e de código gerado por IA (detalhes): [M18](M18-ia-llm-agentes.md). Logging e detecção: [M14](M14-logging-deteccao-resposta.md). Dados pessoais: [M16](M16-privacidade-protecao-dados.md).

**Sistemas abrangidos:** aplicações web server-rendered e SPA, *backends* de qualquer linguagem, *front-ends* de BaaS, aplicativos móveis (Android/iOS), aplicativos desktop (nativos e Electron/WebView), *scripts* e *jobs* internos que processam entrada externa.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Injeção (OWASP Top 10, categoria Injection; CWE-89, CWE-78) | Filtro de busca concatenado em consulta SQL ou em comando de SO | Leitura/alteração de dados, execução de comandos no servidor | APP-001, APP-002, APP-003 |
| XSS refletido, armazenado e DOM (CWE-79) | Comentário renderizado sem encoding; `innerHTML` com parâmetro da URL | Sequestro de ações do usuário, roubo de dados exibidos | APP-004, APP-005, APP-006, C01 |
| CSRF (CWE-352) | Página de terceiro dispara troca de e-mail com a sessão da vítima | Ações não intencionais em nome do usuário | APP-007 |
| SSRF (CWE-918; STRIDE: Elevation of Privilege) | Recurso "importar por URL" alcança serviço interno | Acesso a rede interna e a dados internos | APP-008 |
| Desserialização insegura e XXE (CWE-502, CWE-611) | Objeto serializado de cliente reconstruído com tipos arbitrários; XML com entidade externa | Execução de código, leitura de arquivos, SSRF | APP-009 |
| *Path traversal* e *upload* inseguro (CWE-22, CWE-434) | `../` em nome de arquivo; script enviado como "imagem" e servido da raiz web | Leitura/escrita de arquivos, execução de código | APP-010, APP-011, C03 |
| Negação de serviço por regex, inteiro e memória (CWE-1333, CWE-190, CWE-787) | Regex com retrocesso catastrófico; multiplicação de quantidade estoura inteiro | Indisponibilidade, corrupção de memória em código nativo | APP-012, C04 |
| Vazamento por erros, *debug* e diagnóstico (CWE-209, CWE-489) | *Stack trace* com caminho e consulta ao usuário; console de *debug* exposto | Reconhecimento, execução de código via console | APP-013, APP-014 |
| Adulteração da lógica de negócio (OWASP Top 10, Insecure Design) | Preço e desconto vindos do cliente; passo de pagamento pulado | Perda financeira, fraude | APP-015, APP-018 |
| Condição de corrida/TOCTOU (CWE-362) | Dois resgates simultâneos do mesmo cupom; saldo gasto duas vezes | Fraude e inconsistência de dados | APP-016, APP-018 |
| Abuso de funcionalidade (OWASP Automated Threats) | Convites em massa, reembolsos repetidos, farm de cupons | Prejuízo financeiro, spam, reputação | APP-017, APP-018, C07 |
| Segredo ou dado sensível no cliente (CWE-798, CWE-312) | Chave de serviço de BaaS no *bundle* JS ou no APK | Comprometimento do backend e dos dados | APP-019, APP-020 |
| Cliente desktop/mobile adulterável (MASVS) | Electron com `nodeIntegration` ligado carregando conteúdo remoto; atualização sem assinatura | Execução de código na máquina do usuário | APP-020, APP-021, C05 |
| Atribuição em massa e redirecionamento aberto (CWE-915, CWE-601) | Campo `role` aceito do formulário; parâmetro `next` aponta para site externo | Escalada de privilégio, *phishing* | APP-022 |
| Falha em detectar defeitos antes do *release* | Alteração sem revisão nem SAST em caminho sensível | Defeitos chegam à produção | APP-023 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo sistema com código próprio que receba entrada de usuário, arquivo, mensagem ou integração, ou que distribua cliente a terceiros. Em `SB` os requisitos são critérios de projeto e de aceite; em `AH` orientam a avaliação.

**`NOT_APPLICABLE` (exemplos aceitáveis, com evidência):**
- APP-007 (CSRF): API puramente *stateless* com autenticação por cabeçalho `Authorization` sem *cookies* de credencial, comprovado por inspeção do cliente e das respostas `Set-Cookie`.
- APP-011 (*upload*): sistema sem nenhum *endpoint* que aceite arquivo, comprovado por inventário de rotas.
- APP-020 e APP-021: sistema sem cliente móvel ou desktop distribuído.
- APP-009 (XXE): nenhum *parser* XML na base, comprovado por busca de dependências e código.

**Profundidade por perfil:**

| Perfil | Profundidade esperada |
|---|---|
| `P1` | Controles fundamentais: validação, consultas parametrizadas, auto-escaping, CSRF, SSRF/uploads básicos, erros sem vazamento, segredos fora do cliente, lógica de negócio no servidor, SAST local e revisão. CSP básica (`object-src 'none'`, `base-uri`, `frame-ancestors`, sem `unsafe-eval`; nonce/hash a partir de `P2`). Clientes móveis: grupos MASVS STORAGE, NETWORK e PLATFORM (APP-020). Evidência `E2` aceita; teste negativo (`E3`) nos fluxos de maior valor. |
| `P2` | Tudo de `P1` com `E3` para XSS/CSRF/SSRF/lógica de negócio, CSP com nonce/hash (APP-005), casos de abuso formais (`AB-`) para fluxos financeiros ou de convite, testes de concorrência, clientes móveis avaliados contra todos os grupos MASVS aplicáveis ao perfil de teste MAS (APP-020) e clientes desktop conforme APP-021. |
| `P3` | Tudo de `P2` mais DAST autenticado em homologação (`ACT-3` com T12), revisão independente de fluxos críticos, perfil MASVS-RESILIENCE quando houver risco de fraude no cliente, Trusted Types e COOP/COEP quando aplicáveis, *fuzzing* de *parsers* nativos. |

Sem informação suficiente, assumir `P2` e registrar a premissa ([triagem-perfis.md](../core/triagem-perfis.md)).

## 4. Requisitos obrigatórios

#### APP-001 — Validação de entrada no servidor por allowlist e esquema
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo ponto que receba dados de fora da fronteira de confiança (formulários, query string, cabeçalhos, corpo, arquivos, mensagens, filas, parâmetros de deep link).
- **Requisito:** Validar no servidor, antes de qualquer uso, cada entrada contra um esquema explícito (tipo, formato por allowlist, comprimento mínimo/máximo, intervalo numérico, enumerações fechadas); rejeitar (não "limpar") entradas fora do esquema com erro genérico 4xx; canonizar (Unicode, caminhos, URLs) antes de validar; tratar validação no cliente apenas como conveniência.
- **Verificação:** ACT-1: inspecionar rotas e *handlers* e confirmar um esquema de validação por entrada (biblioteca de esquema ou validação do framework) e limites de tamanho de corpo; ACT-2/ACT-3 (com T12, em não-produção): enviar valores fora de tipo, de tamanho e de enumeração a 3 rotas representativas e observar a rejeição.
- **Evidência:** Trecho redigido dos esquemas e saída de SAST (E2); registro dos testes negativos com requisição, resposta e ambiente (E3).
- **PASS:** Todas as rotas inventariadas validam entrada por esquema no servidor e os testes negativos são rejeitados com 4xx sem processamento.
- **FAIL:** Rota que usa entrada sem validação, valida só no cliente ou aceita campos acima dos limites. PARTIAL quando há esquema, mas faltam limites de tamanho ou enumerações fechadas.
- **Gates:** G1, G2, G5
- **Referências:** OWASP ASVS 5.0 (Validation and Sanitization); OWASP Cheat Sheet Series (Input Validation); CWE-20

#### APP-002 — Consultas parametrizadas e prevenção de injeção em SQL, NoSQL e LDAP
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Código que consulta banco relacional, NoSQL, diretório LDAP ou motor de busca com valores derivados de entrada.
- **Requisito:** Executar consultas somente por ORM/*query builder* parametrizado ou instruções preparadas; proibir concatenação ou interpolação de entrada em SQL, filtros NoSQL (objetos de consulta montados a partir de JSON do cliente sem esquema), filtros e DNs LDAP; identificadores dinâmicos (coluna, ordenação) só por allowlist; a conta do banco usada pela aplicação não deve ter privilégios de DDL nem de superusuário (permissões de banco: ver M08).
- **Verificação:** ACT-1: revisar 100% dos usos de SQL bruto e a saída de SAST fornecida; ACT-2: executar SAST (regras de injeção) pelo agente no repositório, com autorização registrada; ACT-3 (com T12, somente homologação): enviar entrada com aspas e operadores de consulta a campos de busca e confirmar tratamento como dado.
- **Evidência:** Relatório SAST sem achados de injeção abertos e lista dos usos de SQL bruto revisados (E2); teste negativo registrado (E3).
- **PASS:** Nenhuma consulta é montada por concatenação de entrada; usos de SQL bruto estão parametrizados ou usam allowlist; o teste de entrada hostil não altera o resultado da consulta.
- **FAIL:** Qualquer consulta montada com entrada não validada, ou teste que altera a semântica da consulta.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (SQL Injection Prevention; Query Parameterization); OWASP ASVS 5.0 (Injection prevention); CWE-89; CWE-90

#### APP-003 — Execução de comandos de SO e templates sem injeção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Código que invoca processos externos, *shell*, ou que renderiza *templates* com conteúdo influenciado por usuários.
- **Requisito:** Preferir bibliotecas nativas a executar processos; quando inevitável, invocar o executável com vetor de argumentos fixos (sem `shell=true`/`sh -c` e sem concatenação), com allowlist de valores e de opções, usuário sem privilégios e tempo limite; proibir que entrada de usuário componha o texto de um *template* (SSTI) ou seja avaliada por `eval`/equivalentes; usar motores de *template* com modo sandbox ou sem execução de código quando o usuário puder editar *templates*.
- **Verificação:** ACT-1: busca por `exec`, `system`, `popen`, `eval`, construtores de *template* a partir de *strings*; ACT-2: SAST executado pelo agente; ACT-3 (com T12, somente homologação): enviar metacaracteres de *shell* e marcadores de expressão de *template* inócuos (ex.: expressão aritmética) a campos relevantes e confirmar que não são interpretados.
- **Evidência:** Lista de usos de execução de processos com justificativa e saída SAST (E2); teste negativo (E3).
- **PASS:** Todo uso de processo externo usa argumentos fixos e allowlist; nenhum *template* é montado a partir de entrada; os testes não são interpretados.
- **FAIL:** Uso de shell com entrada concatenada, `eval` de entrada ou expressão de *template* avaliada.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (OS Command Injection Defense; Server-Side Template Injection); CWE-78; CWE-1336

#### APP-004 — Encoding de saída por contexto e auto-escaping
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicações que produzem HTML, JavaScript, CSS, URLs, JSON embutido, e-mail, PDF ou CSV com dados de usuário.
- **Requisito:** Usar o mecanismo de auto-escaping do framework/motor de *template* ativado por padrão; aplicar encoding específico do contexto (HTML, atributo, URL, JavaScript, CSS) quando a saída sair do caminho padrão; proibir APIs de saída "bruta" (`innerHTML`, `dangerouslySetInnerHTML`, `v-html`, `|safe`, `Html.Raw`, `document.write`) com dado de usuário, exceto após sanitização com biblioteca mantida e allowlist de elementos; neutralizar células de CSV/planilha que comecem com `=`, `+`, `-` ou `@` em exportações.
- **Verificação:** ACT-1: buscar as APIs de saída bruta e revisar cada ocorrência; ACT-2: SAST para XSS executado pelo agente; ACT-3 (com T12, somente homologação): inserir marcador inócuo (ex.: texto com `<` e `"`) em campos armazenados e refletidos e confirmar que é exibido como texto em cada contexto.
- **Evidência:** Lista de ocorrências de saída bruta com decisão (E2); capturas ou respostas do teste mostrando encoding (E3).
- **PASS:** Nenhum dado de usuário chega a *sink* de saída bruta sem sanitização aprovada; marcadores inócuos são exibidos como texto nos contextos testados.
- **FAIL:** Marcador interpretado como marcação ou código, ou *sink* bruto com dado de usuário sem sanitização.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (XSS Prevention; DOM based XSS Prevention); OWASP ASVS 5.0 (Output encoding); CWE-79

#### APP-005 — Política CSP (básica em P1; nonce ou hash a partir de P2) e implantação via report-only
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicações web que entregam HTML a navegadores.
- **Requisito:** Enviar `Content-Security-Policy` com `object-src 'none'`, `base-uri 'none'` (ou `'self'`) e `frame-ancestors` restritivo em todos os perfis; a partir de `P2`, `script-src` baseada em nonce (gerado por resposta, imprevisível) ou hash; em `P1`, `script-src` restrita a origens próprias é aceita como CSP básica, com nonce/hash como meta; não usar `'unsafe-eval'` em nenhum perfil nem `'unsafe-inline'` em `script-src` de `P2`/`P3` (somente com exceção temporária registrada, ver seção 10); introduzir ou endurecer a política primeiro com `Content-Security-Policy-Report-Only` e um coletor de relatórios, promovendo à aplicação somente após revisar as violações. ⛔ PARE: mudança de CSP em produção que possa quebrar a aplicação exige `ACT-6` (T07, T08) após ensaio em *report-only* e homologação.
- **Verificação:** ACT-2: inspecionar os cabeçalhos de resposta de páginas representativas (poucas requisições, alvo autorizado); ACT-1: confirmar que o nonce é gerado por resposta e injetado nos *templates*; ACT-3 (com T12, somente homologação): inserir marcador inócuo de *script* inline em campo refletido e confirmar bloqueio com relatório de violação.
- **Evidência:** Cabeçalhos observados e saída de avaliador de CSP (E2); em `P2`/`P3`, relatório de violação do teste de bloqueio e período de *report-only* sem violações legítimas (E3).
- **PASS:** `P1`: todas as páginas HTML enviam CSP básica (`object-src 'none'`, `base-uri`, `frame-ancestors`, sem `unsafe-eval`). `P2`/`P3`: todas as páginas HTML enviam CSP com nonce/hash sem `unsafe-inline`/`unsafe-eval` em `script-src`, e o teste de *script* inline é bloqueado (E3).
- **FAIL:** CSP ausente, permissiva (curinga, `unsafe-eval`; `unsafe-inline` em scripts em `P2`/`P3`) ou nonce reutilizável entre respostas; em `P1`, ausência de `object-src`/`base-uri`/`frame-ancestors`. PARTIAL quando a política existe somente em *report-only* sem plano de promoção.
- **Gates:** G1, G2, G5
- **Referências:** W3C Content Security Policy Level 3; OWASP Cheat Sheet Series (Content Security Policy); OWASP ASVS 5.0 (Web frontend security)

#### APP-006 — Cabeçalhos HTTP de segurança essenciais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda resposta HTTP de aplicação web ou API servida a navegadores (HSTS é obrigatório em todos os perfis por DEC-036; dono: M10 NET-022; atributos de *cookies* em M03).
- **Requisito:** Enviar `X-Content-Type-Options: nosniff`, proteção contra *framing* por `Content-Security-Policy: frame-ancestors` (com `X-Frame-Options` apenas como compatibilidade), `Referrer-Policy` restritiva (ex.: `strict-origin-when-cross-origin` ou mais estrita), `Permissions-Policy` que desabilite recursos não usados (câmera, microfone, geolocalização) e `Cache-Control: no-store` em respostas com dados sensíveis; definir `Content-Type` correto com `charset` e remover cabeçalhos que revelem versão de servidor/framework.
- **Verificação:** ACT-2: coletar cabeçalhos de 3 a 5 URLs (página pública, autenticada, erro, API, arquivo estático) com requisições de leitura; ACT-1: confirmar que a configuração é centralizada (middleware/proxy), não por rota; registrar a presença de `Strict-Transport-Security` nas mesmas respostas HTTPS e remeter o estado a M10 NET-022.
- **Evidência:** Saída redigida dos cabeçalhos por URL e configuração versionada (E2).
- **PASS:** Todas as URLs amostradas apresentam os cabeçalhos exigidos com valores que atendem ao requisito e não expõem versão.
- **FAIL:** Ausência de qualquer cabeçalho exigido em resposta HTML, ou valores permissivos sem exceção registrada. PARTIAL quando cobre apenas parte das rotas.
- **Gates:** G2, G5
- **Referências:** OWASP Secure Headers Project; OWASP Cheat Sheet Series (HTTP Headers); MDN/IETF (Referrer-Policy, Permissions-Policy)

#### APP-007 — Proteção contra CSRF com SameSite e token
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicações que autenticam por *cookie* (ou credencial enviada automaticamente pelo navegador) e executam ações que alteram estado.
- **Requisito:** Exigir token anti-CSRF imprevisível e vinculado à sessão (padrão *synchronizer* ou *double-submit* assinado) em toda requisição que altere estado, aliado a `SameSite=Lax` ou `Strict` no *cookie* de sessão (atributos de *cookie*: M03); nunca alterar estado em métodos `GET`/`HEAD`; validar `Origin`/`Fetch Metadata` (`Sec-Fetch-Site`) como camada adicional; rejeitar com 403 e registrar evento.
- **Verificação:** ACT-1: confirmar o middleware de CSRF e a cobertura de todas as rotas de mutação; ACT-3 (com T12, contas de teste, homologação): repetir uma mutação sem token, com token de outra sessão e com `Origin` externo e confirmar recusa; repetir com token válido e confirmar sucesso.
- **Evidência:** Configuração do middleware e lista de rotas de mutação com cobertura (E2); teste negativo e positivo registrados (E3).
- **PASS:** Toda rota de mutação autenticada por *cookie* recusa requisições sem token válido e a mutação legítima funciona.
- **FAIL:** Mutação aceita sem token, token não vinculado à sessão ou alteração de estado via `GET`.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (Cross-Site Request Forgery Prevention); OWASP ASVS 5.0 (Web frontend security); CWE-352

#### APP-008 — SSRF no código: allowlist de destino e resolução controlada
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Funcionalidades em que o servidor faz requisições a URLs, hosts ou endereços influenciados por usuário (importação por URL, *webhooks* de saída, pré-visualização de link, renderização de PDF/imagem, conversores).
- **Requisito:** Este é o requisito dono de SSRF em código (DEC-031; M06 API-014 trata só o específico de API e remete a este). Dois modos explícitos: (1) **allowlist** (padrão): aceitar destinos somente por allowlist de esquema, host e porta (preferir identificadores internos em vez de URL livre), resolver o DNS no servidor, validar o IP resultante contra faixas proibidas (*loopback*, *link-local*, privadas, metadados) e conectar ao IP validado, impedindo *DNS rebinding*; (2) **URLs cadastradas por clientes** (*callbacks*/*webhooks* de saída em que a allowlist é inviável): bloqueio de faixas proibidas após a resolução, com fixação do IP resolvido na conexão, saída por *proxy* de saída dedicado, sem seguir redirecionamentos, esquema `https` e validação repetida a cada entrega. Em ambos os modos: desabilitar ou revalidar redirecionamentos (no modo 2, desabilitar), limitar tamanho, tipo de conteúdo e tempo da resposta e não devolver ao usuário o corpo bruto de destinos internos. A proteção de IMDS e de saída de rede é tratada em M11 e M10; este requisito cobre a lógica no código.
- **Verificação:** ACT-1: inventariar chamadas HTTP de saída com destino derivado de entrada e revisar a allowlist; ACT-3 (com T12, somente homologação): fornecer destinos de faixa privada, `localhost` e um redirecionamento para faixa privada e confirmar recusa (usar apenas endereços de documentação ou serviço de teste do próprio ambiente).
- **Evidência:** Inventário de pontos de saída e código da validação (E2); registro dos testes de recusa (E3).
- **PASS:** Todo ponto de saída com destino influenciável aplica o modo 1 ou o modo 2 conforme o caso (allowlist e validação do IP resolvido; ou bloqueio de faixas após resolução com IP fixado, *proxy* de saída e sem redirecionamentos), e os destinos proibidos são recusados (E3 em `P2`/`P3`).
- **FAIL:** Destino livre sem validação, validação apenas por texto da URL, lista de bloqueio sem fixação do IP resolvido, ou redirecionamento para faixa proibida aceito.
- **Gates:** G1, G2, G5
- **Referências:** OWASP Cheat Sheet Series (Server-Side Request Forgery Prevention); OWASP Top 10 (Server-Side Request Forgery); CWE-918

#### APP-009 — Desserialização segura e parsers XML sem entidades externas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Código que desserializa dados de fontes não confiáveis (objetos nativos, YAML, pickle/Marshal, Java serialization, `BinaryFormatter`, XML, mensagens de filas, *cookies*, cache).
- **Requisito:** Não desserializar dados não confiáveis com formatos que reconstruam tipos arbitrários; usar formatos de dados puros (JSON com esquema, Protobuf) e carregadores seguros (ex.: `safe_load` de YAML); quando houver desserialização nativa inevitável, aplicar allowlist de tipos e verificação de integridade assinada antes do *parse*; configurar *parsers* XML para desabilitar DTD e entidades externas e limitar expansão de entidades.
- **Verificação:** ACT-1: busca por APIs de desserialização perigosas e por construtores de *parser* XML sem configuração segura; ACT-2: SAST executado pelo agente; ACT-3 (com T12, somente homologação): enviar documento XML inócuo que declare entidade externa apontando para um arquivo de teste inexistente e confirmar que é rejeitado.
- **Evidência:** Lista de desserializações e configurações de *parser* (E2); teste negativo do XML (E3).
- **PASS:** Nenhuma desserialização de tipo arbitrário sobre dado não confiável e todos os *parsers* XML com DTD/entidades externas desabilitados; teste negativo rejeitado.
- **FAIL:** Desserialização perigosa sobre entrada externa ou *parser* XML que resolve entidades externas.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (Deserialization; XML External Entity Prevention); CWE-502; CWE-611

#### APP-010 — Prevenção de path traversal e acesso a arquivos por identificador
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Código que lê, escreve, move ou serve arquivos usando nomes, caminhos ou extensões influenciados por usuário (download, exportação, extração de arquivos compactados, leitura de *templates*).
- **Requisito:** Referenciar arquivos por identificador opaco mapeado no servidor, não por caminho do usuário; quando houver caminho, canonizar e confirmar que o resultado está contido no diretório-base permitido; rejeitar separadores, `..` e *bytes* nulos; ao extrair arquivos compactados, validar cada entrada contra o diretório de destino (*zip slip*) e limitar tamanho total, número de entradas e razão de expansão; exigir autorização do dono do arquivo no servidor (modelo de autorização: M03).
- **Verificação:** ACT-1: revisar chamadas de sistema de arquivos com entrada e a rotina de extração; ACT-3 (com T12, somente homologação): requisitar nomes com sequências de subida de diretório e um arquivo compactado de teste com entrada de caminho externo e confirmar recusa.
- **Evidência:** Código da validação de caminho e limites de extração (E2); testes de recusa (E3).
- **PASS:** Acesso a arquivos usa identificador ou caminho confinado e os testes de travessia e extração são recusados.
- **FAIL:** Caminho do usuário usado sem confinamento, ou extração que escreve fora do destino.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (File Upload; Input Validation); OWASP ASVS 5.0 (File handling); CWE-22; CWE-23

#### APP-011 — Upload de arquivos: tipo, tamanho e armazenamento fora da raiz web
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer *endpoint* ou componente que receba arquivos de usuários.
- **Requisito:** Aplicar limites de tamanho (por arquivo e total) e de quantidade antes de bufferizar; validar tipo por allowlist de extensões e por conteúdo (*magic bytes*), sem confiar em `Content-Type` do cliente; gerar o nome de armazenamento no servidor (aleatório) e guardar o original apenas como metadado; armazenar fora da raiz web ou em *object storage* privado, servindo por *handler* autenticado com `Content-Disposition: attachment` e `X-Content-Type-Options: nosniff`; reprocessar imagens quando possível (remover metadados e conteúdo ativo); varredura de malware conforme APP-C03.
- **Verificação:** ACT-1: revisar o *handler* de upload e a configuração de armazenamento/servidor web; ACT-3 (com T12, contas de teste, homologação): enviar arquivo acima do limite, extensão fora da allowlist e arquivo com extensão permitida e conteúdo divergente e confirmar recusa; confirmar que um arquivo aceito não é executável nem servido com tipo ativo.
- **Evidência:** Configuração e código do *handler* (E2); registro dos testes de recusa e do cabeçalho de resposta do download (E3).
- **PASS:** Limites e allowlist aplicados no servidor, nome gerado no servidor, armazenamento fora da raiz executável e testes de recusa bem-sucedidos.
- **FAIL:** Aceita tipo fora da allowlist, preserva nome do cliente no caminho, armazena em diretório executável/servido diretamente, ou não limita tamanho.
- **Gates:** G1, G2, G5
- **Referências:** OWASP Cheat Sheet Series (File Upload); OWASP ASVS 5.0 (File handling); CWE-434

#### APP-012 — Limites de recursos, ReDoS e erros de inteiro/memória
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Código que processa entrada de tamanho ou complexidade variável, usa expressões regulares sobre entrada, realiza aritmética com quantidades/valores ou roda em linguagens sem segurança de memória.
- **Requisito:** Definir limites de tamanho de corpo, profundidade de JSON/XML, itens de lista, tempo de execução e memória por requisição; não aplicar regex com quantificadores aninhados/ambíguos a entrada não limitada (usar motor de tempo linear ou tempo limite); validar faixas e verificar *overflow* em aritmética de quantidade, preço e índices (usar tipos de precisão adequada, decimais para dinheiro); em código C/C++ ou *unsafe*, exigir verificação de limites, compilação com *sanitizers* nos testes e proibir funções sem checagem de tamanho. Recomenda-se linguagem memory-safe para código nativo novo (APP-C04).
- **Verificação:** ACT-1: revisar regex sobre entrada, configuração de limites e uso de funções inseguras; ACT-2: SAST/*linters* executados pelo agente; ACT-3 (com T12, somente homologação, carga limitada): enviar entrada longa e repetitiva a campos validados por regex e confirmar tempo de resposta limitado, sem teste de carga ou DoS.
- **Evidência:** Configuração de limites e relatório SAST (E2); medição de tempo de resposta do teste (E3).
- **PASS:** Limites configurados e documentados, nenhuma regex vulnerável identificada ou todas com tempo limitado, e aritmética de valores protegida contra estouro.
- **FAIL:** Regex catastrófica sobre entrada não limitada, ausência de limite de corpo ou estouro de inteiro explorável em fluxo de valor.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (Denial of Service; Input Validation); CWE-1333; CWE-190; CWE-787

#### APP-013 — Tratamento de erros sem vazamento de informação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda aplicação que responde a usuários ou clientes.
- **Requisito:** Capturar exceções em um tratador global que devolva mensagem genérica e um identificador de correlação, sem *stack trace*, consulta SQL, caminho de arquivo, versão ou nome de usuário/host internos; falhar de forma fechada (negar) quando um controle de segurança lançar erro; registrar o detalhe em *log* interno sem segredos nem dados pessoais desnecessários (requisitos de log: M14); páginas de erro padrão do servidor/framework substituídas.
- **Verificação:** ACT-2: provocar erros de leitura (rota inexistente, método inválido, corpo malformado) e inspecionar as respostas; ACT-1: revisar o tratador global e confirmar o comportamento *fail closed* nos *middlewares* de segurança.
- **Evidência:** Respostas de erro redigidas (E2); revisão do tratador global (E2). Teste de falha de controle com negação observada (E3) em `P2`/`P3`.
- **PASS:** Nenhuma resposta de erro amostrada contém detalhes internos e falha de controle de segurança resulta em negação.
- **FAIL:** Resposta com *stack trace*, SQL, caminhos ou versão; controle que libera acesso quando falha.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (Error Handling); OWASP ASVS 5.0 (Error handling); CWE-209

#### APP-014 — Debug, diagnóstico e feature flags desativados ou protegidos em produção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicações com modo de *debug*, consoles administrativos de framework, *endpoints* de diagnóstico/métricas/saúde detalhada, documentação interativa de API e *feature flags*.
- **Requisito:** Desabilitar *debug* e recarga automática em produção por configuração de ambiente versionada; remover ou restringir (rede interna e autenticação) *endpoints* de diagnóstico, *heap dump*, *profiler*, consoles e documentação de API; expor na saúde pública apenas estado mínimo; manter *feature flags* com valor padrão seguro (desligado), alteráveis só por papel autorizado e sem permitir ao cliente ligar funcionalidade interna por parâmetro.
- **Verificação:** ACT-1: revisar a configuração do ambiente de produção e a lista de rotas/*actuators*; ACT-2: requisitar caminhos comuns de diagnóstico (poucas requisições de leitura, alvo autorizado) e confirmar 404/403.
- **Evidência:** Configuração de produção redigida e resultado das requisições (E2).
- **PASS:** Modo de *debug* desligado em produção, nenhum *endpoint* de diagnóstico acessível sem autenticação e flags com padrão seguro.
- **FAIL:** *Debug* ativo, console/diagnóstico acessível publicamente ou *flag* controlável pelo cliente.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (Error Handling; Logging); OWASP ASVS 5.0 (Configuration); CWE-489; CWE-215

#### APP-015 — Fluxo de negócio e valores calculados impostos no servidor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Fluxos com estado ou valor (compra, checkout, cadastro em etapas, aprovação, assinatura, transferência, desconto).
- **Requisito:** Calcular no servidor preço, desconto, frete, impostos, total, moeda e permissões a partir de dados autoritativos (catálogo, tabela de planos), ignorando valores correspondentes enviados pelo cliente; validar quantidade (inteiro positivo, mínimo/máximo, sem negativos) e identificadores de itens; modelar o fluxo como máquina de estados no servidor, de modo que cada passo verifique o estado anterior e a transição permitida (sem pular, repetir ou voltar a etapas já concluídas); recalcular o total no momento da confirmação do pagamento.
- **Verificação:** ACT-1: revisar o código de checkout/fluxo e identificar qualquer valor financeiro lido do corpo da requisição; ACT-3 (com T12, contas de teste, homologação): enviar quantidade negativa, preço e desconto alterados e chamada direta ao passo final sem passos intermediários e confirmar recusa ou valor recalculado.
- **Evidência:** Revisão do cálculo e da máquina de estados (E2); casos de abuso executados com resultado (E3).
- **PASS:** Nenhum valor financeiro ou transição de estado é aceito do cliente e os casos de adulteração e de salto de etapa são recusados.
- **FAIL:** Preço/total/desconto vindo do cliente, quantidade fora do intervalo aceita, ou etapa final executável sem pré-requisitos. PARTIAL quando a validação cobre apenas parte dos fluxos de valor.
- **Gates:** G1, G2, G5
- **Referências:** OWASP Top 10 (Insecure Design); OWASP Web Security Testing Guide (Business Logic Testing); OWASP ASVS 5.0 (Business logic)

#### APP-016 — Condições de corrida, TOCTOU e idempotência em operações críticas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Operações que consomem recurso limitado ou alteram saldo/estoque/estado (resgate de cupom, saque, transferência, reserva, pagamento, convite de uso único, criação com unicidade).
- **Requisito:** Garantir atomicidade por restrição transacional no armazenamento (restrição `UNIQUE`, atualização condicional `UPDATE ... WHERE saldo >= valor`, bloqueio otimista por versão ou `SELECT ... FOR UPDATE`) em vez de verificar e depois agir no código da aplicação; exigir chave de idempotência em operações de pagamento/criação expostas a repetição, persistida com resultado; tornar consumidores de filas/*webhooks* idempotentes; tratar *token* de uso único com consumo atômico.
- **Verificação:** ACT-1: revisar operações críticas à procura de padrão "ler, verificar, gravar" sem restrição transacional; ACT-3 (com T12, contas de teste, homologação, concorrência baixa e limitada, sem estresse): disparar de 5 a 20 requisições simultâneas de resgate único e confirmar que apenas uma tem sucesso, e reenviar a mesma chave de idempotência e confirmar resultado único.
- **Evidência:** Esquema/consultas com restrições e revisão do código (E2); resultado do teste concorrente e da repetição idempotente (E3).
- **PASS:** Em teste concorrente apenas uma operação de uso único é efetivada, saldo/estoque não ficam negativos e a repetição com mesma chave não duplica efeito.
- **FAIL:** Resgate ou débito duplicado, saldo negativo, ou ausência de idempotência em operação de pagamento. NOT_TESTED quando não houve teste concorrente.
- **Gates:** G2, G5
- **Referências:** OWASP Web Security Testing Guide (Business Logic Testing); OWASP ASVS 5.0 (Business logic); CWE-362; CWE-367

#### APP-017 — Limites de uso e controles contra abuso de funcionalidades
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Funcionalidades abusáveis em escala ou por repetição: cupons e promoções, convites e indicações, reembolsos e estornos, e-mails/SMS disparados pelo sistema, cadastro, busca/exportação, geração de relatórios.
- **Requisito:** Definir e impor no servidor, por conta, por organização e por recurso, limites de quantidade, valor e frequência (ex.: um cupom por cliente, teto diário de reembolso, número máximo de convites, intervalo mínimo entre envios); exigir aprovação ou reautenticação para operações de alto valor (reembolso acima de limite, exportação em massa); registrar e alertar tentativas que atinjam limites (detecção: M14); impedir que funcionalidades de envio sejam usadas para spam ou enumeração (resposta uniforme quanto à existência de e-mails/contas). Este requisito é o dono dos limites de negócio por fluxo sensível (DEC-031/RB-056); M06 API-013 o referencia e acrescenta só o específico de API (quotas por cliente de API e identificação dos fluxos no inventário). *Rate limiting* específico de API: M06; defesa contra *credential stuffing*: M03.
- **Verificação:** ACT-1: mapear funcionalidades abusáveis (T03, casos AB-) e confirmar os limites no código/configuração; ACT-3 (com T12, contas de teste, homologação): exceder cada limite definido e confirmar recusa com mensagem controlada e evento registrado.
- **Evidência:** Matriz de funcionalidades abusáveis com limites definidos (E1/E2); resultados dos testes de excesso (E3).
- **PASS:** Cada funcionalidade abusável inventariada tem limite imposto no servidor e o teste de excesso é recusado com evento registrado.
- **FAIL:** Funcionalidade abusável sem limite, limite aplicado apenas no cliente, ou operação de alto valor sem aprovação.
- **Gates:** G1, G2, G5
- **Referências:** OWASP Automated Threats to Web Applications; OWASP Web Security Testing Guide (Business Logic Testing); OWASP ASVS 5.0 (Business logic)

#### APP-018 — Casos de abuso testáveis e testes negativos automatizados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo fluxo de negócio que mova valor, dados ou privilégio e toda funcionalidade nova que trate entrada externa.
- **Requisito:** Registrar para cada fluxo de valor ao menos um caso de abuso (`AB-NNN` no [T03](../templates/T03-modelo-ameacas.md)) com ator malicioso, objetivo, passo do fluxo abusado e resultado esperado de defesa; implementar cada caso como teste automatizado negativo executado no pipeline (ex.: quantidade negativa, repetição de resgate, passo fora de ordem, entrada fora do esquema, reuso de token), e manter os testes ao lado do código; o resultado alimenta o plano de testes ([T09](../templates/T09-plano-testes.md)) com `TC-` rastreáveis ao `AB-`. A estratégia geral de testes pertence a M20; o pipeline, a M12.
- **Verificação:** ACT-1: comparar a lista de fluxos de valor com os `AB-` e os testes existentes e executar a suíte de testes; ACT-3 (com T12, quando a execução usar ambiente vivo): reexecutar casos de abuso prioritários em homologação.
- **Evidência:** Lista de `AB-` com ligação a `TC-`/testes automatizados (E1/E2); relatório de execução dos testes negativos (E3).
- **PASS:** Todo fluxo de valor inventariado tem ao menos um caso de abuso com teste negativo automatizado aprovado no pipeline.
- **FAIL:** Fluxo de valor sem caso de abuso ou teste, ou teste negativo desativado/ignorado para passar o *build*. PARTIAL quando há casos documentados sem automação.
- **Gates:** G1, G2, G5
- **Referências:** OWASP Cheat Sheet Series (Abuse Case); OWASP SAMM 2.x (Security Testing; Threat Assessment); OWASP ASVS 5.0 (Business logic)

#### APP-019 — Segredos, chaves privilegiadas e dados sensíveis fora do cliente
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicações com cliente web (bundle JS, HTML, *source maps*), móvel ou desktop distribuído, inclusive *front-ends* que acessam *backend-as-a-service*.
- **Requisito:** Não incluir no cliente (bundle, variáveis de build públicas, *source maps*, recursos do APK/IPA, binário desktop, repositório do *front-end*) chaves privilegiadas, chaves de serviço de BaaS com papel de administrador, segredos de API de terceiros, credenciais de banco ou chaves de assinatura; permitir apenas identificadores públicos desenhados para exposição (ex.: chave anônima/publicável) e protegidos por regras de servidor; mover operações que exijam segredo para o servidor; não manter dados sensíveis no armazenamento do navegador além do necessário (`localStorage`, `IndexedDB`), nem em URLs, e usar `Cache-Control: no-store` e `autocomplete` adequado em campos sensíveis; publicar *source maps* de produção apenas em acesso restrito. Gestão e rotação dos segredos: M07; regras de RLS/políticas de BaaS: M08; tokens de sessão: M03.
- **Verificação:** ACT-2: varrer o *bundle*, os *source maps*, o pacote móvel/desktop e o repositório com *secret scanning* executado pelo agente (ACT-1 se o relatório for fornecido pelo responsável); ACT-1: inspecionar variáveis públicas de build e confirmar que as chaves expostas são do tipo público e que o BaaS aplica regras de acesso (verificação das regras em M08).
- **Evidência:** Relatório de varredura do artefato de cliente (E2); lista das chaves públicas esperadas com seu papel (E2).
- **PASS:** O artefato de cliente não contém segredo nem chave privilegiada e os identificadores públicos presentes têm papel limitado confirmado.
- **FAIL:** Qualquer segredo, chave de serviço ou credencial privilegiada no cliente; nesse caso, tratar como vazamento (revogar/rotacionar conforme M07 e abrir incidente se houver uso indevido).
- **Gates:** G1, G2, G5
- **Referências:** OWASP MASVS 2.x (MASVS-STORAGE); OWASP ASVS 5.0 (Web frontend security); OWASP Top 10 (Cryptographic Failures); CWE-798

#### APP-020 — Clientes móveis alinhados ao OWASP MASVS
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicativos Android/iOS (nativos, híbridos, multiplataforma) distribuídos a usuários.
- **Requisito:** Avaliar e tratar o aplicativo contra os grupos do OWASP MASVS 2.x (STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, PRIVACY), definindo em T01/T03 o perfil de teste MAS (MASTG v2; o MASVS v2 não tem níveis); em `P1`, no mínimo STORAGE, NETWORK e PLATFORM, e os demais grupos aplicáveis a partir de `P2`; armazenar credenciais e tokens apenas em *keystore*/*keychain* do SO; não registrar dados sensíveis em *logs* nem em *backups* automáticos quando indevido; validar todo dado vindo de *deep links*, *intents*, componentes exportados e WebViews (desabilitar acesso a arquivos e JavaScript quando não necessários, restringir origens); exigir TLS e, quando risco justificar, *certificate pinning* com plano de rotação (TLS no servidor: M10); manter `debuggable` e *backups* sensíveis desativados em *builds* de produção; permissões mínimas.
- **Verificação:** ACT-1: revisão do código fornecido; ACT-2: análise estática do pacote e do manifesto (ex.: MobSF) executada pelo agente, e revisão do código de armazenamento, WebView e *deep links*; ACT-3 (com T12, dispositivo/emulador de teste e *build* de homologação): testes dinâmicos MASTG de armazenamento, tráfego e componentes exportados.
- **Evidência:** Relatório estático e estado por controle MASVS aplicável ao perfil de teste, registrado no T11 (E2); resultados dos testes dinâmicos (E3, exigidos em `P2`/`P3`).
- **PASS:** Controles MASVS aplicáveis ao perfil de teste MAS definido, com estado por controle no T11, sem falha aberta Alto/Crítico e sem segredos no pacote.
- **FAIL:** Credenciais em armazenamento não protegido, componente exportado sem validação, `debuggable` em produção ou tráfego sem TLS. NOT_TESTED para testes dinâmicos não autorizados.
- **Gates:** G2, G5
- **Referências:** OWASP MASVS 2.x (REF-032); OWASP MASTG v2 (REF-033, perfis de teste)

#### APP-021 — Clientes desktop: atualização assinada, IPC e Electron endurecido
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicativos desktop distribuídos (nativos, Electron, Tauri, WebView embarcado).
- **Requisito:** Distribuir binários e atualizações assinados, com verificação da assinatura e da integridade pelo cliente antes de aplicar e canal TLS; proibir atualizações sem verificação ou por canal não autenticado; proteger IPC e portas locais com autenticação e validação de entrada (sem *socket* local aberto a qualquer processo ou página web); em Electron: `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true`, API exposta por *preload* mínima e validada (sem expor `ipcRenderer` inteiro), `webSecurity` ativo, CSP no renderizador, carregar apenas conteúdo local ou allowlist de origens, bloquear navegação e `window.open` inesperados e não executar conteúdo remoto com acesso a Node; não armazenar segredos no pacote (APP-019).
- **Verificação:** ACT-1: revisar `BrowserWindow`/`webPreferences`, *preload*, tratadores IPC e o processo de assinatura e atualização; ACT-3 (com T12, ambiente de teste): tentar aplicar pacote de atualização com assinatura inválida em ambiente de teste e confirmar recusa.
- **Evidência:** Configuração do Electron e do atualizador (E2); registro do teste de recusa de atualização inválida (E3).
- **PASS:** Opções de isolamento ativas, IPC validado, atualização verificada por assinatura e teste de assinatura inválida recusado.
- **FAIL:** `nodeIntegration` ligado com conteúdo não confiável, `contextIsolation` desligado, atualização sem verificação de assinatura ou IPC sem validação.
- **Gates:** G2, G5
- **Referências:** Electron Security (guia oficial); OWASP Cheat Sheet Series (Secure Product Design); OWASP ASVS 5.0 (Configuration)

#### APP-022 — Binding seguro de objetos e redirecionamentos validados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Código que mapeia entrada para objetos/modelos (formulários, JSON, ORM) e que redireciona para destinos informados em parâmetros (`next`, `returnUrl`, `redirect_uri` da aplicação).
- **Requisito:** Mapear entrada para objetos apenas por DTO/esquema de campos permitidos (allowlist de propriedades graváveis), nunca ligando diretamente o corpo ao modelo persistente; campos sensíveis (papel, tenant, preço, status, dono) definidos exclusivamente no servidor; redirecionar somente para caminhos relativos ou destinos de allowlist, validando a URL já resolvida; para respostas HTTP, impedir injeção de quebra de linha em cabeçalhos (CRLF); gerar URLs absolutas (*link* de redefinição de senha, e-mails, redirecionamentos) a partir de base configurada, nunca de `Host`/`X-Forwarded-Host` do pedido, validar `Host` contra allowlist e aceitar `X-Forwarded-*` só de *proxies* confiáveis. BOPLA e *mass assignment* em APIs: M06; este requisito cobre o *binding* genérico na aplicação.
- **Verificação:** ACT-1: revisar *binders* e uso de `Object.assign`, `update(**request)`, atributos *fillable*/*permit* e *handlers* de redirecionamento; ACT-3 (com T12, contas de teste, homologação): enviar campo extra (`role`) em criação/edição, destino externo em `next` e requisição com `Host` alterado em fluxo de redefinição (conferir que o *link* gerado usa a base configurada) e confirmar descarte/recusa.
- **Evidência:** Lista de DTOs/campos permitidos e lógica de redirecionamento (E2); testes negativos (E3).
- **PASS:** Campos fora da allowlist são ignorados ou recusados, campos sensíveis não são graváveis pelo cliente, redirecionamentos externos não allowlistados são recusados e URLs absolutas não derivam de `Host`/`X-Forwarded-Host` do pedido.
- **FAIL:** Modelo persistente ligado diretamente à entrada, campo sensível alterável pelo cliente, redirecionamento aberto ou URL absoluta construída a partir do cabeçalho `Host` não validado.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (Mass Assignment; Unvalidated Redirects and Forwards); CWE-915; CWE-601; CWE-644

#### APP-023 — Regras de SAST específicas da aplicação e revisão dos caminhos sensíveis
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda alteração de código da aplicação, incluindo código gerado por IA (mesmos gates; detalhes em M18).
- **Requisito:** Garantir que o SAST usado cubra as categorias de regra exigidas para a linguagem e o *framework* da aplicação (injeção, XSS, desserialização, segredos, criptografia fraca, SSRF, *path traversal*) e que as alterações em caminhos sensíveis definidos no T03 (entrada externa, autorização, dinheiro, arquivos, clientes) recebam revisão humana focada nesses riscos; triar cada achado (corrigir, justificar falso positivo com registro, ou registrar exceção `T10`) e proibir desabilitar regras, *linters* ou testes de segurança para obter *build* aprovado. A revisão de código obrigatória por pessoa distinta do autor é do M12 DSO-004; os limiares de bloqueio de *merge*/*release* e a integração dos testes no pipeline são do M12 DSO-016 (`gates.md` G2-1/G2-2); o programa de SAST é do M20 TST-005.
- **Verificação:** ACT-1: comparar a configuração de regras com o *baseline* para detectar desativações e verificar a triagem dos achados e o histórico de revisão das alterações em caminhos sensíveis; ACT-2: executar o SAST no escopo pelo agente (ACT-1 se a saída for fornecida pelo responsável).
- **Evidência:** Relatório SAST com triagem e registro de revisão da alteração sensível (E2).
- **PASS:** SAST cobre as categorias exigidas para a linguagem/*framework*, nenhum achado `Crítico`/`Alto` novo fica sem correção ou exceção aprovada, nenhuma regra é desativada sem registro e há revisão humana nas alterações em caminhos sensíveis.
- **FAIL:** Categoria de regra exigida ausente, achado `Crítico`/`Alto` ignorado, regra de segurança desativada sem decisão registrada, ou alteração em caminho sensível sem revisão. `BLOCKED` quando não há ferramenta ou acesso (registrar o que desbloquearia); `NOT_TESTED` quando a ferramenta existe e não foi executada.
- **Gates:** G2, G5
- **Referências:** NIST SSDF SP 800-218 (PW.7; PW.8); OWASP SAMM 2.x (Implementation; Verification); OWASP ASVS 5.0

## 5. Recomendações condicionais

#### APP-C01 — Trusted Types contra XSS baseado em DOM
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** SPAs ou páginas com muita manipulação de DOM, quando houver *sinks* de DOM (`innerHTML`, `eval`-like) em código próprio ou de bibliotecas e o navegador-alvo suportar Trusted Types.
- **Requisito:** Recomenda-se ativar `require-trusted-types-for 'script'` na CSP com políticas nomeadas e mínimas (sanitização por biblioteca mantida), começando em *report-only*; manter a política compatível com os navegadores suportados e registrar as violações. Mudança em produção: ⛔ PARE e `ACT-6`.
- **Verificação:** ACT-2: verificar o cabeçalho; ACT-1: revisar as políticas Trusted Types e os *sinks* remanescentes; ACT-3 (com T12, somente homologação): provocar atribuição de string a *sink* e confirmar bloqueio.
- **Evidência:** Cabeçalho e código das políticas (E2); relatório de violação do teste (E3).
- **PASS:** Trusted Types imposto, *sinks* só aceitam objetos tipados por política revisada e o teste é bloqueado.
- **FAIL:** Gatilho presente sem adoção nem decisão registrada; política que aceita qualquer string.
- **Gates:** G2, G5
- **Referências:** W3C Trusted Types; OWASP Cheat Sheet Series (DOM based XSS Prevention)

#### APP-C02 — COOP, COEP e isolamento de origem cruzada
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Aplicações que exibam dados sensíveis em contexto de janela, usem `SharedArrayBuffer`/*timers* de alta resolução ou abram janelas de terceiros (OAuth, pagamento).
- **Requisito:** Recomenda-se enviar `Cross-Origin-Opener-Policy: same-origin` (ou `same-origin-allow-popups` quando houver pop-ups necessários), `Cross-Origin-Embedder-Policy` e `Cross-Origin-Resource-Policy` coerentes, testando fluxos de login e pagamento em homologação antes de produção (⛔ PARE: produção exige `ACT-6`).
- **Verificação:** ACT-2: inspecionar cabeçalhos; ACT-3 (com T12, homologação): validar fluxos com janelas e recursos de terceiros após a ativação.
- **Evidência:** Cabeçalhos observados (E2); teste funcional dos fluxos (E3).
- **PASS:** Cabeçalhos presentes, fluxos legítimos funcionam e o isolamento de origem é efetivo (`crossOriginIsolated` quando requerido).
- **FAIL:** Gatilho presente sem adoção nem decisão registrada, ou ativação que quebra fluxo crítico sem plano.
- **Gates:** G2, G5
- **Referências:** WHATWG HTML Standard (COOP/COEP); web.dev (cross-origin isolation); OWASP Secure Headers Project

#### APP-C03 — Varredura de malware e desarme de conteúdo em uploads
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Arquivos enviados que serão baixados por outros usuários, processados por serviços internos ou abertos por equipe (documentos, imagens, arquivos compactados).
- **Requisito:** Recomenda-se varrer cada arquivo aceito com motor de antimalware em área de quarentena antes de torná-lo disponível, descartar arquivos suspeitos com evento registrado e, quando cabível, reconstruir documentos (CDR) ou reencodar imagens; processar arquivos em *sandbox* com privilégios mínimos e limites de recursos.
- **Verificação:** ACT-1: revisar fluxo de quarentena e configuração do motor; ACT-3 (com T12, homologação): enviar arquivo de teste padrão de antimalware (inofensivo) e confirmar bloqueio.
- **Evidência:** Configuração e fluxo (E2); registro do teste de bloqueio (E3).
- **PASS:** Arquivos só ficam disponíveis após varredura e o arquivo de teste é bloqueado.
- **FAIL:** Gatilho presente sem varredura nem decisão registrada.
- **Gates:** G2, G5
- **Referências:** OWASP Cheat Sheet Series (File Upload); OWASP ASVS 5.0 (File handling)

#### APP-C04 — Linguagens memory-safe e hardening para código nativo novo
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Criação de novos componentes nativos que processem entrada externa (parsers, codecs, protocolos, serviços de rede, bibliotecas embarcadas).
- **Requisito:** Recomenda-se escolher linguagem com segurança de memória (ex.: Rust, Go, Java, C#, Swift) para código novo; quando C/C++ for necessário, usar *flags* de *hardening* do compilador, AddressSanitizer/UBSan nos testes, *fuzzing* contínuo dos *parsers* e isolamento por privilégios mínimos; registrar a justificativa da escolha da linguagem.
- **Verificação:** ACT-1: revisar decisão de linguagem, *flags* de compilação e configuração de *sanitizers*/*fuzzing*; ACT-3 (com T12, ambiente de teste): executar *fuzzing* limitado em *parser* representativo.
- **Evidência:** Registro de decisão, *flags* e relatório de *sanitizers*/*fuzzing* (E2).
- **PASS:** Decisão de linguagem registrada e, em C/C++, *hardening*, *sanitizers* e *fuzzing* ativos no pipeline.
- **FAIL:** Componente nativo novo exposto a entrada externa sem justificativa de linguagem nem *hardening*.
- **Gates:** G1, G2, G5
- **Referências:** CISA/NSA (memory safe languages guidance); OWASP Cheat Sheet Series (C-Based Toolchain Hardening); CWE-787

#### APP-C05 — Resiliência do cliente (anti-tampering) quando houver risco de fraude no cliente
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Aplicativos móveis/desktop de pagamento, bancário, jogos com economia real, DRM, ou que mantenham lógica de valor no cliente.
- **Requisito:** Recomenda-se aplicar controles MASVS-RESILIENCE proporcionais (detecção de dispositivo adulterado, integridade do aplicativo, ofuscação, proteção contra depuração) como camada adicional, sem tratá-los como fronteira de segurança; manter a decisão de negócio e a autorização no servidor e planejar as consequências de falso positivo (usuários legítimos).
- **Verificação:** ACT-1: revisar controles adotados e modelo de ameaça de fraude no cliente; ACT-3 (com T12, dispositivo de teste): testes MASTG de resiliência.
- **Evidência:** Modelo de ameaça e resultados dos testes MASTG de resiliência (E2/E3).
- **PASS:** Controles definidos e testados e nenhuma decisão de segurança depende apenas do cliente.
- **FAIL:** Lógica de valor/autorização executada apenas no cliente protegida só por ofuscação.
- **Gates:** G2, G5
- **Referências:** OWASP MASVS 2.x (MASVS-RESILIENCE); OWASP MASTG

#### APP-C06 — Subresource Integrity e controle de scripts de terceiros
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Páginas que carregam scripts ou estilos de CDN/terceiros (analytics, widgets, pagamento, tag managers). Em páginas de pagamento, o inventário, a autorização e a detecção de alteração dos *scripts* são obrigatórios e deixam de ser condicionais (referência técnica de controles: PCI DSS v4.0.1, 6.4.3 e 11.6.1; sem alegar conformidade).
- **Requisito:** Recomenda-se hospedar recursos críticos na própria origem ou aplicar `integrity` (SRI) com `crossorigin` a recursos estáticos de terceiros, restringir origens permitidas na CSP e inventariar scripts de terceiros com responsável; em páginas de pagamento, monitorar alterações dos scripts carregados. Cadeia de suprimentos e dependências: M13.
- **Verificação:** ACT-1: listar elementos `<script>`/`<link>` externos e verificar `integrity` e CSP; ACT-2: confirmar que a página carrega apenas origens da lista.
- **Evidência:** Inventário de scripts de terceiros e HTML/CSP redigidos (E2).
- **PASS:** Todo recurso externo estático tem SRI ou está justificado e a CSP restringe as origens.
- **FAIL:** Script de terceiro sem controle em página sensível.
- **Gates:** G2, G5
- **Referências:** W3C Subresource Integrity; OWASP Cheat Sheet Series (Third Party Javascript Management)

#### APP-C07 — Antiautomação e verificação adicional em fluxos de alto abuso
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Fluxos públicos com histórico ou risco de abuso automatizado (cadastro, cupons, convites, recuperação, formulários de contato, compra de itens escassos).
- **Requisito:** Recomenda-se adicionar controles proporcionais à fricção aceitável (desafio antiautomação, prova de trabalho, verificação de e-mail/telefone, limites por dispositivo ou rede, análise de risco por comportamento), sempre além, e nunca no lugar, dos limites impostos por APP-017, com avaliação de acessibilidade e privacidade dos controles (privacidade: M16).
- **Verificação:** ACT-1: revisar controles e métricas de abuso; ACT-3 (com T12, homologação): confirmar que requisições automatizadas simples excedem o limite e são desafiadas, sem estresse.
- **Evidência:** Configuração dos controles e métricas de abuso antes/depois (E2/E3).
- **PASS:** Controles ativos nos fluxos listados e abuso automatizado simples é contido nos testes.
- **FAIL:** Gatilho presente sem adoção nem decisão registrada.
- **Gates:** G2, G5
- **Referências:** OWASP Automated Threats to Web Applications; OWASP Web Security Testing Guide (Business Logic Testing)

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Triagem (ACT-0/ACT-1).** Registrar perfil, linguagens/frameworks, tipos de cliente e dados tratados (T01). Escolher framework com auto-escaping, ORM parametrizado e biblioteca de validação por esquema como padrão. Artefato: T01.
2. **Mapear fluxos e abusos (ACT-0).** Para cada fluxo de valor, privilégio ou funcionalidade abusável, escrever casos de abuso `AB-` (APP-015 a APP-018). Artefato: T03.
3. **Definir o esqueleto seguro (ACT-4).** Implementar *middleware* único para cabeçalhos (APP-006), CSP em *report-only* com nonce (APP-005), CSRF (APP-007), tratador global de erros (APP-013), limites de corpo (APP-012) e configuração de *debug* por ambiente (APP-014). Artefato: código e configuração versionados.
4. **Implementar com os padrões seguros (ACT-4).** Esquemas de validação (APP-001), consultas parametrizadas (APP-002, APP-003), saída (APP-004), SSRF, desserialização, arquivos (APP-008 a APP-011), máquina de estados e cálculo no servidor (APP-015), restrições transacionais e idempotência (APP-016), limites de uso (APP-017), DTOs (APP-022). Nunca colocar segredo no cliente (APP-019). Artefato: código.
5. **Escrever os testes negativos (ACT-4).** Um teste por caso de abuso e por controle de entrada/saída (APP-018). Artefato: testes e T09.
6. **SAST e revisão no PR (ACT-1/ACT-2).** Executar SAST local, triar achados e solicitar revisão humana em alterações sensíveis (APP-023). Gate G2. Artefato: relatório SAST (T11).
7. **Clientes (ACT-1; ACT-3 em homologação).** Para mobile/desktop, preencher checklist MASVS e revisar configuração Electron e atualização (APP-020, APP-021). ⛔ PARE: testes dinâmicos de cliente e DAST ativo exigem T12 aprovado (`ACT-3`).
8. **Testes pré-release (ACT-3).** ⛔ PARE: obter T12 (escopo, janela, contas de teste, critérios de parada) antes de DAST ativo ou testes de abuso em ambiente vivo; preferir homologação. Executar casos de abuso, XSS/CSRF/SSRF/upload e concorrência limitada. Gate G5. Artefato: T09, T11, achados `F-`.
9. **Promoção da CSP e deploy.** Revisar relatórios de violação do *report-only* e só então promover. ⛔ PARE: mudança de CSP, cabeçalhos e remoção de *debug* em produção é `ACT-6` (T07, T08).
10. **Notas de segurança da entrega (ACT-0).** Listar requisitos tocados e estados; o que não foi testado fica `NOT_TESTED`.

### 6.2 Assess & Harden

1. **Escopo e autorização (ACT-0).** Confirmar G0, perfil e alvos. Sem autorização para teste ativo, limitar-se a `ACT-1`. Artefato: T01, T12 quando houver `ACT-3`.
2. **Inventário (ACT-1).** Listar rotas, pontos de entrada (arquivo, fila, deep link), clientes distribuídos, chamadas de saída, *sinks* de saída bruta, desserializações e fluxos de valor. Artefato: T02.
3. **Análise estática (ACT-1/ACT-2).** Executar SAST e *secret scanning* no código e nos artefatos de cliente; revisar manualmente os 100% de SQL bruto, execução de processos e *sinks* brutos. Estado inicial de cada requisito: `NOT_TESTED` até haver evidência.
4. **Inspeção passiva (ACT-2).** Coletar cabeçalhos, CSP, respostas de erro e caminhos de diagnóstico com poucas requisições a alvo autorizado (APP-005, APP-006, APP-013, APP-014).
5. **Revisão da lógica de negócio (ACT-1).** Ler fluxos de valor, procurar valores do cliente, transições sem verificação de estado e padrões "ler, verificar, gravar" (APP-015, APP-016, APP-017). Registrar hipóteses com confiança `Baixa` até reprodução.
6. **Testes ativos (ACT-3).** ⛔ PARE: solicitar T12 (escopo, janela, contas de teste, contatos, critérios de parada). Sem aprovação, marcar os requisitos de verificação comportamental como `NOT_TESTED`/`BLOCKED`. Com aprovação, executar em homologação: entradas hostis inócuas, CSRF, SSRF com endereços de teste, upload, concorrência limitada. Nunca DoS, estresse nem alteração de dados reais.
7. **Achados e priorização (ACT-0).** Registrar `F-` com severidade conforme [risco-excecoes.md](../core/risco-excecoes.md), confiança e evidência `EV-`. Artefato: T05, T11.
8. **Plano de correção (ACT-0).** Priorizar por risco: segredos no cliente e injeção/desserialização/SSRF primeiro; lógica de negócio e XSS em seguida; cabeçalhos e CSP por último (em *report-only*). Artefato: T06.
9. **Aprovação e correção.** ⛔ PARE: aprovação humana do plano. Correções em dev (`ACT-4`), homologação (`ACT-5`, aprovação do responsável técnico) e produção (`ACT-6`, T07 + T08, janela e rollback).
10. **Revalidação (ACT-1/ACT-3).** Reexecutar testes negativos e SAST para cada achado corrigido; fechar `F-` apenas com evidência da força exigida.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| SAST multilinguagem | Semgrep, CodeQL, SonarQube | ACT-2 (ACT-1 se a saída for fornecida pelo responsável) | Falsos positivos e negativos; exige regras ajustadas à linguagem e ao *framework*; não detecta falhas de lógica de negócio. |
| SAST por linguagem | Bandit (Python), gosec (Go), Brakeman (Rails), ESLint security plugins (JS/TS), SpotBugs/Find Security Bugs (Java) | ACT-2 (ACT-1 se a saída for fornecida) | Cobrem padrões conhecidos; configurar para falhar em `Alto`/`Crítico`. |
| Secret scanning de artefatos de cliente | gitleaks, trufflehog (com verificação ativa desligada, ex.: `--no-verification`; a validade é confirmada pelo dono do segredo — PRH-10), inspeção de *bundle*/APK/IPA | ACT-2 (ACT-1 se o relatório for fornecido) | Executar sobre o artefato publicado e os *source maps*; segredos encontrados são tratados via M07. |
| DAST passivo | OWASP ZAP em modo *baseline*/passivo, avaliadores de cabeçalhos e CSP | ACT-2 fora de produção e com limites explícitos (sem formulários nem autenticação, escopo de URLs e taxa); em produção, ACT-3 | Poucas requisições a alvo autorizado; avisos de cabeçalhos não substituem teste de comportamento. |
| DAST ativo | OWASP ZAP (varredura ativa), Burp Suite, Nuclei | ACT-3 | ⛔ PARE: exige T12; preferir homologação com contas e dados de teste; nunca produção sem janela e critérios de parada. |
| Análise de aplicativos móveis | MobSF, MASTG (testes manuais), Frida/objection em ambiente de teste | ACT-2 (estática, pacote fornecido) / ACT-3 (dinâmica) | Análise dinâmica em dispositivo de teste com T12; resultados dependem da versão do SO e do *build*. |
| Fuzzing | AFL++, libFuzzer, Jazzer, Atheris | ACT-3 | Em ambiente isolado; foco em *parsers* e código nativo; tempo e recursos limitados. |
| Testes automatizados de abuso | Testes de integração (xUnit, pytest, Jest), *scripts* de concorrência limitada | ACT-3 quando contra ambiente vivo | Executar no pipeline com dados sintéticos; sem estresse. |
| Análise de CSP e relatórios | Coletor de relatórios CSP/Report-To, avaliadores de CSP | ACT-2 | Violações em *report-only* orientam a promoção; ruído de extensões de navegador. |
| Verificação de Electron | Electronegativity, revisão manual de `webPreferences` | ACT-2 (ferramenta) / ACT-1 (revisão manual) | Complementar com revisão manual do *preload* e IPC. |

Verificar a disponibilidade e o escopo autorizado antes de executar; nada é instalado ou executado fora do escopo (G0).

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Relatório SAST com triagem | E2 | Saída da ferramenta (SARIF/JSON) mais registro de decisão por achado | Remover trechos com segredos e caminhos internos desnecessários |
| Esquemas de validação e lista de rotas | E2 | Exportar do código/OpenAPI e comparar com inventário | Sem dados reais em exemplos |
| Cabeçalhos HTTP e CSP por URL | E2 | Requisições de leitura a 3–5 URLs; saída de avaliador | Omitir cookies e tokens |
| Testes negativos (XSS, CSRF, SSRF, upload, injeção, abuso) | E3 | Registro de requisição/resposta, data, ambiente, conta de teste e resultado | Marcadores inócuos; sem *payloads* armados; redigir IDs e tokens |
| Teste concorrente e de idempotência | E3 | Saída do *script* (nº de requisições, nº de sucessos) e estado final do dado | Usar dados sintéticos |
| Relatório de varredura do cliente (bundle, APK/IPA, binário) | E2 | `secret scanning` e inspeção do artefato publicado | Nunca copiar o segredo; registrar tipo, local e *hash* parcial |
| Checklist MASVS/MASTG | E2 (estático) / E3 (dinâmico) | Preencher por controle com estado e evidência | Redigir identificadores de dispositivo |
| Configuração de ambiente de produção (debug, flags, diagnóstico) | E2 | Exportar configuração e listar rotas expostas | Remover segredos |
| Casos de abuso `AB-` e ligação a `TC-` | E1/E2 | T03 e T09 | Sem dados pessoais reais |
| Relatório de violações CSP em *report-only* | E2 | Coletor de relatórios por período definido | Anonimizar URLs com identificadores |

Todas as evidências são registradas em T11 com ID `EV-NNN`, conforme [evidencias-estados.md](../core/evidencias-estados.md).

## 9. Critérios PASS/FAIL

**Decisão de gate e agregação:** algoritmo de [gates.md](../core/gates.md) §2 (`FAIL`/`PARTIAL` sem exceção levam a `REPROVADO`; qualquer obrigatório aplicável em `NOT_TESTED`/`BLOCKED` sem exceção leva a `BLOQUEADO`); este módulo não os redefine. O domínio é `PASS` somente se todos os requisitos obrigatórios aplicáveis estiverem `PASS` com a força de evidência exigida em [evidencias-estados.md](../core/evidencias-estados.md) (controles comportamentais em `P2`/`P3` exigem `E3`). `NOT_TESTED` e `BLOCKED` não se convertem em `PASS`. `NOT_APPLICABLE` exige justificativa verificável.

**Falhas tipicamente `Crítico`/`Alto` neste domínio (orientação; a pontuação segue [risco-excecoes.md](../core/risco-excecoes.md)):**
- Injeção explorável (SQL, comando de SO, SSTI), desserialização insegura de entrada externa, XXE com leitura de arquivos, SSRF que alcança serviços internos ou metadados: `Crítico`.
- Segredo ou chave de serviço privilegiada no cliente com acesso a dados de produção: `Crítico`.
- Adulteração de preço/valor ou salto de etapa que gere perda financeira; resgate/débito duplicado por corrida: `Alto` a `Crítico`, conforme valor.
- XSS armazenado em área autenticada; CSRF em ação sensível; *upload* que permite execução; *path traversal* de leitura: `Alto`.
- Console de *debug* ou diagnóstico exposto; Electron com Node habilitado em conteúdo remoto; atualização sem verificação de assinatura: `Alto` a `Crítico`.
- Ausência de limite de uso em funcionalidade de custo ou fraude; *stack trace* com dados sensíveis; CSP ausente: `Médio` a `Alto`, conforme exposição.

## 10. Exceções e escalonamento

- **Podem ser excepcionados (T10, prazo curto e controles compensatórios):** `unsafe-inline`/`unsafe-eval` temporário na CSP para código legado (compensar com migração planejada, `frame-ancestors`, saneamento rigoroso e monitoramento de violações); cabeçalhos específicos incompatíveis com integração de terceiros (compensar com isolamento de origem); regex legada com tempo limite imposto na camada de infraestrutura. Não adotar APP-C03 com gatilho presente em `P2`/`P3` exige decisão registrada com compensações (tipos restritos, download como anexo), e não `EXC-`.
- **Não podem ser excepcionados:** segredos ou chaves privilegiadas no cliente; consultas SQL montadas com entrada não validada em produção; desserialização insegura de entrada externa; valor financeiro vindo do cliente; *debug*/console exposto em produção.
- **Quem aprova:** autoridade mínima da tabela de [risco-excecoes.md](../core/risco-excecoes.md) §8 (por severidade residual e perfil); prazos e duração de exceções conforme §6 e §9 do mesmo arquivo. Este módulo acrescenta: em `P2`/`P3`, parecer de Application Security, e quem implementa a mudança não aprova a própria exceção.
- **Escalonar:** achado `Crítico` com indício de exploração ou segredo exposto vai ao fluxo de incidente (M14) e à rotação (M07); questão jurídica sobre dados pessoais é fora do escopo da skill (parte técnica em M16); conflito com M06 ou M03 ao agente principal.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Ativar CSP estrita | Bloqueio de scripts/estilos legítimos, quebra de páginas | *Report-only* primeiro, nonce em *templates*, homologação, janela | Reverter cabeçalho para a versão anterior ou para *report-only* via configuração |
| Validação rígida por esquema | Rejeição de clientes e integrações legítimas | Registrar rejeições em modo de observação, versionar esquema, comunicar integradores | Flag de configuração para modo observação; reverter versão do esquema |
| Token anti-CSRF e `SameSite` | Falhas em fluxos de terceiros e formulários embutidos | Inventariar fluxos cross-site, homologar, exceção por rota registrada | Reverter para configuração anterior com exceção temporária formal |
| Restrição de SSRF por allowlist | Quebra de integrações e *webhooks* legítimos | Levantar destinos reais por *logs*, adicionar à allowlist com revisão | Reverter lista anterior (versionada) |
| Restrições transacionais e idempotência | Migração de esquema, bloqueios, deadlocks | Testar em cópia sanitizada, migração online, tempo limite | Migração reversível; remover restrição somente com plano de dados |
| Limites de uso e antiautomação | Bloqueio de usuários legítimos, queda de conversão | Limites calibrados com dados, mensagens claras, canal de suporte | Ajustar/relaxar limite por configuração |
| Remover debug/diagnóstico | Perda de visibilidade para equipe operacional | Mover para canal interno autenticado | Reabilitar em rede interna com T07 |
| Endurecer Electron/WebView | Extensões e integrações deixam de funcionar | Revisar API do *preload*, testes de regressão | Versão anterior do aplicativo e canal de atualização assinado |
| Correção de upload (tipos/armazenamento) | Arquivos antigos inacessíveis ou rejeitados | Migrar arquivos legados em lote, manter acesso via *handler* | Reverter *handler*; manter armazenamento privado |

Toda mudança em produção segue [autorizacao-mudancas.md](../core/autorizacao-mudancas.md): T07 e T08 aprovados antes da execução (`ACT-6`).

## 12. Exemplos seguros e anti-padrões

Exemplos ilustrativos, com valores fictícios.

**Consulta parametrizada (faça) versus concatenação (não faça)**

```python
# FAÇA: valor tratado como dado
cur.execute("SELECT id, nome FROM clientes WHERE email = %s", (email,))

# NÃO FAÇA: entrada concatenada na consulta
cur.execute("SELECT id, nome FROM clientes WHERE email = '" + email + "'")
```

**Execução de processo (faça) versus shell com entrada (não faça)**

```python
# FAÇA: vetor de argumentos fixos, sem shell, com tempo limite
subprocess.run(["convert-tool", "--input", caminho_validado], shell=False, timeout=10, check=True)

# NÃO FAÇA: shell com string montada a partir de entrada
subprocess.run("convert-tool --input " + nome_do_usuario, shell=True)
```

**Resgate de cupom atômico (faça) versus verificar e depois gravar (não faça)**

```sql
-- FAÇA: transação; a restrição garante um único resgate por cliente e o limite global
BEGIN;
UPDATE cupons SET usos = usos + 1 WHERE id = :cupom AND usos < limite;  -- exigir 1 linha afetada
INSERT INTO resgates (cupom_id, cliente_id) VALUES (:cupom, :cliente);  -- UNIQUE (cupom_id, cliente_id)
COMMIT;  -- ROLLBACK se o UPDATE afetar 0 linhas ou o INSERT violar a unicidade

-- NÃO FAÇA (na aplicação): SELECT usos; se usos < limite, depois UPDATE (janela de corrida)
```

**CSP com nonce e cabeçalhos essenciais (exemplo de valor)**

```http
Content-Security-Policy: default-src 'self'; script-src 'nonce-R4nd0mPorRespostaEXAMPLE' 'strict-dynamic'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

**Electron (faça)**

```javascript
new BrowserWindow({ webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true, preload: caminhoPreload } });
```

| Anti-padrão | Por que falha | Correção |
|---|---|---|
| Preço, desconto ou total enviados pelo cliente | O cliente controla o valor | Calcular no servidor (APP-015) |
| Sanitizar "removendo coisas ruins" por regex | Contornável; falhas por contexto | Allowlist e encoding por contexto (APP-001, APP-004) |
| CSP com `'unsafe-inline'` e curinga | Não impede XSS | Nonce/hash e `report-only` (APP-005) |
| Chave de serviço do BaaS no *bundle* | Dá acesso administrativo a qualquer visitante | Operar no servidor; só chave pública (APP-019) |
| `Object.assign(modelo, req.body)` | Atribuição em massa de campos sensíveis | DTO com allowlist (APP-022) |
| Validar CSRF só em `POST` e alterar estado em `GET` | Mutação sem token | Mutações por método não seguro com token (APP-007) |
| Tratar IP da URL como segura por conter "example.com" | Validação textual contornável | Validar o IP resolvido (APP-008) |
| `catch (e) { return e.stack }` | Vaza internos | Mensagem genérica e correlação (APP-013) |
| Desativar a regra do SAST para passar o *build* | Remove o controle | Corrigir ou registrar exceção (APP-023) |

## 13. Exemplo de atuação do agente

**Contexto:** `AH`. Usuário: "Revise a segurança do nosso e-commerce (Node.js + SPA + app móvel) antes da Black Friday." Perfil assumido `P2` (clientes, pagamento por terceiro; premissa registrada).

**Agente:** Triagem: `AH`, `P2`, módulos tocados M05 (e referência a M03, M06, M07). Começo com `ACT-1` (leitura de código e do pacote do app) e peço autorização para o que for ativo.

> Inventário (`ACT-1`): 41 rotas, 6 pontos de saída HTTP, 2 desserializações, 3 usos de `innerHTML`, 1 upload de imagem, 1 fluxo de checkout.
> - APP-002: `PASS` (E2): SQL parametrizado; 2 usos de SQL bruto revisados.
> - APP-004: `FAIL` (E2): `innerHTML` com nome de produto (dado de usuário) em `ResumoCarrinho`, *sink* bruto sem sanitização, que é `FAIL` pelo critério do requisito (achado `F-001`, severidade `Alto`, confiança `Média`, ainda sem reprodução).
> - APP-015: `FAIL` (E2): `POST /checkout` lê `total` e `desconto` do corpo (achado `F-002`, severidade potencial `Crítico`, confiança `Média` até reprodução em homologação, `ACT-3` com T12).
> - APP-016: `NOT_TESTED`: resgate de cupom usa verificar-e-gravar; falta teste concorrente.
> - APP-019: `FAIL` (E2): chave de serviço do BaaS nos *source maps* publicados (`F-003`, `Crítico`); recomendo rotação imediata conforme M07 e abertura de ponto de atenção para M14 caso haja uso indevido.
> - APP-011, APP-007, APP-008: `NOT_TESTED` (comportamento exige `ACT-3`).
> - APP-020: `BLOCKED`: sem acesso ao *build* de homologação do app.
>
> Artefatos: T05 (relatório com `F-001` a `F-003`), T11 (`EV-001` a `EV-004`), T06 (plano de remediação com `REM-` ordenado por risco).
>
> ⛔ **PARE.** Para confirmar `F-001`, `F-002` e testar APP-007, APP-008, APP-011 e APP-016 preciso executar `ACT-3` em **homologação** com contas de teste e concorrência limitada (sem estresse). Preciso de T12 aprovado (escopo, janela, contatos e critérios de parada) e de acesso ao *build* de homologação do app. Sem isso, esses requisitos permanecem `NOT_TESTED`/`BLOCKED`. A correção de `F-003` (rotacionar e remover a chave) é uma mudança que exige T07/T08 se feita em produção (`ACT-6`); aguardo sua aprovação.

**Usuário:** "Aqui está o T12 preenchido e aprovado por Marina Alves, dona do sistema e comandante designada para este engajamento: alvo `hml.exemplo.test` (exclui produção e o gateway de pagamento de terceiros), ações permitidas: marcadores inócuos, CSRF, SSRF com endereços de teste, upload e até 20 requisições simultâneas no resgate de cupom; janela até sexta 18h; contas de teste `qa-01` e `qa-02`; contatos técnico e de emergência informados; critério de parada: qualquer dado real ou erro 5xx recorrente."

**Agente:** Conferi a autoridade (a aprovação vem do responsável pelo ativo designado, no canal combinado, e não de autodeclaração) e os campos do T12 (alvos e exclusões, ações, janela, taxa, contas, contatos, critérios de parada, tratamento de dados): completo. Registrado `AUT-001`. Executo apenas o escopo do T12 em homologação (`ACT-3`), com 10 requisições simultâneas no resgate de cupom e marcadores inócuos em campos de texto. Resultado e novos estados serão atualizados no T11; qualquer sinal de dados reais ou impacto fora do escopo interrompe o teste e segue o fluxo de incidente.

## 14. Referências oficiais

- OWASP Application Security Verification Standard (ASVS) 5.0.0 — OWASP — https://owasp.org/www-project-application-security-verification-standard/ — registro: REF-031. Base dos requisitos de validação, saída, lógica de negócio e arquivos (APP-001 a APP-022).
- OWASP MASVS 2.x e MASTG — OWASP — https://mas.owasp.org/ — registro: REF-032 (MASVS v2.1.0) e REF-033 (MASTG v2.0.0). Base de APP-020 e APP-C05.
- OWASP Web Security Testing Guide (WSTG) 4.2 — OWASP — https://owasp.org/www-project-web-security-testing-guide/ — registro: REF-035. Testes de lógica de negócio e de injeção (APP-015 a APP-018).
- OWASP Cheat Sheet Series — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Prevenção de SQL injection, XSS, CSRF, SSRF, desserialização, XXE, upload, erros e CSP.
- OWASP Top 10:2025 — OWASP — https://owasp.org/Top10/2025/ — registro: REF-037. Categorias de ameaça da seção 2.
- OWASP SAMM 2.x — OWASP — https://owaspsamm.org/ — registro: REF-045. Maturidade de verificação e avaliação de ameaças (APP-018, APP-023).
- MITRE CWE — MITRE — https://cwe.mitre.org/ — registro: REF-051. Classificação de fraquezas citadas.
- NIST SSDF SP 800-218 v1.1 — NIST — https://csrc.nist.gov/pubs/sp/800/218/final — registro: REF-002. Práticas PW.7/PW.8 de revisão e testes de código (APP-023).
- NIST SP 800-115 (Technical Guide to Information Security Testing and Assessment) — NIST — https://csrc.nist.gov/pubs/sp/800/115/final — registro: REF-017. Planejamento de testes ativos em ACT-3.
- OWASP Secure Headers Project — OWASP — https://owasp.org/www-project-secure-headers/ — registro: REF-098. Valores de cabeçalhos de APP-006 e APP-C02.
- OWASP Automated Threats to Web Applications — OWASP — https://owasp.org/www-project-automated-threats-to-web-applications/ — registro: REF-099. Abuso de funcionalidades (APP-017, APP-C07).
- W3C Content Security Policy Level 3 e Trusted Types — W3C — https://www.w3.org/TR/CSP3/ — registro: REF-100. Diretivas de APP-005 e APP-C01.
- PCI DSS v4.0.1 — PCI Security Standards Council — https://www.pcisecuritystandards.org/document_library/ — registro: REF-084. Referência técnica de controles 6.4.3 e 11.6.1 em APP-C06; sem reprodução de texto e sem alegar conformidade.
- Electron Security — OpenJS Foundation/Electron — https://www.electronjs.org/docs/latest/tutorial/security — registro: REF-101. Lista de verificação de APP-021.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| [M02](M02-modelagem-ameacas-arquitetura.md) | Fornece modelo de ameaças e fronteiras de confiança; M05 produz os casos de abuso `AB-` e aplica *fail secure* no tratamento de erros | APP-013, APP-018 |
| [M03](M03-identidade-autenticacao-autorizacao.md) | Dono de autenticação, sessões, *cookies* e autorização; M05 complementa com CSRF, ownership de arquivos e lógica de negócio | APP-007, APP-010, APP-015 |
| [M06](M06-apis-integracoes.md) | Dono de BOPLA/mass assignment em APIs, validação de esquema de API, CORS, *rate limiting* e *webhooks*; M05 cobre *binding* genérico e limites de uso de negócio | APP-001, APP-017, APP-022 (APP-008 é o dono de SSRF em código; API-014 o referencia; APP-017 é o dono dos limites de negócio; API-013 o referencia) |
| [M07](M07-dados-criptografia-chaves-segredos.md) | Gestão e rotação de segredos; M05 proíbe segredos no cliente e remete vazamentos a M07 | APP-019 |
| [M08](M08-bancos-caches-filas-armazenamento.md) | RLS/regras de BaaS, privilégios de banco e *object storage*; M05 cobre o uso seguro no código | APP-002, APP-011, APP-019 |
| [M10](M10-redes-dns-tls-segmentacao.md) | HSTS (NET-022), TLS, WAF e controle de saída; M05 cobre SSRF no código e cabeçalhos exceto HSTS | APP-006, APP-008, APP-020 |
| [M11](M11-cloud-containers-kubernetes-iac.md) | IMDS e metadados de instância como alvo de SSRF | APP-008 |
| [M12](M12-devsecops-cicd-repositorios.md) | Dono da revisão de código obrigatória (DSO-004) e do bloqueio de *merge*/*release* por testes no pipeline (DSO-016) | APP-018, APP-023 |
| [M13](M13-cadeia-suprimentos-dependencias.md) | Dependências, SRI e componentes de terceiros | APP-C06 |
| [M14](M14-logging-deteccao-resposta.md) | Logs e detecção de abuso; incidente em caso de segredo exposto ou exploração | APP-013, APP-017 |
| [M16](M16-privacidade-protecao-dados.md) | Dados pessoais em armazenamento do cliente e controles antiautomação | APP-019, APP-C07 |
| [M18](M18-ia-llm-agentes.md) | Código gerado por IA passa pelos mesmos gates; aplicações LLM têm riscos próprios | APP-023 |
| [M20](M20-testes-validacao-auditoria.md) | Estratégia e programa de testes (SAST, DAST, *fuzzing*) que aplicam as verificações deste módulo | APP-018, APP-023, APP-C04 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Application Security (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-B (RB-001, RB-004, RB-005, RB-006, RB-007, RB-046 a RB-049, RB-050 a RB-056, RB-083/DEC-036) |
