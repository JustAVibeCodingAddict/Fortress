# M16 — Proteção técnica de dados pessoais

| Campo | Valor |
|---|---|
| ID | M16 |
| Código de requisitos | PRV |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Data Protection & Governance |
| Autor | Subagente Privacy & Compliance (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-12 |
| Escopo | Privacidade por concepção e por padrão técnica, LINDDUN, inventário e mapa de dados, minimização, execução técnica de exportação/correção/exclusão, rastreadores e SDKs, retenção e exclusão técnica (incluindo *backups* e *logs*), pseudonimização e mascaramento, fluxos externos e residência de dados, avaliação técnica de dados afetados em incidentes, salvaguardas técnicas para dados de menores e sensíveis, dados pessoais em *logs*, testes e IA |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), [T04](../templates/T04-registro-riscos.md), [T10](../templates/T10-registro-excecoes.md), [M01](M01-governanca-risco-politicas.md), [M07](M07-dados-criptografia-chaves-segredos.md), [M14](M14-logging-deteccao-resposta.md), [M17](M17-terceiros-fornecedores.md), [M18](M18-ia-llm-agentes.md), [M20](M20-testes-validacao-auditoria.md) |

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

**Escopo da skill.** A FORTRESS cobre somente segurança cibernética técnica do código e da estrutura (DEC-038). Questões jurídicas e de conformidade legal sobre dados pessoais estão fora do escopo da skill. Este módulo trata apenas de controles técnicos sobre dados pessoais.

**Objetivo.** Garantir que dados pessoais sejam inventariados, minimizados, classificados, protegidos, retidos pelo tempo tecnicamente definido, excluídos de forma verificável (inclusive em *backups* e *logs*) e mantidos fora de *logs*, ambientes de teste e contextos de IA, com acesso restrito e mecanismos técnicos de exportação e exclusão. Frameworks técnicos (NIST Privacy Framework, ISO/IEC 27701) servem de referência, sem alegar conformidade.

**Cobre:** privacy by design/default e modelagem de ameaças de privacidade (LINDDUN); inventário e mapa de dados pessoais; minimização técnica; mecanismos técnicos de localizar, exportar, corrigir e excluir dados de um titular; inventário e controle técnico de cookies, SDKs e rastreadores; retenção e exclusão técnica; pseudonimização e anonimização técnica (risco de reidentificação); mapa de fluxos externos e residência de dados; avaliação técnica de dados afetados em incidentes; salvaguardas técnicas para dados de menores e sensíveis; privacidade em *logs*, telemetria e *analytics*, em ambientes de teste e em sistemas de IA.

**Não cobre (módulo dono):**
- Técnicas de anonimização, pseudonimização, tokenização, mascaramento e criptografia: M07.
- Resposta técnica, contenção e forense de incidentes: M14.
- Avaliação técnica de fornecedores e subprocessadores: M17.
- Controles de aplicações LLM e agentes: M18.
- Dados de teste e programa de testes: M20.
- Governança, papéis e inventário de ativos: M01.
- Modelagem de ameaças geral: M02.
- Qualquer tema jurídico ou regulatório: fora do escopo da skill.

**Sistemas abrangidos:** qualquer sistema que armazene ou processe dado pessoal de clientes, usuários, colaboradores, candidatos, parceiros ou visitantes.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Coleta excessiva (LINDDUN: Data disclosure) | Formulário pede documento e data de nascimento sem necessidade | Maior impacto em vazamento | PRV-002, PRV-001 |
| Vinculação e identificação (LINDDUN: Linking, Identifying) | Reidentificação por combinação de IDs de *analytics* e e-mail | Rastreamento e perfis | PRV-001, PRV-007, PRV-005 |
| Dado sem inventário | Tabela com dados pessoais desconhecida pela equipe | Dado sem proteção nem exclusão | PRV-003 |
| Exclusão incompleta | Dado excluído do banco mas presente em cache, índice e *backup* | Dado residual exposto em vazamento | PRV-004, PRV-006 |
| Rastreadores e SDKs não controlados | SDK de terceiros enviando identificadores sem inventário | Exposição a terceiros | PRV-005 |
| Retenção indefinida | Dados de contas encerradas mantidos por anos | Superfície de vazamento maior | PRV-006 |
| Fluxo externo não mapeado | Dados enviados a provedor em outra região sem registro | Perda de controle sobre o dado | PRV-008 |
| Incidente sem avaliação de dados afetados | Vazamento sem saber quais categorias e quantos registros | Resposta lenta e imprecisa | PRV-009 |
| Dados de menores e sensíveis sem salvaguardas | App infantil com *analytics* publicitário; dado de saúde sem criptografia | Dano severo em vazamento | PRV-010, PRV-011 |
| Dados pessoais em *logs*, testes e IA | Documento em *log* de depuração; cópia de produção em homologação; *prompt* com dados pessoais enviado a LLM externo | Exposição por superfície secundária (ATT&CK: Collection) | PRV-012, PRV-013, PRV-014 |

## 3. Critérios de aplicabilidade

**Aplica-se** sempre que há dado pessoal (inclusive e-mail de login, IP e identificadores de dispositivo que permitam identificar pessoa). Um sistema sem qualquer dado pessoal pode ser `NOT_APPLICABLE` com justificativa factual (inventário de dados mostrando ausência de dado pessoal, inclusive em *logs* e *analytics*).

**Quando o perfil muda a profundidade:**

| Perfil | Profundidade |
|---|---|
| `P1` | Inventário simples de dados pessoais, minimização, retenção simples, mascaramento em *logs*, dados de teste sem dado real |
| `P2` | Mapa de dados completo por sistema, exclusão e exportação testadas, retenção por categoria, controle de rastreadores, avaliação de fluxos externos |
| `P3` | Tudo anterior, mais LINDDUN em sistemas de alto risco, testes periódicos de exclusão ponta a ponta, indicadores técnicos reportados à direção |

**Regra do maior rigor:** sistemas com dados sensíveis, de menores ou em larga escala são tratados como `P3` para este módulo, mesmo em sistema `P2`.

## 4. Requisitos obrigatórios

#### PRV-001 — Privacidade por concepção e por padrão com LINDDUN
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Novo sistema, nova funcionalidade ou mudança que colete, use ou compartilhe dado pessoal.
- **Requisito:** Incluir revisão técnica de privacidade no desenho: listar dados, fluxos e finalidades técnicas; aplicar LINDDUN (vinculação, identificação, não repúdio, detecção, divulgação de dados, desconhecimento/não intervenção e não conformidade a políticas internas) sobre o diagrama de fluxo de dados (M02) ao menos para fluxos novos em `P2`/`P3`; definir configurações padrão com o mínimo de coleta, compartilhamento e visibilidade (privacy by default) e registrar as decisões e os riscos no [T04](../templates/T04-registro-riscos.md). Em `P1`, uma checklist de uma página equivale à análise.
- **Verificação:** ACT-1: ler o diagrama de fluxo de dados, a análise LINDDUN ou checklist e o T04; inspecionar as configurações padrão de conta nova (campos opcionais desmarcados, perfil não público).
- **Evidência:** Análise LINDDUN/checklist datada e ligada ao T04 (E1); captura da configuração padrão em ambiente de teste (E2).
- **PASS:** Existe análise por funcionalidade com dado pessoal, riscos no T04 com dono, e padrões configurados para o mínimo.
- **FAIL:** Funcionalidade nova com dado pessoal sem análise, ou padrões que ativam coleta/compartilhamento opcional. PARTIAL quando a análise existe mas não cobre todos os fluxos.
- **Gates:** G1, G5
- **Referências:** LINDDUN (metodologia); NIST Privacy Framework 1.0 (Identify-P, Control-P)

#### PRV-002 — Necessidade e minimização de dados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo formulário, API, evento, integração e tabela que coleta ou armazena dado pessoal.
- **Requisito:** Justificar tecnicamente cada campo de dado pessoal coletado com a finalidade registrada no inventário (PRV-003); remover ou tornar opcional o campo sem justificativa; limitar o compartilhamento ao necessário; preferir dados agregados, derivados ou pseudonimizados (técnica em M07) quando a finalidade permitir; impedir que campos livres recebam dados pessoais desnecessários (orientação ao usuário e validação).
- **Verificação:** ACT-1: comparar o esquema de dados e os formulários com o inventário; listar campos sem justificativa; ACT-2 (autorização registrada, ambiente de teste ou próprio): observar os campos enviados nas requisições de cadastro.
- **Evidência:** Matriz campo-finalidade (E1); lista de campos removidos ou tornados opcionais (E2).
- **PASS:** Cada campo tem finalidade registrada; nenhum campo injustificado permanece.
- **FAIL:** Campo coletado sem finalidade, ou compartilhado com terceiro além do necessário. PARTIAL quando há justificativa genérica para campos específicos.
- **Gates:** G1, G5
- **Referências:** NIST Privacy Framework 1.0 (Control-P); OWASP Cheat Sheet Series (Logging, Input Validation)

#### PRV-003 — Inventário e mapa de dados pessoais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema que armazene ou processe dado pessoal. Em `P1`, versão simplificada em tabela.
- **Requisito:** Manter inventário e mapa de dados pessoais com no mínimo: categorias de dados (incluindo sensíveis e de menores), finalidade técnica, classificação, origem, sistemas e ativos (`A-` do T02) onde reside (bancos, caches, índices, filas, *buckets*, *logs*, *backups*, analíticos), destinatários externos e fluxos para fora, região de armazenamento, prazo de retenção, controles aplicados (criptografia, acesso) e dono. Atualizar a cada mudança relevante e revisar no mínimo anualmente (semestralmente em `P3`).
- **Verificação:** ACT-1: ler o inventário; amostrar três sistemas do inventário de ativos (M01) que tratam dados pessoais e verificar se constam; conferir campos mínimos e data de revisão.
- **Evidência:** Inventário/mapa com versão, dono e data de revisão (E1); amostra de reconciliação com T02 (E1).
- **PASS:** Inventário com campos mínimos, revisado no período e com todos os sistemas da amostra presentes.
- **FAIL:** Sem inventário, ou sistema com dado pessoal ausente. PARTIAL quando faltam campos (ex.: retenção ou região) ou a revisão está vencida em até 90 dias.
- **Gates:** G1, G7
- **Referências:** NIST Privacy Framework 1.0 (Identify-P); ISO/IEC 27002 (classificação e rotulagem da informação)

#### PRV-004 — Execução técnica de localizar, exportar, corrigir e excluir dados de um titular
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas com contas ou perfis e dados distribuídos em mais de um armazenamento (bancos, caches, *logs*, *backups*, fornecedores).
- **Requisito:** Com base no mapa de PRV-003, implementar mecanismos técnicos para localizar os dados de um titular (incluindo operadores e cópias), exportar em formato estruturado, corrigir e eliminar ou anonimizar, com tempo máximo interno definido; documentar as exceções técnicas de eliminação (registro imutável necessário à segurança, integridade referencial) e a estratégia para *backups* (expiração por ciclo; lista de exclusões a reaplicar após restauração). Garantir que a eliminação propague aos operadores (M17) e que a verificação de identidade do solicitante seja robusta contra abuso.
- **Verificação:** ACT-1: ler o mapa e os procedimentos; ACT-3 (com T12, em homologação com conta fictícia): executar exportação e exclusão e verificar ausência do identificador no banco, no *cache*, no índice de busca e nos *logs* de aplicação; confirmar a evidência da propagação aos operadores.
- **Evidência:** Mapa de localização de dados por titular (E1); resultado do teste de exclusão com consultas negativas (E3).
- **PASS:** Mecanismos existem, o teste de exclusão remove ou anonimiza o dado em todos os armazenamentos mapeados e os operadores confirmaram.
- **FAIL:** Dado permanece em armazenamento mapeado após a exclusão sem justificativa técnica; sem mecanismo de exportação. PARTIAL quando a exclusão cobre o banco principal mas não caches, índices ou operadores.
- **Gates:** G5, G7
- **Referências:** NIST Privacy Framework 1.0 (Control-P); NIST SP 800-88 Rev. 2

#### PRV-005 — Inventário e controle técnico de cookies, SDKs e rastreadores
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sites e aplicativos que usam cookies, SDKs, *pixels* ou identificadores de dispositivo.
- **Requisito:** Inventariar todos os cookies, SDKs e rastreadores por categoria (necessários, funcionais, desempenho/analytics, publicidade), finalidade, duração e terceiro destinatário; manter carregamento de rastreadores não essenciais sob controle técnico (bloqueio por padrão, ativação por configuração de preferência do usuário quando o produto oferecer essa escolha); aplicar *flags* de cookie adequadas (`Secure`, `HttpOnly`, `SameSite`) e restringir *scripts* de terceiros (CSP, SRI; M05); revisar o inventário a cada nova integração e no mínimo semestralmente.
- **Verificação:** ACT-2 (apenas em site próprio, com autorização registrada): carregar páginas em navegador limpo, listar cookies e requisições a terceiros e comparar com o inventário; repetir após recusar e após aceitar a preferência, quando existir.
- **Evidência:** Inventário (E1); captura de cookies e destinos de rede, sem valores de identificadores (E2); teste negativo: com recusa, nenhum rastreador não essencial é carregado (E3).
- **PASS:** Inventário completo; rastreadores não essenciais respeitam a configuração de preferência; *flags* de cookie corretas.
- **FAIL:** Rastreador não inventariado ou carregado contra a preferência registrada. PARTIAL quando o inventário está incompleto.
- **Gates:** G5, G7
- **Referências:** OWASP Cheat Sheet Series (Session Management, Content Security Policy); NIST Privacy Framework 1.0 (Control-P)

#### PRV-006 — Retenção e exclusão técnica de dados pessoais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo dado pessoal armazenado.
- **Requisito:** Definir prazos técnicos de retenção por categoria de dado e finalidade e implementar eliminação ou anonimização automatizada ou rotineira ao fim do prazo; tratar contas inativas; registrar execuções e exceções aprovadas pelo dono do dado. Incluir *backups* (expiração por ciclo), *logs*, dados em operadores e cópias analíticas. Sanitização de mídia é tratada em M07.
- **Verificação:** ACT-1: ler a política de retenção e comparar com o inventário (PRV-003); ACT-2 (somente leitura, em ambiente autorizado): consultar a contagem de registros com idade superior ao prazo em uma tabela amostrada.
- **Evidência:** Política de retenção aprovada (E1); consulta de contagem de registros vencidos (E2); registro de execução da rotina de eliminação (E2).
- **PASS:** Prazos definidos por categoria e dados vencidos eliminados ou anonimizados dentro de tolerância definida; exceções documentadas.
- **FAIL:** Sem prazos, ou retenção indefinida sem justificativa; rotina de eliminação inexistente. PARTIAL quando os prazos existem mas a rotina não cobre todos os armazenamentos.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-88 Rev. 2; NIST Privacy Framework 1.0 (Control-P)

#### PRV-007 — Anonimização e pseudonimização: avaliação técnica de reidentificação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Conjunto de dados descrito como "anonimizado" ou pseudonimizado, usado em analytics, pesquisa, testes ou compartilhamento.
- **Requisito:** Tratar dado como anonimizado somente após avaliação técnica do risco de reidentificação (singularização, vinculação e inferência, por exemplo com verificação de unicidade e k-anonimato) e decisão registrada pelo dono do dado e pela segurança; tratar dado pseudonimizado como dado pessoal para fins de controles; documentar técnica usada (escolha técnica em M07), quem detém a chave ou a tabela de reversão e a separação de acessos. Proibir o rótulo "anonimizado" para dados mascarados de forma reversível ou com quase-identificadores combináveis.
- **Verificação:** ACT-1: ler a avaliação de reidentificação, a descrição técnica e a decisão; verificar a separação de acesso à chave de reversão.
- **Evidência:** Avaliação de risco de reidentificação e decisão (E1); configuração de acesso à chave de reversão (E2).
- **PASS:** Cada conjunto "anonimizado" tem avaliação e decisão; pseudonimizados constam no inventário como dados pessoais.
- **FAIL:** Rotular como anonimizado sem avaliação, ou conjunto reidentificável compartilhado como anônimo. PARTIAL quando a avaliação existe sem decisão formal.
- **Gates:** G1, G5
- **Referências:** NIST Privacy Framework 1.0 (Control-P); NIST SP 800-188 (de-identificação de dados governamentais; verificar edição)

#### PRV-008 — Mapa de fluxos externos e residência técnica de dados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Dados pessoais enviados, armazenados ou acessados remotamente por provedores externos, inclusive *cloud*, suporte e *analytics*.
- **Requisito:** Mapear todos os fluxos de dados pessoais para fora da organização e entre regiões (incluindo acesso remoto de suporte), registrando destino, região de armazenamento, categoria de dado e controles técnicos aplicados (criptografia em trânsito e em repouso, chaves sob controle da organização quando viável, minimização antes do envio, restrição de acesso do fornecedor); manter a região configurada coerente com o registrado. ⛔ PARE antes de autorizar novo fluxo externo de dados sensíveis ou em escala.
- **Verificação:** ACT-1: ler o mapa de fluxos e conferir se cada destino do inventário (PRV-003) tem controles registrados; ACT-1 em consoles *cloud* (exportação já fornecida): confirmar regiões de armazenamento.
- **Evidência:** Mapa de fluxos externos (E1); configuração de região e de criptografia (E2).
- **PASS:** Todo fluxo externo mapeado, com controles técnicos e região coerente com o registro.
- **FAIL:** Fluxo não mapeado, região diferente da registrada, ou acesso de suporte externo não mapeado. PARTIAL quando o fluxo existe sem controles técnicos registrados.
- **Gates:** G0, G1, G7
- **Referências:** NIST Privacy Framework 1.0 (Control-P); CSA Cloud Controls Matrix (referência)

#### PRV-009 — Avaliação técnica de dados afetados em incidentes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Todo incidente de segurança que envolva ou possa envolver dados pessoais.
- **Requisito:** Em cada incidente `INC-NNN` com dados pessoais, registrar: categorias e quantidade aproximada de registros e contas afetadas, natureza dos dados (incluindo sensíveis e de menores), sistemas e armazenamentos envolvidos, causa provável, medidas de contenção (de M14), data/hora UTC do conhecimento e medidas técnicas de mitigação (rotação de credenciais, invalidação de sessões, revogação de *tokens*). Fornecer esses dados à coordenação do incidente em até 24 horas do conhecimento. Decisões e comunicações externas estão fora do escopo da skill.
- **Verificação:** ACT-1: amostrar três incidentes recentes (ou o exercício de mesa) e verificar o preenchimento dos campos no [T13](../templates/T13-registro-incidente.md).
- **Evidência:** T13 preenchidos com os campos de dados afetados (E1).
- **PASS:** Todos os campos presentes nos incidentes da amostra, no prazo interno.
- **FAIL:** Incidente com dados pessoais sem avaliação dos dados afetados. PARTIAL quando faltam campos secundários (ex.: quantidade aproximada).
- **Gates:** G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST Privacy Framework 1.0 (Protect-P)

#### PRV-010 — Salvaguardas técnicas para dados de menores
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas dirigidos a menores de 18 anos ou cujo público inclua crianças e adolescentes de forma previsível.
- **Requisito:** Aplicar minimização reforçada (coleta limitada ao necessário para a funcionalidade), configurações padrão mais restritivas (perfil privado, sem compartilhamento, sem geolocalização), ausência de SDKs de rastreamento publicitário e de perfilamento comportamental para publicidade nesses públicos, acesso restrito e criptografia dos dados, retenção curta e mecanismo técnico de exclusão. A prática de rastreamento publicitário de menores é tratada como anti-padrão de altíssimo risco; o agente não a libera.
- **Verificação:** ACT-1: ler o fluxo de cadastro, o mapa de dados e a lista de SDKs; ACT-3 (com T12, em homologação): criar conta de teste de menor e confirmar padrões restritivos e que rastreadores publicitários não carregam.
- **Evidência:** Mapa de dados e lista de SDKs (E1); resultado do teste de fluxo e de rastreadores (E3).
- **PASS:** Minimização e padrões restritivos comprovados; ausência de rastreamento publicitário para menores.
- **FAIL:** Rastreadores publicitários ativos ou perfilamento publicitário de menores; coleta além do necessário. PARTIAL quando padrões restritivos existem mas a lista de SDKs está incompleta.
- **Gates:** G1, G5, G7
- **Referências:** NIST Privacy Framework 1.0 (Control-P); OWASP Cheat Sheet Series (referência)

#### PRV-011 — Controles técnicos para dados pessoais sensíveis
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que armazenem dados de saúde, biométricos, genéticos, origem étnica, opinião política, religião, vida sexual, financeiros ou equivalentes de alto impacto.
- **Requisito:** Identificar e marcar dados sensíveis no inventário e no esquema de dados, restringir acesso por necessidade (menor privilégio), exigir criptografia em repouso e em trânsito e registro de acesso conforme M07 e M14, mascarar na exibição e nos *logs*, e impedir inferência de dados sensíveis em *analytics* e em IA sem avaliação técnica de risco (PRV-001).
- **Verificação:** ACT-1: filtrar o inventário por sensíveis e verificar criptografia, lista de acessos por papel e mascaramento; ACT-2 (em ambiente autorizado, somente leitura): confirmar que o campo sensível não aparece em *logs* de aplicação de exemplo (conteúdo de *logs*: DET-003); em `P2`/`P3`, ACT-3 (com T12, conta de teste sem papel autorizado): teste negativo de que a leitura do dado sensível é negada e teste positivo com papel autorizado.
- **Evidência:** Inventário com marcação de sensíveis (E1); lista de acessos (E2); configuração de criptografia (E2); em `P2`/`P3`, teste positivo e negativo de acesso (E3).
- **PASS:** Sensíveis identificados, criptografados, com acesso restrito comprovado.
- **FAIL:** Dado sensível sem criptografia ou sem restrição de acesso. PARTIAL quando o acesso é restrito mas o mascaramento em *logs* é parcial.
- **Gates:** G1, G5, G7
- **Referências:** NIST Privacy Framework 1.0 (Control-P); NIST SP 800-53 Rev. 5 (AC, SC; referência)

#### PRV-012 — Privacidade em logs, telemetria e analytics
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que geram *logs* de aplicação e infraestrutura, telemetria, *crash reports* ou *analytics* de produto.
- **Requisito:** Proibir em *logs*, traços e telemetria o registro de dados pessoais além do necessário para segurança e operação (sem senhas, *tokens*, documentos completos, conteúdo de mensagens, dados de saúde ou financeiros); mascarar ou pseudonimizar identificadores; definir retenção própria para *logs* e *analytics* (PRV-006); aplicar controle de acesso aos *logs*; revisar integrações de *analytics* de terceiros (dados enviados, destino, região) e configurar anonimização de IP. O dono do conteúdo proibido em *logs* e da varredura de *logs* exportados é DET-003 (M14); este requisito trata apenas dos aspectos de privacidade técnica: minimização em *analytics*, anonimização de IP, retenção e integrações de terceiros.
- **Verificação:** ACT-1: ler a política de *logging* e as configurações de *analytics*; ACT-1: usar o resultado da varredura de DET-003 (*logs* exportados, janela de 7 dias) para o conteúdo; ACT-1: conferir dados enviados, anonimização de IP e retenção de *analytics*.
- **Evidência:** Política de conteúdo de *logs* (E1); resultado de DET-003 citado por referência, com contagens sem valores (E2).
- **PASS:** DET-003 em `PASS` para conteúdo; retenção definida; integrações de *analytics* registradas no inventário.
- **FAIL:** DET-003 em `FAIL` por dados pessoais em *logs* ou telemetria; *analytics* de terceiros não registrado. PARTIAL quando há mascaramento parcial.
- **Gates:** G1, G5, G7
- **Referências:** OWASP Cheat Sheet Series (Logging); NIST SP 800-92 (gestão de *logs*; verificar edição)

#### PRV-013 — Dados pessoais em ambientes de teste e desenvolvimento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Ambientes não produtivos que recebam dados de produção ou usem dados de pessoas reais.
- **Requisito:** Proibir cópia de dados pessoais reais de produção para desenvolvimento, teste ou treinamento; usar dados sintéticos ou anonimizados (avaliação de PRV-007); quando a cópia for indispensável e aprovada, aplicar mascaramento irreversível dos identificadores, mesmos controles de acesso de produção, prazo curto de retenção e eliminação ao término. Registrar a aprovação como exceção quando necessário ([T10](../templates/T10-registro-excecoes.md)). Técnicas de mascaramento em M07; estratégia de dados de teste em M20.
- **Verificação:** ACT-1: ler o procedimento de provisionamento de dados de teste e as aprovações; ACT-2 (consulta a sistema vivo com credencial; somente leitura, em homologação autorizado): varredura automatizada do conjunto, quando viável, buscando padrões de dados reais (e-mail em domínio de produção, documentos válidos), com relato de contagens; se por amostra, registrar "PASS (amostra n/N)" com justificativa e uniformidade da população.
- **Evidência:** Procedimento aprovado (E1); resultado da varredura ou amostra n/N sem valores reais (E2).
- **PASS:** Ambientes não produtivos usam dados sintéticos ou mascarados; cópias aprovadas têm controles e prazo.
- **FAIL:** Dados reais de titulares em ambiente de teste sem aprovação ou mascaramento.
- **Gates:** G1, G5
- **Referências:** NIST SP 800-88 Rev. 2 (sanitização); OWASP Cheat Sheet Series (referência)

#### PRV-014 — Privacidade técnica em sistemas de IA
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que enviem dados pessoais a modelos de IA (internos ou de terceiros), usem dados pessoais para ajuste fino, RAG ou avaliação, ou tomem decisões automatizadas sobre pessoas.
- **Requisito:** Registrar no inventário (PRV-003) cada uso de dado pessoal por IA com finalidade técnica e fluxo; minimizar e mascarar dados pessoais em *prompts* e contextos; verificar tecnicamente (configuração e contrato técnico com o fornecedor, M17) que os dados não são usados para treinamento, qual a retenção, a região e os subprocessadores; manter dados pessoais fora de conjuntos de treinamento e de índices de RAG sem controle de acesso por titular; permitir exclusão do dado também em índices e armazenamentos vetoriais (PRV-004); aplicar os controles técnicos de M18 para isolamento e autorização de dados no contexto. Controles da aplicação de IA não são repetidos aqui.
- **Verificação:** ACT-1: ler o inventário, a configuração do fornecedor de IA e a descrição do fluxo de *prompts*; ACT-3 (com T12, em homologação): enviar *prompt* com dado pessoal fictício e verificar se é mascarado antes de sair do ambiente, se aplicável.
- **Evidência:** Registro de uso de IA no inventário (E1); configuração do fornecedor (E2); teste de mascaramento (E3).
- **PASS:** Usos de IA registrados, minimização demonstrada, configuração do fornecedor sem treinamento com os dados e exclusão em índices vetoriais possível.
- **FAIL:** Dados pessoais enviados a IA externa sem mascaramento e sem verificação do fornecedor; dados pessoais em conjunto de treinamento sem controle. PARTIAL quando o mascaramento é parcial.
- **Gates:** G1, G5, G7
- **Referências:** NIST AI RMF 1.0; NIST Privacy Framework 1.0; OWASP Top 10 for LLM Applications (referência)

## 5. Recomendações condicionais

#### PRV-C01 — LINDDUN aprofundado para sistemas de alto risco
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistema com localização, comportamento, saúde, finanças, monitoramento sistemático ou menores.
- **Requisito:** Executar LINDDUN completo (seus sete tipos de ameaça) sobre o DFD com árvores de ameaça, priorizar por impacto ao titular, registrar mitigações e riscos residuais no T04 e revisar a cada mudança relevante.
- **Verificação:** ACT-1: ler o documento LINDDUN, o DFD e o T04; conferir cobertura dos sete tipos e vínculo de mitigações.
- **Evidência:** Relatório LINDDUN vinculado ao T04 (E1).
- **PASS:** Cobertura completa dos tipos de ameaça com mitigação ou aceite registrado.
- **FAIL:** Gatilho presente sem análise e sem decisão registrada.
- **Gates:** G1, G5
- **Referências:** LINDDUN (metodologia); NIST Privacy Framework 1.0

#### PRV-C02 — Descoberta automatizada de dados pessoais
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Mais de 20 sistemas com dado pessoal, ou mudanças frequentes de arquitetura que tornem o inventário manual defasado.
- **Requisito:** Usar ferramenta de descoberta e mapeamento de dados (integrada a catálogo, DLP, *cloud*) para sugerir sistemas e categorias de dados pessoais, com revisão humana do inventário; usar descoberta em ambientes autorizados e sem exportar valores reais; reconciliar mensalmente com o inventário de ativos (M01).
- **Verificação:** ACT-2 (somente leitura, autorizada): comparar resultados da ferramenta com o inventário e listar divergências.
- **Evidência:** Relatório de divergências inventário versus ferramenta, sem valores de dados (E2).
- **PASS:** Divergências tratadas no ciclo e inventário atualizado.
- **FAIL:** Sistemas com dados pessoais detectados e ausentes do inventário por mais de 30 dias.
- **Gates:** G7
- **Referências:** NIST Privacy Framework 1.0 (Identify-P)

#### PRV-C03 — Testes técnicos periódicos de exclusão e exportação
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** `P3`, grande volume de titulares ou exigência contratual de testes independentes.
- **Requisito:** Executar testes técnicos ao menos anuais, independentes de quem opera, de exclusão e exportação ponta a ponta (incluindo *caches*, índices, *backups* e operadores) e de retenção; registrar achados como `F-` e acompanhá-los pelo processo de M01 e M20.
- **Verificação:** ACT-1: ler relatório e resultados; ACT-3 (com T12, em homologação): repetir uma amostra de teste de exclusão.
- **Evidência:** Relatório com achados (E1); resultado dos testes (E3).
- **PASS:** Testes anuais realizados, achados registrados e tratados no prazo.
- **FAIL:** Ausência de testes no período, ou achados Altos vencidos sem exceção.
- **Gates:** G7
- **Referências:** NIST Privacy Framework 1.0 (Govern-P); NIST SP 800-115 (testes técnicos de segurança)

#### PRV-C04 — Indicadores técnicos de proteção de dados pessoais
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Organização com mais de uma área tratando dados pessoais.
- **Requisito:** Manter indicadores técnicos (cobertura do inventário, tempo de execução de exclusão e exportação, volume de dados vencidos pela retenção, achados de dados pessoais em *logs* e testes, incidentes com dados pessoais) reportados na revisão pela direção (M01) e treinamento técnico por função (desenvolvimento, dados, suporte).
- **Verificação:** ACT-1: ler o painel de indicadores, o plano de treinamento e a ata de revisão.
- **Evidência:** Relatório de indicadores e registros de treinamento (E1).
- **PASS:** Indicadores medidos na periodicidade e reportados à direção.
- **FAIL:** Ausência de indicadores com gatilho presente e sem decisão registrada.
- **Gates:** G7
- **Referências:** NIST Privacy Framework 1.0 (Govern-P); ISO/IEC 27701 (referência técnica; verificar edição)

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Intake de dados (ACT-0/ACT-1, G0).** Preencher o [T01](../templates/T01-intake-projeto.md): categorias de dados, titulares (incluindo menores e sensíveis), fornecedores e regiões de destino. Registrar o perfil proposto (regra do maior rigor da seção 3). Artefato: T01.
2. **Mapa de dados e LINDDUN (ACT-0/ACT-1, G1).** Desenhar o diagrama de fluxo de dados (M02), listar finalidades técnicas e campos, aplicar LINDDUN e propor minimização (PRV-001, PRV-002). Artefatos: [T03](../templates/T03-modelo-ameacas.md), [T04](../templates/T04-registro-riscos.md).
3. **Inventário de dados (ACT-0, G1).** Montar o inventário e o mapa de dados (PRV-003) com classificação, retenção, região e controles.
4. **Exportação, exclusão e rastreadores (ACT-4, G2/G5).** Implementar localização, exportação e exclusão propagadas a caches, índices, *backups* e operadores, e o inventário e bloqueio de rastreadores em desenvolvimento; testar em homologação (ACT-5 com aprovação) e, com conta fictícia, testar exportação e exclusão (ACT-3 com [T12](../templates/T12-autorizacao-regras-engajamento.md)).
5. **Fluxos externos (ACT-0, G1).** Listar fornecedores e regiões e os controles técnicos de cada fluxo (PRV-008). ⛔ PARE: autorização de novo fluxo externo de dados sensíveis é humana (M17).
6. **Operação (ACT-1, G7).** Agendar revisão do inventário, do inventário de rastreadores e da retenção; acompanhar indicadores (PRV-C04).

### 6.2 Assess & Harden

1. **Coletar documentos (ACT-1, G0).** Reunir inventário, política de retenção, mapa de fluxos externos, registros de incidentes e configurações. O que não foi fornecido fica `NOT_TESTED`.
2. **Descobrir dados pessoais (ACT-1/ACT-2, G1).** Reconciliar o inventário de ativos (M01) com esquemas, *buckets*, *logs* e integrações de *analytics* para localizar dados pessoais e sensíveis. Descoberta em sistemas vivos exige autorização registrada (ACT-2); sem exportar valores reais.
3. **Avaliar os requisitos PRV (ACT-1, G1).** Atribuir estado e força de evidência; documental pode ser `E1`; comportamento (exclusão, exportação, rastreadores, acesso) requer `E3` em `P2`/`P3`. Artefato: [T05](../templates/T05-relatorio-auditoria.md).
4. **Testar rastreadores (ACT-2, G5).** Somente em site próprio e com autorização, comparar o carregamento antes e depois da preferência (PRV-005).
5. **Testar exclusão e exportação (ACT-3, G5).** Com T12 e conta fictícia em homologação, executar exportação e exclusão e conferir os armazenamentos (PRV-004). Nunca excluir ou alterar dados reais como teste.
6. **Pontuar riscos e propor plano (ACT-0, G5).** Registrar no T04, aplicar o método do core e propor o [T06](../templates/T06-plano-remediacao.md). ⛔ PARE: aceite de risco é decisão humana.
7. **Redigir exceções (ACT-0, G5).** Para requisitos obrigatórios não atendidos no prazo, redigir `EXC-` (T10). ⛔ PARE: aprovação humana.
8. **Reteste (ACT-1/ACT-3, G7).** Reaplicar as verificações dos requisitos corrigidos e marcar `VERIFICADO` com evidência.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Mapeamento de dados | Planilha de inventário, ferramentas de *data mapping*/catálogo de dados | ACT-1 | Revisão humana obrigatória; não exportar valores reais |
| Descoberta de dados pessoais | Classificadores de DLP de provedores *cloud*, ferramentas de descoberta de dados sensíveis | ACT-2 | Somente leitura e com autorização; relatar contagens, não valores |
| Scanner de cookies e *tags* | Auditoria de cookies em navegador limpo, ferramentas de varredura de cookies e *tags* | ACT-2 | Apenas em sites próprios; poucas requisições; nunca em ativos de terceiros |
| Revisão de logs | `grep`/consultas com expressões regulares sobre amostras exportadas | ACT-1/ACT-2 | Registrar apenas contagens e padrões |
| Teste de exclusão e exportação | Roteiro com conta fictícia e consultas negativas | ACT-3 com T12 | Nunca em dados reais |
| Modelagem de ameaças de privacidade | LINDDUN (cartas de ameaça) | ACT-0/ACT-1 | Modelos não substituem revisão técnica |
| Avaliação técnica de fornecedores | Questionários e configuração exportada | ACT-1 | Detalhes em M17 |
| Teste de anonimização | Verificação de singularidade e k-anonimato em amostra | ACT-2 | Em ambiente autorizado; resultado depende do modelo de ataque |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Inventário e mapa de dados versionado | E1 | Exportação com data e dono | Sem dados pessoais de titulares; apenas categorias |
| Matriz campo-finalidade | E1 | Comparação esquema versus finalidades | Não expor valores |
| Teste de exclusão/exportação em conta fictícia | E3 | Roteiro e consultas negativas | Conta fictícia; sem dados reais |
| Inventário e teste de rastreadores | E1 (inventário); E3 (teste negativo) | Captura de cookies/redes antes e depois da preferência | Omitir valores de identificadores |
| Política de retenção e execução da eliminação | E1; E2 (execução) | Documento e *log* da rotina | Contagens, sem valores |
| Mapa de fluxos externos | E1 | Documento e configuração de região | Redigir condições comerciais |
| Registros de incidentes com dados afetados | E1 | T13 preenchidos | Sem detalhes exploráveis |
| Varredura de ambientes de teste (conteúdo de *logs*: DET-003) | E2 | Consulta somente leitura | Contagens, sem valores reais |

## 9. Critérios PASS/FAIL

**Agregação.** O domínio PRV é `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil estão em `PASS` ou `NOT_APPLICABLE` justificado. O estado do domínio e a reprovação de gate seguem o algoritmo de `core/gates.md` §2 (qualquer requisito OBRIGATÓRIO em `FAIL`/`PARTIAL` reprova o gate, sem exceção de perfil ou severidade); a lista PRV-003, PRV-004, PRV-005, PRV-006, PRV-008 e PRV-010 é apenas destaque de maior impacto. Requisitos de comportamento (PRV-004, PRV-005, PRV-010, PRV-011) exigem `E3` em `P2`/`P3`. Requisitos documentais aceitam `E1`. Nenhuma avaliação equivale a declaração de conformidade com qualquer norma.

**Falhas que tipicamente são `Alto` ou `Crítico` (orientação, não substituto da pontuação do core):**
- Dados sensíveis, financeiros ou de menores expostos ou sem criptografia e controle de acesso (Crítico/Alto).
- Incidente com dados pessoais sem avaliação dos dados afetados (Alto).
- Fluxo externo de dados em escala sem mapa nem controles técnicos (Alto).
- Dados reais de produção em ambiente de teste acessível amplamente (Alto).
- Rastreadores publicitários em público infantil (Alto).
- Exclusão sem mecanismo técnico efetivo (Alto em `P2`/`P3`).
- Ausência de inventário de dados pessoais (Médio a Alto).
- Dados pessoais em *logs* sem retenção ou controle de acesso (Médio a Alto).

## 10. Exceções e escalonamento

**Pode ser excepcionado** (com T10, controles compensatórios e prazo): prazos internos de rotina de eliminação por tempo limitado; automação parcial de exportação e exclusão com processo manual compensatório; inventário de rastreadores incompleto durante migração de plataforma; cópia temporária mascarada de dados para teste, com aprovação do dono do dado e da segurança.

**Não pode ser excepcionado:** dados sensíveis ou de menores sem criptografia e controle de acesso; rastreamento publicitário em público infantil; cópia de dados reais de produção para ambiente de teste sem mascaramento nem aprovação; qualquer proibição absoluta de [autorizacao-mudancas.md](../core/autorizacao-mudancas.md).

**Quem aprova (papel):** conforme [risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco) (autoridade, prazo e duração pelo core; pode ser mais restritivo), com parecer do responsável pela segurança e do dono do dado.

**Escalonar quando:** suspeita de incidente com dados pessoais (acionar M14 e o registro de PRV-009 imediatamente, informando o executivo responsável); novo fluxo externo de dados sensíveis; dado sensível encontrado em *log* ou ambiente de teste; conflito entre retenção técnica e necessidade operacional. Questões jurídicas e regulatórias estão fora do escopo da skill. Em `P3`, envolver o comitê de risco (M01).

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Bloqueio de rastreadores | Quebra de funcionalidades dependentes de *tags*; perda de métricas | Testar em homologação; categorizar *tags*; liberar gradualmente | Reverter a configuração para a versão anterior |
| Rotina de eliminação por retenção | Exclusão indevida de dados necessários | Simulação (*dry run*), lista de exceções, *backup* conforme M15, aprovação do dono do dado | Restaurar do *backup* aprovado (T08); suspender a rotina |
| Exclusão a pedido de titular | Remoção de dados de outra conta ou de registros que deveriam ser retidos | Verificação de identidade, escopo restrito, conta fictícia nos testes | Restaurar do *backup* quando permitido |
| Mascaramento de *logs* | Perda de capacidade de investigação | Pseudonimização reversível sob controle de chaves (M07); manter campos de correlação | Reverter a configuração do mascaramento; reprocessar *logs* retidos |
| Bloqueio de envio a IA externa | Quebra de fluxos de produto | Piloto, *fallback* local, comunicação ao negócio | Reabilitar fluxo com mascaramento ativo |
| Padrões restritivos para menores | Fricção no cadastro e queda de conversão | Teste de usabilidade | Retirar a funcionalidade para menores, não o controle |
| Mudança de região de armazenamento | Latência, custo, perda de dados na migração | Plano de migração testado (M15) | Retornar à região anterior com cópia validada |

## 12. Exemplos seguros e anti-padrões

**Faça:** registrar uma entrada de inventário com campos mínimos (exemplo fictício).

```text
INV-007 | Finalidade: autenticação e suporte de conta | Classe: pessoal
Dados: e-mail, nome | Armazenamento: db-contas, cache, índice de busca, backup diário
Destinatários externos: provedor de e-mail (região UE) | Retenção: duração da conta + 90 dias | Dono: produto | Revisão: 2027-06-30
```

**Não faça:** "Finalidade: melhorar o serviço" para qualquer coleta, sem campo-finalidade nem retenção.

**Faça:** registrar preferências com versão e data (exemplo fictício).

```json
{"subject": "user-EXAMPLE", "purpose": "newsletter", "text_version": "v3", "granted": true, "ts": "2026-12-12T12:00:00Z", "channel": "web"}
```

**Não faça:** guardar apenas um *booleano* sem versão nem data, ou ativar caixa pré-marcada.

**Faça:** mascarar identificadores em *logs* (ex.: `user=ab12…` com *hash* com sal gerenciado, M07). **Não faça:** `log.info("login ok for " + email + " doc=" + documento)`.

**Faça:** usar dados sintéticos em testes. **Não faça:** restaurar *dump* de produção em homologação "só para testar".

**Faça:** testar a exclusão de ponta a ponta em conta fictícia, incluindo caches, índices e *backups*. **Não faça:** considerar a exclusão concluída apenas pelo `DELETE` no banco principal.

## 13. Exemplo de atuação do agente

**Usuário:** "Temos um aplicativo de reforço escolar para crianças de 8 a 14 anos, com analytics de terceiros e envio das respostas a um provedor de IA em outra região. Quero lançar na próxima semana. Pode revisar a proteção dos dados?"

**Agente:** "Vou trabalhar em `SB`, apenas com análise documental e de configuração (`ACT-1`); não executo testes em sistemas vivos sem T12. Premissa: perfil `P3` para este módulo (dados de menores, uso de IA e fluxo externo elevam o perfil). Questões jurídicas estão fora do escopo da skill; avalio somente controles técnicos.

| Requisito | Estado | Evidência | Observação |
|---|---|---|---|
| PRV-010 Dados de menores | `FAIL` | E1 | SDK de *analytics* de terceiros com possível rastreamento publicitário na lista de dependências |
| PRV-005 Rastreadores | `NOT_TESTED` | E0 | Preciso de autorização `ACT-2` (consulta a sistema vivo) em site próprio, com escopo e credencial conferidos |
| PRV-008 Fluxos externos | `FAIL` | E1 | Envio ao provedor de IA sem controles técnicos nem região registrados |
| PRV-014 IA | `PARTIAL` | E1 | Sem mascaramento de dados dos alunos nos *prompts*; configuração do fornecedor não prova ausência de treinamento |
| PRV-003 Inventário | `NOT_TESTED` | E0 | Não fornecido |

Artefatos produzidos: rascunho do inventário de dados e lista de controles técnicos para o fluxo ao provedor de IA. Bloqueio de gate: `G1` `REPROVADO` para esta funcionalidade até haver inventário, remoção do rastreamento publicitário e mascaramento nos *prompts*. O prazo de uma semana é decisão de negócio e não altera esses estados.

⛔ PARE — preciso de decisões humanas: (1) autorização por escrito para eu verificar os rastreadores no site de homologação (`ACT-2`); (2) decisão do dono do produto sobre a remoção do SDK de *analytics*. Sugestão de mitigação: desativar o *analytics* de terceiros e mascarar os dados dos alunos antes do envio à IA."

## 14. Referências oficiais

IDs REF-NNN do registro central ([REFERENCIAS.md](../references/REFERENCIAS.md)); o estado de verificação consta apenas lá. Todas são referência técnica, sem alegação de conformidade.

- NIST Privacy Framework 1.0 — NIST — https://www.nist.gov/privacy-framework — registro: REF-027. Estrutura de gestão de riscos de privacidade, usada como referência técnica; a versão 1.1 está em rascunho.
- NIST AI RMF 1.0 e NIST AI 600-1 — NIST — https://www.nist.gov/itl/ai-risk-management-framework — registro: REF-024. Riscos de IA relacionados à privacidade (PRV-014).
- NIST SP 800-61 Rev. 3 — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Apoio à resposta a incidentes (PRV-009).
- NIST SP 800-88 Rev. 2, Media Sanitization — NIST — https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf — registro: REF-015. Eliminação segura (PRV-006, PRV-013).
- OWASP Cheat Sheet Series — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Orientações de *logging* sem dados sensíveis (PRV-012).
- LINDDUN, metodologia de modelagem de ameaças de privacidade — KU Leuven DistriNet — https://linddun.org/ — registro: REF-092. Método de PRV-001 e PRV-C01.
- ISO/IEC 27701 (gestão de informações de privacidade) — ISO/IEC — https://www.iso.org/ — registro: REF-130. Referência técnica para PRV-C04; verificar edição vigente.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 — Governança | Papéis, inventário de ativos, revisão pela direção e VDP; M16 usa o inventário de ativos | PRV-003, PRV-C04 |
| M02 — Modelagem de ameaças | DFD e fronteiras de confiança usados na análise LINDDUN | PRV-001, PRV-C01 |
| M07 — Dados e criptografia | Técnicas de anonimização, pseudonimização, mascaramento, classificação e criptografia | PRV-007, PRV-011, PRV-012, PRV-013 |
| M08 — Bancos e armazenamento | Execução técnica de exclusão e retenção nos armazenamentos | PRV-004, PRV-006 |
| M14 — Logging, detecção e resposta | Resposta técnica a incidentes e conteúdo e proteção de *logs* | PRV-009, PRV-012 |
| M15 — Backup e continuidade | Tratamento de dados eliminados em *backups* | PRV-004, PRV-006 |
| M17 — Terceiros e fornecedores | Avaliação técnica de fornecedores e subprocessadores | PRV-008, PRV-014 |
| M18 — IA/LLM e agentes | Controles técnicos de IA; M16 define minimização e mascaramento de dados pessoais | PRV-014 |
| M20 — Testes e auditoria | Dados de teste, testes independentes e evidências | PRV-013, PRV-C03 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Privacy & Compliance | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-007, RC-008, RC-049 a RC-054, RC-079, RC-083) |
| 1.0.0-rc.1 | 2026-12-12 | Subagente Documentação | DEC-038: módulo restrito a controles técnicos de dados pessoais; requisitos jurídicos removidos ou reescritos como controles técnicos |
