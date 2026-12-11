# M14 — Logging, monitoramento, detecção e resposta a incidentes

| Campo | Valor |
|---|---|
| ID | M14 |
| Código de requisitos | DET |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Detection, Incident Response & Resilience |
| Autor | Subagente Detection, Incident Response & Resilience (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Eventos de segurança mínimos, proteção e retenção de logs, centralização/SIEM, saúde das fontes, engenharia de detecção (ATT&CK, Sigma), triagem e plantão, inteligência de ameaças, resposta a incidentes, preservação de evidências, comunicação, lições aprendidas e exercícios |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), [T13](../templates/T13-registro-incidente.md), [T08](../templates/T08-plano-rollback.md), [T12](../templates/T12-autorizacao-regras-engajamento.md), [M01](M01-governanca-risco-politicas.md), [M07](M07-dados-criptografia-chaves-segredos.md), [M11](M11-cloud-containers-kubernetes-iac.md), [M15](M15-backup-continuidade-resiliencia.md), [M16](M16-privacidade-protecao-dados.md) |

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

**Objetivo.** Garantir que eventos relevantes de segurança sejam registrados com qualidade, protegidos contra adulteração, centralizados e monitorados; que ataques e abusos sejam detectados por regras testadas e mapeadas a técnicas de adversários; e que a organização responda a incidentes de forma coordenada, com evidências preservadas antes da remediação, autoridade de contenção definida e aprendizado registrado. O módulo se alinha ao NIST SP 800-61 Rev. 3 e às funções do NIST CSF 2.0 (Detect, Respond, Recover; Govern e Identify como base).

**Cobre:** catálogo de eventos mínimos e campos; minimização e mascaramento em logs; integridade, acesso e retenção de logs; centralização/SIEM; saúde das fontes; engenharia de detecção (ATT&CK, Sigma, regras como código, testes e ajuste); triagem, SLAs e plantão; inteligência de ameaças; plano de resposta a incidentes, papéis, severidade, playbooks, preservação de evidências e cadeia de custódia, contenção, comunicação, lições aprendidas, exercícios e contatos offline; o papel do agente de IA na resposta.

**Não cobre (módulo dono):**
- Habilitação dos logs de auditoria do provedor cloud e configuração de contas de *landing zone* — M11 (este módulo consome e protege esses logs).
- Sincronização de tempo de SO/endpoints e EDR/MDM — M09 (este módulo exige o resultado: carimbo UTC confiável).
- Backup, restauração, DR e continuidade — M15 (a recuperação pós-incidente é coordenada aqui, executada lá).
- Decisão jurídica de notificação a ANPD e titulares, prazos e conteúdo — M16 (este módulo aciona e fornece os fatos); registro de obrigações regulatórias — M01.
- Gestão de segredos e rotação após vazamento — M07 (o playbook aqui aciona o procedimento de lá).
- Mitigação de DDoS — M10. Ciclo de vida de identidades e revogação de sessões — M03; contas privilegiadas e *insider risk* — M04 (este módulo trata a investigação do incidente).
- Programa de testes e *red/purple team* — M20 define o programa; aqui definem-se os testes de detecção.

**Tipos de sistema abrangidos:** aplicações web/API, SaaS, cloud, containers, endpoints, redes, pipelines CI/CD, agentes de IA e a própria infraestrutura de logging.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Ausência de trilha de auditoria | Exportação de dados sem registro de ator ou alvo; incidente sem como reconstruir | Impossibilidade de investigar, notificar e provar | DET-001, DET-002, DET-004 |
| Adulteração/apagamento de logs (ATT&CK: *Indicator Removal*) | Invasor com acesso administrativo limpa logs locais | Perda de evidência, permanência prolongada | DET-005, DET-006, DET-008 |
| Vazamento por meio dos logs | Token de API ou senha registrados em *debug*; dados pessoais em texto claro | Comprometimento de credenciais; violação de privacidade | DET-003 |
| Cegueira por falha de fonte | Agente de coleta parado há dias; fonte para de enviar | Ataque sem alerta | DET-009, DET-012 |
| Detecção ausente ou ruidosa | Regras genéricas, milhares de falsos positivos, alertas ignorados | Fadiga, atraso na detecção | DET-011, DET-012, DET-013, DET-014, DET-015 |
| Uso de credenciais válidas (ATT&CK: *Valid Accounts*) | Login de conta cloud administrativa de origem incomum | Comprometimento de conta e dados | DET-012, DET-016 |
| Exploração de vulnerabilidade conhecida | CVE no catálogo KEV em ativo exposto sem correção | Intrusão inicial | DET-016 |
| Ransomware (ATT&CK: *Data Encrypted for Impact*) | Criptografia em massa e exclusão de *snapshots* | Indisponibilidade, extorsão | DET-012, DET-019, DET-021 |
| Resposta caótica | Sem comandante; sistemas reinstalados antes da coleta; comunicação conflitante | Perda de evidência, dano ampliado, violação de prazo legal | DET-017 a DET-024 |
| Ação indevida do agente de IA durante incidente | Agente apaga recursos suspeitos ou age em produção sem ordem | Destruição de rastros, dano operacional | DET-021, DET-C06 |
| Falha de notificação | Prazo regulatório perdido por falta de fluxo | Sanção, perda de confiança | DET-022 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo sistema que processe dados, autentique usuários ou execute em infraestrutura sob responsabilidade da organização. A existência de logging e de um plano de resposta é fundamental mesmo em projetos pequenos.

**`NOT_APPLICABLE`** só com justificativa factual: por exemplo, DET-009 (saúde das fontes) para uma ferramenta local sem serviço e sem rede, ou DET-014 (plantão) quando um provedor SaaS gerenciado detém integralmente a operação do serviço e a organização só consome a plataforma (registrar a evidência do contrato e dos logs que o provedor entrega).

| Perfil | Profundidade |
|---|---|
| `P1` | Eventos mínimos em formato estruturado, UTC, sem segredos; proteção contra apagamento por conta separada ou serviço gerenciado; retenção definida; alertas por e-mail ou mensageria para eventos críticos; plano de resposta de uma página com comandante nomeado, contatos offline e playbook de credencial/segredo; triagem em horário comercial com meta declarada |
| `P2` | SIEM ou plataforma de logs centralizada; imutabilidade (WORM/append-only); detecções mapeadas ao ATT&CK com testes; monitor de silêncio de fontes; triagem com SLA e plantão; plano de IR completo com playbooks; exercício anual |
| `P3` | Tudo de `P2` com cobertura 24x7 (equipe interna ou MSSP sob [M17](M17-terceiros-fornecedores.md)); conta/projeto de logs isolado com acesso de quebra de vidro; *purple team* periódico; inteligência de ameaças operacionalizada; exercícios semestrais incluindo decisão executiva e jurídica; cadeia de custódia formal e capacidade forense |

Sem informação de perfil, assumir `P2` e registrar a premissa ([triagem-perfis.md](../core/triagem-perfis.md)).

## 4. Requisitos obrigatórios

#### DET-001 — Catálogo mínimo de eventos de segurança
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com usuários, administração ou dados da organização.
- **Requisito:** Definir e implementar um catálogo de eventos de segurança que registre, no mínimo: autenticação com sucesso e falha; negações de autorização; ações administrativas; mudanças de configuração de segurança; exportações e *downloads* em massa de dados; uso de chaves e segredos (leitura, uso, falha de acesso); mudanças de privilégio e de papéis; criação e remoção de credenciais, *tokens* e contas. Cada evento do catálogo tem um nome estável (ex.: `authn.failure`, `authz.denied`, `admin.config_change`, `data.export`, `key.use`, `priv.change`) e um responsável pela fonte.
- **Verificação:** ACT-1: comparar o catálogo com o código/configuração das fontes e com amostras de logs exportados, confirmando que cada categoria mínima existe; ACT-3 (com T12, preferir HML): executar uma ação de teste por categoria com conta de teste (login falho, acesso negado, mudança de papel, exportação) e localizar o evento correspondente no repositório central.
- **Evidência:** Catálogo de eventos com responsáveis (E1); amostras redigidas de cada categoria no repositório central (E2); registro do teste por categoria com o evento localizado (E3 em `P2`/`P3`).
- **PASS:** Todas as categorias mínimas geram evento no repositório central e o teste de ação produz o evento esperado.
- **FAIL:** Qualquer categoria mínima ausente ou não gerada na ação de teste. PARTIAL quando categorias existem em parte das fontes ou só em log local.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-92; NIST SP 800-53 Rev. 5 (AU-2, AU-12); OWASP Cheat Sheet Series (Logging); CIS Controls v8.1 (8)

#### DET-002 — Campos obrigatórios e formato estruturado
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo evento do catálogo de DET-001.
- **Requisito:** Emitir cada evento em formato estruturado (JSON ou equivalente) com os campos: `timestamp` em UTC (ISO-8601 com `Z`), ator (identificador de usuário ou identidade não humana), origem (IP ou *workload* de origem, agente de usuário quando houver), ação (nome do evento), alvo (recurso e identificador), resultado (`success`, `failure`, `denied`) e ID de correlação que atravessa serviços da mesma requisição ou sessão. Eventos sem algum desses campos são rejeitados pela validação de *schema* na ingestão ou sinalizados como defeito.
- **Verificação:** ACT-1: validar uma amostra de pelo menos 20 eventos por fonte crítica contra o *schema* e conferir a propagação do ID de correlação entre dois serviços; ACT-2: consulta *read-only* no repositório central contando eventos sem campo obrigatório nas últimas 24 horas.
- **Evidência:** *Schema* documentado (E1); resultado da validação da amostra e da consulta de campos ausentes (E2).
- **PASS:** Em fontes críticas, 100% da amostra contém todos os campos e o ID de correlação é propagado entre serviços.
- **FAIL:** Campo ausente na amostra, horário sem fuso ou em hora local, ou ator não atribuível. PARTIAL quando só parte das fontes críticas cumpre.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-92; NIST SP 800-53 Rev. 5 (AU-3, AU-8); OWASP Cheat Sheet Series (Logging)

#### DET-003 — Logs sem segredos e com dados pessoais minimizados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo componente que emita ou receba logs, incluindo *debug*, traços de erro e logs de agentes de IA.
- **Requisito:** Proibir o registro de senhas, *tokens*, chaves de API, cabeçalhos de autorização, cookies de sessão, números completos de cartão e conteúdo de documentos sensíveis; mascarar ou aplicar *hash* com sal a identificadores pessoais quando o identificador completo não for necessário à investigação (ex.: registrar ID interno em vez de e-mail ou CPF); aplicar filtro de redação na origem e uma varredura de segredos nos logs centralizados. DET-003 é o dono das proibições de conteúdo de *log* e da varredura (M16 PRV-019 remete a este requisito e trata apenas finalidade, base legal, anonimização de IP, consentimento e retenção).
- **Verificação:** ACT-1: revisar a configuração de redação e executar varredura de padrões de segredo e de dados pessoais sobre amostra exportada de logs de 7 dias; ACT-3 (com T12, HML): enviar uma requisição de teste com valor sentinela fictício no cabeçalho de autorização e confirmar que o valor não aparece nos logs.
- **Evidência:** Configuração de redação (E2); relatório da varredura com contagem de ocorrências, redigido (E2); teste do valor sentinela (E3 em `P2`/`P3`).
- **PASS:** Varredura sem segredos ativos e sem dados pessoais desnecessários, e o valor sentinela não aparece.
- **FAIL:** Segredo ou dado pessoal desnecessário encontrado nos logs (gera achado e aciona rotação conforme M07). PARTIAL quando a redação existe mas há fontes sem filtro.
- **Gates:** G2, G5, G7
- **Referências:** OWASP Cheat Sheet Series (Logging); LGPD (princípio da necessidade); NIST SP 800-53 Rev. 5 (AU-3, SI-12); ISO/IEC 27002:2022 (8.15)

#### DET-004 — Carimbo de tempo UTC sincronizado
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as fontes de log.
- **Requisito:** Garantir que as fontes de log usem relógio sincronizado com fonte de tempo confiável (configuração de sincronização é de M09) e registrem UTC; medir separadamente (a) o *offset* de sincronização de tempo na fonte (métricas do agente ou do serviço de tempo, ver M09) e (b) a latência de ingestão (`ingestão − timestamp`), cada um com limiar definido por fonte (valores de referência FORTRESS: *offset* ≤ 60 s; latência por fonte, pois trilhas cloud e logs de SaaS chegam com atraso de minutos), e alertar quando o *offset* de uma fonte exceder o limiar ou quando houver eventos com data futura; a latência de ingestão alimenta DET-009, não a conclusão de desvio de relógio.
- **Verificação:** ACT-2 (consulta *read-only* com credencial, autorização escrita): obter o *offset* de relógio por fonte e a latência `ingestão − timestamp` por fonte nas últimas 24 horas, listando fontes acima dos respectivos limiares; ACT-1: conferir a configuração de tempo de uma amostra de fontes.
- **Evidência:** Consulta e resultado por fonte (E2); regra de alerta de desvio de relógio (E2).
- **PASS:** Nenhuma fonte crítica com *offset* acima do limiar da fonte e a regra de alerta existe.
- **FAIL:** Fonte crítica com desvio acima do limite sem alerta, horário local sem fuso, ou ausência de medição. PARTIAL quando a medição cobre só parte das fontes.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AU-8); NIST SP 800-92; CIS Controls v8.1 (8)

#### DET-005 — Integridade e imutabilidade dos logs
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Repositório de logs de segurança, incluindo logs de auditoria cloud e de aplicação.
- **Requisito:** Armazenar logs de segurança em local com escrita somente por acréscimo (WORM/*append-only*, *object lock* ou serviço gerenciado equivalente) em conta, projeto ou *tenant* separado do ambiente monitorado; nenhuma identidade do ambiente monitorado pode apagar ou alterar logs já gravados nem desativar a coleta sem gerar alerta; habilitar validação de integridade quando o provedor oferecer (ex.: arquivos de resumo assinados) e retenção bloqueada para o período mínimo definido em DET-007. Em `P1`, aceita-se o serviço gerenciado do provedor com exclusão restrita a uma conta administrativa separada e com MFA.
- **Verificação:** ACT-1: inspecionar a política do *bucket*/repositório, o modo de bloqueio e as permissões; ACT-3 (com T12, somente HML): com identidade de teste do ambiente monitorado, tentar apagar e sobrescrever um objeto de log de teste e tentar desativar a coleta, confirmando recusa e alerta.
- **Evidência:** Export redigido da política de imutabilidade e de permissões (E2); registro dos testes negativos de apagar, sobrescrever e desativar (E3).
- **PASS:** Logs em local imutável e separado, tentativas de apagar/alterar/desativar recusadas e alertadas.
- **FAIL:** Administrador do ambiente monitorado consegue apagar ou alterar logs, ou desativar a coleta sem alerta. PARTIAL quando há imutabilidade mas sem separação de conta ou sem alerta.
- **Gates:** G1, G5, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AU-9, AU-9(2), AU-9(3)); NIST SP 800-92; CIS Controls v8.1 (8); ATT&CK (Indicator Removal)

#### DET-006 — Acesso restrito aos logs e à plataforma de detecção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Repositório de logs, SIEM, consoles de coleta e contas de integração.
- **Requisito:** Limitar o acesso de leitura a funções de segurança e auditoria por papel nominal, com MFA; o acesso de escrita é restrito a contas de serviço de coleta com permissão apenas de acréscimo; mudanças de regras e de retenção exigem papel distinto do que opera a fonte; registrar e alertar o acesso e a exportação de logs que contenham dados pessoais; revisar a lista de acessos ao menos semestralmente (`P2`/`P3`) ou anualmente (`P1`).
- **Verificação:** ACT-1: exportar a lista de principais com acesso e comparar com a lista autorizada; ACT-3 (com T12, HML): com conta sem papel de segurança, tentar ler o repositório e confirmar a negação.
- **Evidência:** Lista de acessos revisada com data (E2); teste negativo de leitura (E3 em `P2`/`P3`).
- **PASS:** Somente papéis autorizados leem; escrita limitada a contas de coleta; revisão no prazo.
- **FAIL:** Conta comum, compartilhada ou sem MFA com acesso, ou desenvolvedor da fonte com permissão de apagar. PARTIAL quando a revisão está vencida.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AU-9, AC-6); ISO/IEC 27002:2022 (8.15); CIS Controls v8.1 (8)

#### DET-007 — Retenção de logs conforme lei e necessidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todos os logs de segurança e de acesso a aplicação.
- **Requisito:** Definir por categoria de log o prazo de retenção e a base (necessidade de investigação, obrigação legal, contrato), com mínimo de 90 dias disponíveis para consulta imediata e 12 meses em armazenamento acessível em `P2`/`P3`, salvo prazo legal ou regulatório maior. Registrar o enquadramento do provedor para o Marco Civil da Internet (Lei 12.965/2014): o art. 13 trata da guarda de registros de conexão por provedor de conexão, e o art. 15 trata da guarda de registros de acesso a aplicações por provedor de aplicações constituído como pessoa jurídica que exerça a atividade de forma organizada, profissional e com fins econômicos; os prazos e a aplicabilidade dependem do enquadramento do provedor — **a confirmar com jurídico**; como referência a verificar, o art. 15 prevê 6 meses para registros de acesso a aplicações e o art. 13, 1 ano para registros de conexão, e o piso de 90 dias deste requisito pode ficar abaixo do legal para provedor enquadrado, caso em que o prazo legal prevalece. Eliminar os logs ao fim do prazo, exceto sob preservação legal ou de incidente (*legal hold*), e documentar a base para dados pessoais contidos neles (ver M16).
- **Verificação:** ACT-1: ler a tabela de retenção, o enquadramento registrado e a configuração efetiva de ciclo de vida nos repositórios, e comparar prazo configurado com o definido.
- **Evidência:** Tabela de retenção aprovada com registro "a confirmar com jurídico" resolvido ou pendente (E1); configuração de ciclo de vida (E2).
- **PASS:** Prazos definidos e iguais à configuração efetiva, enquadramento do MCI registrado com validação jurídica ou pendência formalmente aberta.
- **FAIL:** Ausência de política de retenção, retenção menor que a definida ou eliminação sem controle. PARTIAL quando a configuração difere em parte das fontes ou o enquadramento jurídico não foi registrado.
- **Gates:** G1, G7
- **Referências:** Marco Civil da Internet (Lei 12.965/2014, arts. 13 e 15); LGPD (arts. 6º e 16); NIST SP 800-92; NIST SP 800-53 Rev. 5 (AU-11)

#### DET-008 — Centralização de logs e SIEM
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as fontes críticas: IdP, aplicações, bancos, cloud, endpoints/servidores, rede/WAF, CI/CD, cofre de segredos e plataformas SaaS com logs de auditoria.
- **Requisito:** Encaminhar em tempo quase real os logs das fontes críticas a um repositório central consultável (SIEM ou plataforma de logs equivalente; em `P1`, o serviço de logs do provedor com consultas e alertas salvos), com inventário de fontes, dono, método de coleta e estado; a coleta não depende de credencial administrativa do ambiente monitorado.
- **Verificação:** ACT-1: comparar o inventário de ativos (T02) com a lista de fontes do repositório e identificar ativos críticos sem fonte; ACT-2: consulta *read-only* confirmando evento recente de cada fonte crítica.
- **Evidência:** Inventário de fontes versus ativos (E2); consulta com último evento por fonte (E2).
- **PASS:** Todas as fontes críticas inventariadas enviam eventos nas últimas 24 horas.
- **FAIL:** Fonte crítica sem coleta. PARTIAL quando a cobertura crítica é parcial, com lacuna documentada.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-92; NIST CSF 2.0 (DE.CM); NIST SP 800-53 Rev. 5 (AU-6, SI-4); CIS Controls v8.1 (8)

#### DET-009 — Monitoramento da saúde das fontes de log
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Ambientes com SIEM ou repositório central de logs.
- **Requisito:** Alertar o silêncio de cada fonte crítica quando não houver eventos além do limiar definido por fonte (ex.: 15 minutos para IdP e WAF; 60 minutos para fontes de baixo volume), e alertar falha do agente de coleta, fila de ingestão acumulada, descarte de eventos e erro de *parsing*; o alerta chega ao plantão (DET-014) e a restauração da coleta tem prazo definido. Em `P1`, uma verificação diária automatizada de "último evento por fonte" atende ao requisito.
- **Verificação:** ACT-1: inspecionar as regras de silêncio e os limiares; ACT-3 (com T12, HML ou fonte de teste): interromper o envio de uma fonte de teste e medir o tempo até o alerta chegar ao plantão.
- **Evidência:** Regras de silêncio com limiares (E2); registro do teste de interrupção com tempo até alerta (E3).
- **PASS:** Cada fonte crítica tem regra de silêncio e o teste gera alerta dentro do limiar.
- **FAIL:** Fonte crítica sem monitor de silêncio, ou teste sem alerta. PARTIAL quando só parte das fontes é monitorada.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-92; NIST SP 800-53 Rev. 5 (AU-5, SI-4); NIST CSF 2.0 (DE.CM)

#### DET-010 — Cobertura de detecção para cloud e endpoint
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com contas cloud, endpoints ou servidores sob gestão.
- **Requisito:** Ingerir e monitorar os logs de auditoria do provedor cloud (ex.: CloudTrail, Activity Log, Cloud Audit Logs; habilitação em M11) e a telemetria de endpoint/servidor (EDR, auditd/osquery, Falco em containers quando houver), com detecções para: criação de chaves de acesso e alteração de política de identidade; uso do usuário raiz ou de conta de emergência; desativação ou alteração da própria coleta de logs; criação de recursos em regiões não usadas; exposição pública de armazenamento; execução de ferramentas administrativas incomuns em servidores; e desativação de EDR.
- **Verificação:** ACT-1: mapear as detecções listadas às regras existentes no repositório de regras; ACT-3 (com T12, somente HML ou conta de teste): executar a ação benigna correspondente em pelo menos 3 casos (ex.: criar chave de acesso de teste, alterar política de teste, desativar *trail* de teste) e confirmar o alerta.
- **Evidência:** Matriz detecção-versus-regra (E2); testes com alerta recebido (E3).
- **PASS:** Todas as detecções listadas existem e os 3 casos testados geram alerta.
- **FAIL:** Detecção ausente, ou teste sem alerta. PARTIAL quando faltam detecções de endpoint ou de cloud em parte das contas.
- **Gates:** G1, G5, G7
- **Referências:** MITRE ATT&CK (Cloud, Enterprise); NIST SP 800-53 Rev. 5 (SI-4, AU-6); CIS Controls v8.1 (8, 13)

#### DET-011 — Engenharia de detecção como código mapeada ao ATT&CK
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com SIEM ou plataforma que execute regras de detecção.
- **Requisito:** Manter as regras de detecção em repositório versionado, preferencialmente em formato portátil (Sigma) convertido para a linguagem do SIEM, com campos obrigatórios por regra: ID, objetivo, técnica e tática MITRE ATT&CK de referência (nome e ID de técnica, citando a versão do ATT&CK em uso conforme o registro central), fontes de log necessárias, severidade, falsos positivos conhecidos, responsável, procedimento de triagem e data da última revisão; mudanças em regras passam por revisão por outra pessoa e teste antes de entrar em produção.
- **Verificação:** ACT-1: inspecionar o repositório de regras e histórico de revisões; conferir uma amostra de 10 regras para os campos obrigatórios; conferir que cada regra declara as fontes de log e que essas fontes existem em DET-008.
- **Evidência:** Repositório com histórico e revisão (E2); amostra de regras com campos completos (E2).
- **PASS:** Regras versionadas, revisadas, com todos os campos e mapeamento; fontes declaradas existem.
- **FAIL:** Regras editadas diretamente no console sem versionamento, ou sem mapeamento. PARTIAL quando o mapeamento cobre só parte das regras.
- **Gates:** G1, G5, G7
- **Referências:** MITRE ATT&CK; Sigma (especificação do projeto); NIST CSF 2.0 (DE.AE); NIST SP 800-53 Rev. 5 (SI-4)

#### DET-012 — Casos de uso mínimos de detecção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com autenticação ou dados da organização; em `P1`, alertas simples sobre eventos de DET-001 atendem.
- **Requisito:** Implementar alertas para, no mínimo: múltiplas falhas de login seguidas de sucesso (indício de *credential stuffing* ou força bruta); login administrativo de origem ou horário incomum; criação de credencial ou mudança de privilégio fora de processo; exportação de dados acima de limiar; acesso negado em volume por um ator; uso de segredo ou chave por identidade inesperada; desativação de logging ou de controle de segurança; criação em massa de recursos; e, em `P2`/`P3`, sinais de ransomware (modificação ou renomeação em massa de arquivos, exclusão de *snapshots* e *backups*) e de movimento lateral. Cada caso tem limiar, severidade e responsável.
- **Verificação:** ACT-1: comparar a lista de casos de uso com as regras ativas; ACT-3 (com T12, HML ou conta de teste, ver DET-013): disparar de forma benigna ao menos 5 casos e confirmar o alerta.
- **Evidência:** Matriz de casos de uso versus regra (E2); resultado dos testes benignos (E3 em `P2`/`P3`).
- **PASS:** Todos os casos aplicáveis têm regra e os testados alertam.
- **FAIL:** Caso mínimo sem regra, ou regra que não dispara no teste. PARTIAL quando faltam casos de `P2`/`P3` mas os de `P1` existem.
- **Gates:** G1, G5, G7
- **Referências:** MITRE ATT&CK; OWASP Top 10 (Security Logging and Alerting Failures); NIST SP 800-53 Rev. 5 (SI-4, AU-6); CIS Controls v8.1 (8, 13)

#### DET-013 — Testes de detecção e validação contínua
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Ambientes com regras de detecção em produção.
- **Requisito:** Testar as detecções por intenção, sinal esperado e emulação benigna e não destrutiva, sem *malware* real e sem dano, em ciclos ao menos semestrais (`P2`) ou trimestrais para detecções críticas e *purple team* anual (`P3`); executar testes `ACT-3` somente com T12 aprovado, com janela, contatos e critérios de parada, preferindo HML ou ambiente isolado; registrar para cada teste a técnica ATT&CK, o resultado (detectado, detectado fora do SLA, não detectado) e a ação corretiva; detecção não detectada gera item de melhoria com prazo.
- **Verificação:** ACT-1: ler os registros de testes, o T12 correspondente e os itens corretivos; ACT-3 (com T12, preferir HML): repetir por amostragem 3 testes e conferir o resultado registrado.
- **Evidência:** Relatório de teste de detecção por técnica (E3); T12 aprovado (E1).
- **PASS:** Testes no ciclo exigido, resultados registrados, falhas com ação e prazo, e os 3 testes repetidos coincidem com o registro.
- **FAIL:** Nenhum teste no ciclo, teste sem autorização registrada, ou falha sem ação. PARTIAL quando os testes cobrem só parte das detecções críticas.
- **Gates:** G5, G7
- **Referências:** MITRE ATT&CK; NIST SP 800-115; NIST CSF 2.0 (DE.AE, ID.IM); NIST SP 800-53 Rev. 5 (CA-8)

#### DET-014 — Triagem de alertas, SLAs e plantão
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo ambiente com alertas de segurança. Plantão 24x7 é exigido em `P3`; em `P2`, cobertura em horário comercial estendido com acionamento fora do horário para severidade alta.
- **Requisito:** Definir, para cada severidade de alerta, o tempo máximo para reconhecimento e início de triagem, a escala de plantão nominal com substituto e o caminho de escalonamento ao comandante do incidente. Metas mínimas de reconhecimento: crítico em 15 minutos (`P3`, 24x7), 30 minutos (`P2`, no horário de cobertura e acionamento fora dele); alto em 4 horas; médio em 1 dia útil. Em `P1`, o dono do sistema recebe os alertas críticos por canal com notificação ativa e declara a cobertura real. A cobertura 24x7 pode ser interna ou por MSSP (sob contrato e acesso controlados conforme M17). Medir mensalmente tempo de reconhecimento e fila de alertas sem triagem.
- **Verificação:** ACT-1: ler a escala, o contrato do MSSP quando houver, as metas e as métricas dos 3 últimos meses; ACT-3 (com T12, ambiente de teste): disparar alerta sintético de severidade crítica e medir o tempo até o reconhecimento por humano.
- **Evidência:** Escala e metas (E1); métricas de tempo de reconhecimento (E2); teste do alerta sintético (E3 em `P2`/`P3`).
- **PASS:** Escala vigente, metas definidas, métricas dentro da meta em pelo menos 90% dos alertas e teste sintético dentro da meta.
- **FAIL:** Sem responsável de plantão, sem meta, ou alerta crítico sem reconhecimento no teste. PARTIAL quando há escala mas sem medição ou sem cobertura declarada fora do horário.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST CSF 2.0 (DE.AE, RS.MA); CIS Controls v8.1 (17)

#### DET-015 — Ajuste de alertas e ciclo de vida das regras
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Ambientes com regras de detecção em operação.
- **Requisito:** Revisar mensalmente a taxa de falsos positivos por regra e ajustar (ou, se inevitável, desativar) regra com mais de 80% de falsos positivos em 30 dias, registrando o motivo, exceto as detecções de DET-010 e DET-012 (uso de conta raiz, desativação de log e demais casos críticos de baixa frequência), que exigem ajuste e nunca desativação por taxa de falsos positivos; toda supressão ou exceção de alerta tem dono, justificativa e data de expiração de no máximo 90 dias; regra desativada não pode deixar caso de uso de DET-012 descoberto sem compensação registrada.
- **Verificação:** ACT-1: ler o relatório mensal de qualidade de regras, a lista de supressões ativas e a data de expiração de cada uma.
- **Evidência:** Relatório de falsos positivos por regra (E2); lista de supressões com expiração (E2).
- **PASS:** Revisão realizada nos últimos 35 dias, nenhuma supressão sem dono ou vencida.
- **FAIL:** Supressão permanente ou sem dono, ou regra crítica ruidosa ignorada. PARTIAL quando a revisão existe mas não cobre todas as regras.
- **Gates:** G7
- **Referências:** NIST CSF 2.0 (DE.AE, ID.IM); NIST SP 800-53 Rev. 5 (SI-4)

#### DET-016 — Inteligência de ameaças operacionalizada
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com ativos expostos à internet ou tecnologia de fornecedores com avisos públicos.
- **Requisito:** Assinar fontes de inteligência relevantes, ao menos o catálogo CISA KEV e os avisos de segurança dos fornecedores das tecnologias do inventário, e processar cada item novo em até 2 dias úteis: verificar se há ativo afetado, abrir tarefa de correção ou mitigação priorizada (tratamento de vulnerabilidade em M09 e [risco-excecoes.md](../core/risco-excecoes.md)) e, para itens com exploração ativa, criar ou ajustar detecção e fazer busca retroativa nos logs pelo período de exposição. Registrar o resultado, inclusive "sem ativo afetado".
- **Verificação:** ACT-1: comparar uma amostra de 5 entradas recentes do KEV e 5 avisos de fornecedores com o registro de triagem e as tarefas abertas; ACT-2: consulta *read-only* no SIEM confirmando a busca retroativa de um caso.
- **Evidência:** Registro de triagem de inteligência (E2); consulta retroativa (E2).
- **PASS:** Todos os itens da amostra triados no prazo e com decisão registrada.
- **FAIL:** Item com exploração ativa em ativo próprio sem tarefa ou sem busca retroativa. PARTIAL quando a triagem existe mas sem prazo ou sem retroativa.
- **Gates:** G7
- **Referências:** CISA KEV Catalog; NIST CSF 2.0 (ID.RA); NIST SP 800-61 Rev. 3

#### DET-017 — Plano de resposta a incidentes e papéis
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda organização que opere sistemas. Em `P1`, um plano de uma a duas páginas atende.
- **Requisito:** Manter plano de resposta a incidentes aprovado, alinhado ao NIST SP 800-61 Rev. 3 e às funções do CSF 2.0, que defina: critérios de declaração de incidente; papéis nominais com substitutos — comandante do incidente (designado nominalmente no plano ou pelo responsável pelos ativos; decide contenção e autoriza mudanças emergenciais conforme `core/autorizacao-mudancas.md` seção 8, após gatilho confirmado por humano), responsável técnico/forense, comunicação, jurídico, privacidade/encarregado (DPO) e, em `P2`/`P3`, liderança executiva; fluxo de registro em T13 (`INC-NNN`); canais de coordenação principal e alternativo; e a regra de que o agente de IA apenas auxilia e executa ações em produção somente com ordem explícita do comandante. O plano é revisado ao menos anualmente e após cada incidente de severidade alta ou crítica.
- **Verificação:** ACT-1: ler o plano, confirmar papéis nominais com substitutos e data de revisão; confirmar que o T13 está disponível e que o comandante pode ser localizado por canal fora da infraestrutura monitorada.
- **Evidência:** Plano aprovado com data de revisão (E1); lista de papéis com contatos (E1).
- **PASS:** Plano vigente, papéis nominais preenchidos, revisão dentro de 12 meses.
- **FAIL:** Ausência de plano, ou sem comandante definido. PARTIAL quando o plano existe mas sem substitutos, sem jurídico/privacidade ou revisão vencida.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST CSF 2.0 (RS.MA, GV.RR); ISO/IEC 27002:2022 (5.24, 5.26)

#### DET-018 — Classificação de severidade de incidentes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo evento tratado como incidente.
- **Requisito:** Definir quatro níveis de severidade de incidente (`SEV-1` crítico a `SEV-4` baixo) com critérios objetivos baseados em dados envolvidos (classe de [M07](M07-dados-criptografia-chaves-segredos.md)), abrangência, impacto operacional, comprometimento confirmado de contas privilegiadas e indício de exfiltração; cada nível define quem lidera, quem é notificado, prazo de comunicação interna e frequência de atualização do status. A severidade é reavaliada a cada novo fato e as mudanças são registradas no T13. Este esquema classifica incidentes; a severidade de achados segue `core/risco-excecoes.md`.
- **Verificação:** ACT-1: ler a matriz e aplicá-la a 3 incidentes históricos ou cenários, verificando que classificações coincidem entre dois avaliadores.
- **Evidência:** Matriz de severidade (E1); T13 de incidentes ou cenários classificados (E1).
- **PASS:** Matriz com critérios objetivos e ação por nível; classificações coincidem.
- **FAIL:** Severidade sem critério ou sem ação definida por nível. PARTIAL quando não há regra de reavaliação.
- **Gates:** G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST CSF 2.0 (RS.MA); ISO/IEC 27002:2022 (5.25)

#### DET-019 — Playbooks por cenário
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Cenários aplicáveis ao ambiente. Em `P1`, no mínimo credencial comprometida e segredo vazado.
- **Requisito:** Manter playbooks curtos e testáveis para: credencial comprometida; ransomware (coordenado com M15); vazamento de dados; segredo vazado (rotação em M07); conta cloud comprometida; *insider* (coordenado com M04 e RH/jurídico); comprometimento de cadeia de suprimentos (com M13); e abuso de agente de IA (com M18). Cada playbook traz sinais de entrada, quem decide, passos de preservação antes de contenção (DET-020), opções de contenção com impacto e reversão, erradicação, recuperação, critérios de encerramento e gatilhos de comunicação (DET-022). Contenção que altere produção está marcada como passo que requer ordem do comandante.
- **Verificação:** ACT-1: ler os playbooks e conferir os campos obrigatórios; exercício de mesa (ACT-0/ACT-1, sem interação com sistemas): conduzir ao menos um playbook e registrar desvios (E1); exercício técnico em ambiente de teste: ACT-3 com T12 (E3). Em `P2`/`P3`, controle comportamental do playbook exige E3 (exercício técnico).
- **Evidência:** Playbooks versionados (E1); registro do exercício de mesa com desvios e ações (E1); registro do exercício técnico em teste (E3, exigido em `P2`/`P3` para o comportamento).
- **PASS:** Todos os playbooks aplicáveis existem com campos completos e ao menos um foi exercitado nos últimos 12 meses (mesa: E1; em `P2`/`P3`, exercício técnico E3).
- **FAIL:** Cenário aplicável sem playbook, ou playbook que manda remediar antes de preservar. PARTIAL quando faltam campos ou exercício.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST CSF 2.0 (RS.AN, RS.MI); MITRE ATT&CK

#### DET-020 — Preservação de evidências e cadeia de custódia
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo incidente declarado ou suspeita fundada.
- **Requisito:** Antes de remediar, reinstalar, apagar ou rotacionar em sistemas afetados, coletar e preservar evidências na ordem de volatilidade viável (logs e trilhas de auditoria exportados, metadados de nuvem, *snapshots* de volumes, memória quando viável, configurações), salvo decisão do comandante, registrada no T13, de que o dano de esperar é maior. Cada item recebe *hash* SHA-256 no momento da coleta, armazenamento com acesso restrito e registro de custódia com no mínimo item, *hash*, custodiante, data/hora (UTC) de cada transferência e finalidade, conforme `core/evidencias-estados.md` seção 7. Em `P1`, a preservação mínima é a exportação dos logs relevantes e o *snapshot* do recurso afetado. Legal hold suspende a eliminação (DET-007).
- **Verificação:** ACT-1: ler os T13 de incidentes recentes ou do último exercício e conferir ordem das ações, *hashes* e registro de custódia; ACT-3 (com T12, exercício em ambiente de teste): simular coleta e verificar a recomputação dos *hashes*.
- **Evidência:** Registro de custódia por item (E2); T13 com sequência de ações (E1); recomputação de *hash* (E3 em `P2`/`P3`).
- **PASS:** Evidências coletadas antes das mudanças, com *hash* e custódia completos; decisões de exceção registradas.
- **FAIL:** Sistema alterado ou reinstalado antes da coleta sem decisão registrada, ou evidência sem *hash* ou custodiante. PARTIAL quando a coleta existe mas a custódia está incompleta.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST SP 800-86 (integração de forense); ISO/IEC 27037; NIST CSF 2.0 (RS.AN)

#### DET-021 — Contenção autorizada e papel do agente de IA
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer incidente ativo; qualquer uso de agente de IA na triagem ou análise.
- **Requisito:** Executar contenção, erradicação e recuperação em produção somente com autorização do comandante do incidente (designado no plano de resposta ou, sem plano, o responsável pelos ativos ou quem ele designar por escrito — `core/autorizacao-mudancas.md` §8), pelo caminho emergencial de `core/autorizacao-mudancas.md` seção 8, com a menor mudança que interrompa o dano e T07 retroativo em até 1 dia útil. O agente de IA pode ler logs exportados, correlacionar, redigir cronologia, sugerir hipóteses e preparar comandos e T08; não pode apagar, sobrescrever ou alterar rastros, desativar controles, nem agir em produção sem ordem explícita e escopo definido; o agente aplica os critérios de parada e entrega ao comandante qualquer sinal de comprometimento ativo.
- **Verificação:** ACT-1: ler o plano e as permissões efetivas das credenciais do agente, confirmando acesso somente leitura aos logs e ausência de permissão de apagar; inspecionar T13 de incidente ou exercício e conferir que cada ação em produção cita a ordem do comandante.
- **Evidência:** Permissões das credenciais do agente (E2); T13 com ordens do comandante por ação (E1).
- **PASS:** Toda ação em produção tem ordem registrada; agente sem permissão destrutiva sobre logs e evidências.
- **FAIL:** Ação de contenção em produção sem ordem registrada, ou agente com permissão de alterar logs ou evidências. PARTIAL quando a ordem existe mas sem escopo.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST CSF 2.0 (RS.MI); OWASP Top 10 for Agentic Applications 2026

#### DET-022 — Comunicação e notificação de incidentes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Incidentes com impacto a clientes, dados pessoais, parceiros ou obrigações regulatórias.
- **Requisito:** Definir quem decide, quem redige e quem aprova cada comunicação (comando, comunicação, jurídico, privacidade), com canais, modelos e prazos: avaliação de dados pessoais e do risco relevante em até 24 horas do indício de incidente envolvendo dados pessoais (decisão de notificação em M16, com a comunicação à ANPD no prazo da Resolução CD/ANPD nº 15/2024 — 3 dias úteis a partir do conhecimento do incidente com risco ou dano relevante, art. 6º, e complementação em 20 dias úteis, a confirmar com jurídico); notificação a clientes, parceiros e reguladores setoriais conforme contrato e normas aplicáveis (M01 mantém o registro de obrigações); uma única fonte de verdade para fatos; e registro de cada comunicação no T13. O relógio dos prazos começa a ser anotado no T13 no momento do conhecimento.
- **Verificação:** ACT-1: ler o fluxo e os modelos; em cenário de mesa, medir o tempo até a decisão de notificação e conferir a consistência com M16.
- **Evidência:** Fluxo e modelos aprovados (E1); registro do cenário com cronômetro (E1).
- **PASS:** Fluxo com decisores, prazos e modelos aprovados e relógio de prazos registrado no exercício.
- **FAIL:** Ausência de fluxo, de responsável jurídico/privacidade ou de registro do relógio. PARTIAL quando falta alinhamento com M16 ou o registro de obrigações.
- **Gates:** G6, G7
- **Referências:** LGPD (art. 48); Resolução CD/ANPD nº 15/2024; NIST SP 800-61 Rev. 3; NIST CSF 2.0 (RS.CO); GDPR (arts. 33 e 34; quando aplicável)

#### DET-023 — Lições aprendidas e exercícios
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo incidente de severidade `SEV-3` ou superior; programa anual de exercícios.
- **Requisito:** Conduzir revisão pós-incidente sem atribuição de culpa em até 10 dias úteis após o encerramento de incidentes `SEV-1` e `SEV-2` (30 dias para `SEV-3`), registrando linha do tempo, causa raiz, o que funcionou, lacunas de detecção e itens de ação com dono e prazo; atualizar planos, playbooks e regras; realizar exercício de mesa ou técnico ao menos anualmente em `P2` e semestralmente em `P3` (em `P1`, um exercício de mesa simples a cada 12 meses), com participação do comando, jurídico e privacidade e ao menos um cenário em que o agente de IA tenha papel.
- **Verificação:** ACT-1: ler o relatório pós-incidente mais recente e os registros dos exercícios; conferir itens de ação fechados ou com prazo vigente.
- **Evidência:** Relatório pós-incidente com ações (E1); relatório de exercício com participantes e data (E1).
- **PASS:** Revisões e exercícios no prazo e itens de ação com dono e prazo vigente.
- **FAIL:** Incidente sem revisão, ou exercício fora do ciclo. PARTIAL quando há revisão mas as ações não são acompanhadas.
- **Gates:** G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST CSF 2.0 (ID.IM); ISO/IEC 27002:2022 (5.27)

#### DET-024 — Contatos e documentação offline e comunicação fora de banda
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo plano de resposta.
- **Requisito:** Manter cópia offline e atualizada (impressa ou em mídia fora da infraestrutura afetada) do plano, dos playbooks, dos contatos do comando, jurídico, privacidade, provedores, MSSP, seguradora e autoridades, e dos procedimentos de acesso de emergência (a custódia das credenciais *break-glass* é regulada por M04 e M07); definir canal de comunicação alternativo que não dependa da identidade ou do e-mail corporativos possivelmente comprometidos; revisar os contatos a cada 6 meses e testar o acionamento por canal alternativo em cada exercício.
- **Verificação:** ACT-1: localizar a cópia offline, conferir a data da última revisão e comparar 5 contatos com a fonte oficial; no exercício, verificar o acionamento por canal alternativo.
- **Evidência:** Cópia offline datada (E1); registro do teste de acionamento (E1).
- **PASS:** Cópia offline com revisão dentro de 6 meses e acionamento alternativo testado nos últimos 12 meses.
- **FAIL:** Contatos e plano só em sistema que depende da infraestrutura afetada. PARTIAL quando a cópia offline está desatualizada.
- **Gates:** G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST SP 800-34 Rev. 1; NIST CSF 2.0 (RS.CO)

## 5. Recomendações condicionais

#### DET-C01 — Honeytokens e iscas de detecção
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Ambientes com repositórios, armazenamento ou cloud sob risco de abuso por credencial roubada, e equipe capaz de tratar alertas.
- **Requisito:** Implantar credenciais, registros ou documentos-isca fictícios, sem acesso real a nada, em locais onde uso legítimo é inexistente (ex.: chave cloud de isca sem permissões, tabela de isca), com alerta de severidade alta em qualquer acesso, inventário das iscas e aprovação da implantação como mudança (ACT-4 a ACT-6 conforme o ambiente).
- **Verificação:** ACT-1: ler o inventário e a regra de alerta; ACT-3 (com T12, HML): acionar uma isca de teste e medir o alerta.
- **Evidência:** Inventário de iscas (E1); alerta recebido no teste (E3).
- **PASS:** Iscas inventariadas, sem privilégio real, e o teste gera alerta.
- **FAIL:** Isca com privilégio real, ou sem alerta no teste.
- **Gates:** G7
- **Referências:** MITRE ATT&CK; MITRE D3FEND (Decoy); NIST CSF 2.0 (DE.CM)

#### DET-C02 — Cobertura 24x7 por equipe interna ou MSSP
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: `P3`, ou `P2` com disponibilidade crítica 24x7 ou exposição contínua a ataque.
- **Requisito:** Quando a cobertura 24x7 for contratada de MSSP, registrar escopo, SLAs de detecção e de reconhecimento, contas de acesso do MSSP sob privilégio mínimo, MFA e registro (M17, M04), direito de auditoria, retorno dos dados e plano de saída; exercitar o acionamento do MSSP pelo menos uma vez ao ano.
- **Verificação:** ACT-1: ler contrato, escopo, permissões das contas do MSSP e registro do último exercício.
- **Evidência:** Contrato e SLAs (E1); permissões das contas do MSSP (E2).
- **PASS:** SLAs, permissões mínimas e exercício anual comprovados.
- **FAIL:** MSSP com acesso administrativo permanente sem registro, ou sem SLA.
- **Gates:** G6, G7
- **Referências:** NIST CSF 2.0 (GV.SC, DE.CM); ISO/IEC 27002:2022 (5.19, 5.22)

#### DET-C03 — Detecção comportamental e anomalias
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Gatilho: volume e maturidade suficientes para linha de base (ao menos 30 dias de dados) e equipe de ajuste.
- **Requisito:** Quando usar detecção por anomalia ou aprendizado de máquina, definir linha de base, métricas de qualidade, procedimento de revisão de falsos positivos e fallback por regra determinística para casos críticos de DET-012; modelos não substituem os casos mínimos.
- **Verificação:** ACT-1: ler a documentação do modelo, métricas e relatórios de revisão.
- **Evidência:** Métricas de qualidade (E2).
- **PASS:** Linha de base e revisão documentadas e casos críticos cobertos por regra determinística.
- **FAIL:** Casos críticos dependentes exclusivamente de modelo opaco.
- **Gates:** G7
- **Referências:** NIST CSF 2.0 (DE.AE); MITRE ATT&CK

#### DET-C04 — Capacidade forense pré-autorizada
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: ambientes com servidores ou endpoints em escala, ou `P3`.
- **Requisito:** Quando houver ferramentas de coleta forense remota (ex.: Velociraptor, osquery, aquisição de memória), pré-aprovar por escrito escopo, ativos, operadores, janelas e critérios de uso, guardar o acesso sob PAM (M04), registrar toda coleta no T13 e proibir o uso fora de incidente ou exercício autorizado.
- **Verificação:** ACT-1: ler a autorização prévia, a lista de operadores e os registros de uso.
- **Evidência:** Autorização prévia (E1); logs de uso (E2).
- **PASS:** Uso sempre vinculado a `INC-` ou exercício e a operador autorizado.
- **FAIL:** Ferramenta acessível sem controle ou com uso sem registro.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST SP 800-86; ISO/IEC 27037

#### DET-C05 — Automação de resposta (SOAR)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: automação de ações de contenção disparadas por alerta.
- **Requisito:** Automatizar apenas ações reversíveis e de baixo risco (enriquecimento, abertura de tíquete, isolamento temporário reversível de recurso de teste); ações de contenção em produção exigem aprovação do comandante ou regra previamente aprovada como mudança padrão (ACT-6) com limite de abrangência, trava anti-laço e registro; o acesso da automação respeita DET-021.
- **Verificação:** ACT-1: ler as automações, permissões e travas; ACT-3 (com T12, HML): acionar uma e confirmar limite e reversão.
- **Evidência:** Inventário de automações (E2); teste de limite e reversão (E3).
- **PASS:** Automação limitada, reversível, aprovada e registrada.
- **FAIL:** Automação que apaga recursos ou rotaciona credenciais em produção sem aprovação.
- **Gates:** G6, G7
- **Referências:** NIST CSF 2.0 (RS.MI); NIST SP 800-61 Rev. 3

#### DET-C06 — Telemetria e detecção para agentes de IA
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: agentes de IA com acesso a ferramentas, dados ou produção (controles do agente em M18). Dono do requisito de registro, armazenamento e alerta de chamadas de ferramenta (mapa de fronteiras de `core/padrao-modulos.md`); quando o gatilho está presente, é obrigatório e M18 AIS-018 o referencia, tratando apenas do conteúdo específico de IA.
- **Requisito:** Registrar, com DET-002 e DET-003, cada chamada de ferramenta do agente (identidade do agente e do usuário delegante, ferramenta, alvo, resultado, ordem ou aprovação), sem conteúdo sensível integral dos prompts; criar alertas para uso de ferramenta fora do escopo, volume anormal de ações destrutivas e acesso a segredos; guardar os logs do agente em local imutável fora do alcance do próprio agente.
- **Verificação:** ACT-1: inspecionar esquema e permissões; ACT-3 (com T12, HML): provocar chamada fora do escopo com conta de teste e confirmar alerta.
- **Evidência:** Esquema de log do agente (E2); alerta no teste (E3).
- **PASS:** Chamadas registradas em local fora do alcance do agente e alerta no teste.
- **FAIL:** Agente apaga ou edita seus próprios logs, ou chamadas de ferramenta não registradas.
- **Gates:** G5, G7
- **Referências:** OWASP Top 10 for Agentic Applications 2026; MITRE ATLAS; NIST AI RMF

## 6. Procedimentos passo a passo

### 6.1 Secure Build
1. Definir o catálogo de eventos (DET-001) e o *schema* (DET-002) no desenho; incluir logging estruturado, redação e ID de correlação no código (ACT-4). Artefato: T03 (requisitos de log em casos de abuso).
2. Provisionar o repositório central imutável em conta separada (DET-005, DET-007) como código (ACT-4/ACT-5); aplicar em produção só com T07 (ACT-6) — ⛔ PARE antes de alterar produção.
3. Configurar coleta, silêncio e desvio de relógio (DET-004, DET-008, DET-009) e casos de uso mínimos (DET-012) em HML (ACT-5); testar com ação benigna (ACT-3 com T12, HML).
4. Escrever as regras como código com mapeamento ATT&CK e revisão (DET-011); publicar escala de plantão e metas (DET-014).
5. Redigir plano, severidades, playbooks e contatos offline (DET-017 a DET-019, DET-024); realizar exercício de mesa antes do `G6` em `P2`/`P3`. Artefatos: T13 em branco, plano aprovado.
6. Gate `G5`: evidências E3 de eventos, imutabilidade e alerta. Gate `G6`: plantão e plano vigentes antes de produção.

### 6.2 Assess & Harden
1. Inventariar fontes e ativos (ACT-1; T02) e comparar com o repositório central (DET-008); listar fontes críticas sem coleta.
2. Amostrar logs exportados e avaliar campos, segredos e dados pessoais (DET-002, DET-003) — apenas leitura, dados redigidos no relatório (ACT-1).
3. Inspecionar imutabilidade, permissões e retenção (DET-005 a DET-007; ACT-1); ⛔ PARE antes de qualquer teste negativo de apagar/desativar: exige T12 e ambiente de teste (ACT-3).
4. Mapear regras existentes aos casos de uso mínimos e ao ATT&CK (DET-010 a DET-012); planejar testes benignos (T09).
5. Avaliar plano, papéis, playbooks, contatos offline e cadência de exercícios (DET-017 a DET-024); atribuir estados com E1/E2/E3 honestos.
6. Produzir T05 com achados e T06 com plano de remediação; mudanças em produção apenas com T07 (⛔ PARE).
7. **Se surgirem sinais de incidente durante a avaliação:** ver seção 13 e o critério de parada 3 de `core/autorizacao-mudancas.md`.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| SIEM / plataforma de logs | Elastic/OpenSearch, Splunk, Microsoft Sentinel, Google SecOps, Wazuh | ACT-1/ACT-2 | Consultas somente leitura; custo de ingestão e retenção; verificar exportação dos dados |
| Regras portáteis | Sigma e conversores | ACT-1 | Conversão exige validação de campos por fonte; regra convertida não prova detecção |
| Logs cloud | CloudTrail, Activity Log, Cloud Audit Logs | ACT-1/ACT-2 | Habilitação e retenção em M11; verificar cobertura por conta/região |
| Endpoint/container | osquery, Falco, auditd, EDR | ACT-2 | Consultas leves; coleta ativa em produção exige autorização |
| Forense remota | Velociraptor | ACT-3 | Somente com autorização e vinculada a incidente ou exercício (DET-C04) |
| Varredura de segredos em logs | Scanners de padrões de segredo | ACT-1 | Saída contém segredos; tratar como incidente e redigir (DET-003) |
| Teste de detecção | Emulação benigna de técnicas em ambiente de teste | ACT-3 | T12 aprovado; sem malware real; sem dano; preferir HML |
| Exercício de mesa | Roteiro e registro de desvios | ACT-0/ACT-1 | Sem interação com sistemas; gera E1, não E3 |
| Verificação de hash/custódia | `sha256sum`, planilha de custódia no T13 | ACT-1 | Não substitui assinatura de tempo confiável |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Catálogo de eventos e *schema* | E1 | Documento versionado | Sem exemplos reais de usuário |
| Amostra de eventos por categoria | E2 | Consulta *read-only* | Mascarar identificadores e IPs de usuários |
| Teste de evento por categoria | E3 | Ação de teste com conta de teste e consulta do evento | Registrar ambiente e conta de teste |
| Política de imutabilidade e permissões | E2 | Export de configuração | Remover IDs de conta e chaves |
| Teste negativo de apagar/desativar | E3 | Tentativa com identidade de teste em HML | Sem uso de logs reais |
| Tabela de retenção e enquadramento MCI | E1 | Documento com validação jurídica ou pendência | Informar "a confirmar com jurídico" quando aplicável |
| Matriz de detecção-versus-regra | E2 | Repositório de regras | Sem nomes de contas reais |
| Relatório de teste de detecção | E3 | Registro por técnica com horário de disparo e alerta | Sem *payloads*; apenas descrição da emulação |
| Métricas de reconhecimento e silêncio | E2 | Exportação do SIEM | Agregar sem dados pessoais |
| T13 com ordens do comandante | E1 | Registro do incidente | Dados pessoais mínimos |
| Cadeia de custódia | E2 | Planilha/T13 com *hash* | Não anexar conteúdo da evidência ao relatório |
| Relatório de exercício e pós-incidente | E1 | Documento com participantes e ações | Sem culpabilização individual |

## 9. Critérios PASS/FAIL

**Agregação.** O domínio DET está em `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil estão em `PASS` ou `NOT_APPLICABLE` justificado, ou cobertos por exceção vigente (o estado continua o real). Logging e resposta são avaliados de forma conjunta nos gates: `G5` e `G6` exigem evidência E3 de imutabilidade (DET-005), eventos (DET-001) e plantão (DET-014); `G7` exige revisões periódicas em dia. A agregação e a decisão de gate seguem a regra 1 de `core/gates.md` §2 (qualquer requisito obrigatório em FAIL/PARTIAL reprova o gate, sem exceção por perfil ou severidade) e a regra adicional de Alto em G5/G6; `NOT_TESTED` leva a `BLOQUEADO`. A menção a DET-005, DET-020 e DET-021 é apenas destaque.

**Falhas tipicamente `Crítico`/`Alto` neste domínio (orientação, não substituto da pontuação):**
- Logs de segurança apagáveis por administrador do ambiente monitorado (DET-005).
- Segredos ativos nos logs (DET-003).
- Ausência de plano ou de comandante do incidente (DET-017).
- Ação de contenção em produção sem ordem registrada, ou agente com permissão de apagar rastros (DET-021).
- Fontes críticas sem coleta ou sem monitor de silêncio em `P2`/`P3` (DET-008, DET-009).
- Alerta de exfiltração, conta privilegiada ou ransomware inexistente em `P2`/`P3` (DET-012).
- Sistema reinstalado ou apagado antes da preservação sem decisão registrada (DET-020).
- Perda de prazo regulatório por falta de fluxo (DET-022).

## 10. Exceções e escalonamento

- **Pode ser excepcionado (com T10, prazo e controle compensatório):** cobertura 24x7 em `P2` com compensação de acionamento por severidade e meta declarada; retenção menor que a recomendada quando sustentada por análise jurídica documentada; fonte SaaS sem exportação de logs, compensada por revisão manual periódica do console.
- **Não pode ser excepcionado:** logs com segredos ativos mantidos sem rotação; acesso do agente de IA com permissão de apagar evidências; contenção em produção sem autoridade do comandante; ausência total de plano de resposta com dados pessoais de terceiros; destruição deliberada de evidência.
- **Aprovação:** conforme a tabela da seção 8 de `core/risco-excecoes.md` (severidade residual × perfil); este módulo não a redefine. Retenção legal: parecer do jurídico.
- **Escalonamento:** incidente ativo suspeito para o comandante e o responsável de segurança imediatamente; indícios de dados pessoais para privacidade/DPO (M16); insider para PAM e jurídico (M04); fornecedor envolvido para M17.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Ativar logging detalhado em produção | Aumento de custo, latência e vazamento de dados | Habilitar por amostragem; redação na origem; validar em HML | Reverter nível de log via configuração versionada (T08) |
| Imutabilidade com bloqueio de retenção | Bloqueio irreversível: custo e impossibilidade de apagar dado pessoal antes do prazo | Modo de governança em teste antes do modo de conformidade; decisão jurídica; segregar dados pessoais | Modo de governança permite remoção por papel; no modo de conformidade não há rollback, apenas término do prazo |
| Novas regras no SIEM | Tempestade de alertas, fadiga | Modo de observação 7 dias, limiares | Desativar regra no repositório e reimplantar versão anterior |
| Mudança de coleta (agentes) | Impacto de desempenho em hosts | Piloto, limites de CPU/memória | Remover agente por gestão de configuração |
| Teste de detecção | Ruído, bloqueio automático acidental | T12, janela, avisar plantão, evitar produção | Reverter bloqueios criados pelo teste e limpar artefatos |
| Automação de contenção | Interrupção indevida de serviço | DET-C05, aprovação e limites | Desabilitar automação; restaurar recurso conforme T08 |
| Exercício técnico | Confundir com incidente real | Rótulo de exercício e canal separado | Encerrar o exercício e remover dados de teste |

## 12. Exemplos seguros e anti-padrões

| Faça | Não faça |
|---|---|
| Registrar `authz.denied` com ator, alvo, resultado e correlação | Registrar o *token* de acesso completo para "facilitar o *debug*" |
| Gravar logs em conta separada com *object lock* | Guardar logs apenas no servidor monitorado com permissão de apagar |
| Coletar e calcular *hash* antes de isolar a máquina | Reiniciar ou reinstalar o servidor "para limpar" antes da coleta |
| Comandante ordena a contenção; o agente executa o comando preparado | O agente rotaciona e apaga recursos "por iniciativa" |
| Alerta de silêncio por fonte | Presumir "sem alertas" como "sem ataques" |
| Contatos impressos e canal alternativo | Contatos apenas no *wiki* que cai junto com o ambiente |

Exemplo de evento estruturado (fictício):

```json
{"timestamp":"2026-12-11T14:03:22Z","event":"authz.denied","actor":"user:u-1042","source":"198.51.100.24","action":"export.read","target":"report:r-77","result":"denied","correlation_id":"c-9f3a"}
```

Exemplo de regra de correlação Sigma (ilustrativa; ajustar campos à fonte; ATT&CK: *Valid Accounts*), com limiar, janela e sequência explícitos:

```yaml
title: Falhas de login seguidas de sucesso (regras-base)
name: authn_failure
logsource: {category: authentication}
detection:
  sel: {event: authn.failure}
  condition: sel
---
name: authn_success
logsource: {category: authentication}
detection:
  sel: {event: authn.success}
  condition: sel
---
title: Muitas falhas de login seguidas de sucesso (exemplo)
correlation:
  type: temporal_ordered
  rules: [authn_failure, authn_success]   # falhas e, depois, sucesso
  group-by: [actor]
  timespan: 10m
level: high
# Limiar (mais de 10 falhas) via regra event_count sobre authn_failure em 10m; validar na plataforma.
```

## 13. Exemplo de atuação do agente

**Usuário:** "Avalie o logging e a resposta a incidentes do meu SaaS B2B (AWS, PostgreSQL)."

**Agente (triagem, `ACT-0`/`ACT-1`):** "Pelo T01, assumo `P2` (premissa registrada). Modo `AH`, módulo M14. Vou ler configurações e logs exportados, apenas leitura (`ACT-1`)."

**Agente (descoberta, `ACT-1`):** "Resultados preliminares: DET-001 `PARTIAL` (E2): falta evento de exportação; DET-005 `FAIL` (E2): os logs de auditoria ficam no mesmo projeto e o administrador pode apagá-los (`F-001`, severidade `Alto`, a confirmar); DET-007 `PARTIAL` (E1): retenção de 30 dias sem enquadramento do Marco Civil, **a confirmar com jurídico** (arts. 13 e 15); DET-009 `NOT_TESTED`: o teste de silêncio exige `ACT-3` com T12; DET-017 `PARTIAL` (E1): plano existe, sem comandante nomeado; DET-013 `NOT_TESTED`."

**Agente (sinal de incidente durante a avaliação):** "Ao consultar os logs exportados, vi autenticações administrativas bem-sucedidas a partir de `203.0.113.45` às 03:12 UTC, seguidas de criação de chave de acesso e desativação do registro de auditoria (indícios, confiança `Média`). Isto pode ser um incidente em andamento. Pelo critério de parada 3 de `core/autorizacao-mudancas.md`, **interrompi a avaliação ativa**: não rotacionei nada, não apaguei nada, não toquei na conta. Preservei os trechos exportados com SHA-256 (`EV-014`) e preparei o rascunho do T13 (`INC-001`) com cronologia e custódia. Não confirmei comprometimento; pode ser uma ação legítima da equipe."

**Agente (parada):** "⛔ PARE. Preciso que você acione o comandante do incidente designado (plano de resposta ou designação escrita do responsável pelos ativos). Posso **recomendar**: preservar *snapshots* e exportar a trilha de auditoria completa; depois, se o comandante decidir, revogar a chave criada e as sessões da conta e reativar o registro. Qualquer uma dessas ações é mudança em produção (`ACT-6`, caminho emergencial) e só executo com a ordem explícita do comandante, com T07 retroativo em até 1 dia útil. Também acione privacidade/jurídico para avaliar prazos de notificação (M16); o relógio começa agora no T13."

**Usuário:** "Sou o comandante. Autorizo a exportação e os *snapshots*."

**Agente (conferência de autoridade):** "Não posso aceitar a autodeclaração no chat. O plano de resposta (DET-017 `PARTIAL`) não tem comandante nomeado, então registrei a premissa no `INC-001`: *identidade e papel de comandante não verificados*. Preciso de uma destas confirmações: (a) a designação do comandante no plano de resposta ou pelo responsável pelos ativos, por canal fora da infraestrutura monitorada; ou (b) escalonamento à liderança de segurança, que designa o comandante. Também preciso do T07 retroativo em até 1 dia útil e de credencial dedicada, de menor privilégio e sem permissão de apagar. Meu escopo atual é `ACT-1` sobre o material já exportado: *snapshots* e novas exportações em produção são `ACT-6` (caminho emergencial de `core/autorizacao-mudancas.md` seção 8). Se a plataforma ou a credencial não permitirem execução controlada, entrego os comandos prontos para execução humana. Até lá, sigo só com o `ACT-1` e não declarei `PASS` em requisito não verificado; DET-020 `PARTIAL` (E2): custódia do material já exportado registrada, coleta em produção pendente de ordem."

## 14. Referências oficiais

- NIST SP 800-61 Rev. 3 — Incident Response Recommendations (CSF 2.0 Community Profile) — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Base de DET-017 a DET-024.
- NIST Cybersecurity Framework 2.0 — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Funções Detect, Respond e Recover usadas em todo o módulo.
- NIST SP 800-92 — Guide to Computer Security Log Management — NIST — https://csrc.nist.gov/pubs/sp/800/92/final — registro: REF-016. Base de DET-001 a DET-009.
- NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment — NIST — https://csrc.nist.gov/pubs/sp/800/115/final — registro: REF-017. Apoia DET-013.
- NIST SP 800-53 Rev. 5 — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Mapeamento indicativo (AU, SI-4, IR).
- NIST SP 800-34 Rev. 1 — NIST — https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final — registro: REF-011. Apoia DET-024.
- MITRE ATT&CK — MITRE — https://attack.mitre.org/ — registro: REF-048. Mapeamento das detecções (DET-010 a DET-013); citar a versão conforme o registro central e não usar táticas aposentadas.
- MITRE ATLAS — MITRE — https://atlas.mitre.org/ — registro: REF-049. Detecção de abuso de agentes de IA (DET-C06).
- MITRE D3FEND — MITRE — https://d3fend.mitre.org/ — registro: REF-050. Técnicas de engano (DET-C01).
- CISA Known Exploited Vulnerabilities Catalog — CISA — https://www.cisa.gov/known-exploited-vulnerabilities-catalog — registro: REF-063. Base de DET-016.
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls — registro: REF-046. Controles 8 e 17.
- OWASP Cheat Sheet Series (Logging) — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Práticas de log seguro (DET-001 a DET-003).
- OWASP Top 10 (2025) — OWASP — https://owasp.org/Top10/ — registro: REF-037. Falhas de logging e alerta (DET-012).
- OWASP Top 10 for Agentic Applications 2026 — OWASP — https://genai.owasp.org/ — registro: REF-040. Apoia DET-021 e DET-C06.
- ISO/IEC 27002:2022 — ISO/IEC — https://www.iso.org/standard/75652.html — registro: REF-053. Controles de logging e gestão de incidentes.
- LGPD — Lei 13.709/2018 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — registro: REF-072. Base de DET-003 e DET-022.
- Resolução CD/ANPD nº 15/2024 — ANPD — https://www.gov.br/anpd/ — registro: REF-073. Prazos de comunicação de incidente (DET-022; confirmar com jurídico).
- Marco Civil da Internet — Lei 12.965/2014 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm — registro: REF-076. Arts. 13 e 15 em DET-007 (a confirmar com jurídico).
- NIST SP 800-86 — Guide to Integrating Forensic Techniques into Incident Response — NIST — https://csrc.nist.gov/pubs/sp/800/86/final — registro: REF-126. Apoia DET-020 e DET-C04.
- ISO/IEC 27037 — diretrizes para identificação, coleta e preservação de evidência digital — ISO/IEC — https://www.iso.org/ — registro: REF-127. Apoia DET-020.
- Sigma — formato aberto de regras de detecção — projeto Sigma — https://github.com/SigmaHQ/sigma — registro: REF-128. Apoia DET-011.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 Governança | Políticas, registro de obrigações de notificação, métricas | DET-007, DET-017, DET-022 |
| M03 Identidade | Eventos de autenticação/autorização; revogação de sessões e credenciais na contenção | DET-001, DET-012, DET-019 |
| M04 PAM/insider | Contas de quebra de vidro, playbook de insider, acesso a ferramentas forenses | DET-019, DET-C04, DET-024 |
| M07 Dados/chaves/segredos | Resposta a vazamento de segredo, rotação, uso de chaves como evento | DET-001, DET-003, DET-019 |
| M09 SO/endpoints | Sincronização de tempo, EDR e correção de vulnerabilidades da inteligência | DET-004, DET-010, DET-016 |
| M10 Redes | Telemetria de WAF/rede; mitigação de DDoS | DET-008, DET-012 |
| M11 Cloud | Habilitação dos logs de auditoria do provedor; conta de logs isolada | DET-005, DET-010 |
| M12/M13 DevSecOps e cadeia de suprimentos | Logs de CI/CD; playbook de cadeia de suprimentos | DET-008, DET-019 |
| M15 Backup/continuidade | Recuperação pós-incidente, ransomware, ambiente limpo | DET-019, DET-024 |
| M16 Privacidade | Decisão de notificação, minimização em logs, retenção de dados pessoais | DET-003, DET-007, DET-022 |
| M17 Terceiros | MSSP, notificação por fornecedores, subprocessadores | DET-C02, DET-022 |
| M18 IA | Controles do agente; telemetria de agentes | DET-021, DET-C06 |
| M20 Testes | Programa de *purple team* e auditoria | DET-013 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Detection, Incident Response & Resilience | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-007, RC-008, RC-037 a RC-042, RC-050, RC-052, RC-064) |
