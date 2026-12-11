# M17 — Segurança de terceiros e fornecedores

| Campo | Valor |
|---|---|
| ID | M17 |
| Código de requisitos | TPR |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Enterprise & Insider Risk |
| Autor | Subagente Enterprise & Insider Risk — Terceiros e Física (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Inventário e classificação de fornecedores, due diligence proporcional, cláusulas contratuais, acesso de fornecedores, aplicações conectadas (OAuth), postura de SaaS, monitoramento contínuo, concentração e plano de saída, offboarding e coordenação de incidentes com fornecedores |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md); módulos M01, M03, M04, M11, M13, M14, M15, M16, M18 |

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

**Objetivo.** Tornar visível e proporcional o risco que a organização herda de quem fornece software, infraestrutura, serviços gerenciados e processamento de dados. Fornecedor é uma extensão da superfície de ataque: o que ele acessa, guarda ou opera passa a fazer parte do risco do escopo. O módulo exige saber quem são os fornecedores, o que cada um pode causar, o que foi contratado em segurança, como o acesso é limitado e como sair da relação sem perda de dados.

**Cobre:**
- Inventário de fornecedores e classificação por criticidade (acesso a dados, acesso a sistemas, dependência operacional).
- *Due diligence* proporcional: questionários padrão (SIG, CAIQ), relatórios SOC 2 Tipo II e certificados ISO/IEC 27001 com verificação de escopo e período, resumos de *pentest*.
- Cláusulas contratuais de segurança (requisitos, notificação de incidentes, direito de auditoria, subprocessadores, localização de dados, devolução e exclusão na saída).
- Acesso de fornecedores (contas nominais, MFA, tempo limitado, monitoramento), governança de aplicações conectadas e consentimento OAuth de terceiros, postura de SaaS.
- Monitoramento contínuo, quartas partes, risco de concentração, plano de saída e *offboarding* do fornecedor.
- Fornecedores de software (SBOM, vulnerabilidades), garantia de provedores cloud (responsabilidade compartilhada) e coordenação de incidentes com fornecedores.

**Não cobre (módulo dono):**
- Base legal, RIPD, transferências internacionais e conteúdo jurídico do acordo de tratamento de dados: M16 (aqui só a exigência de que o acordo exista e esteja alinhado).
- Contas privilegiadas, PAM, JIT e gravação de sessão (mecanismo): M04. Ciclo de vida de identidades e MFA em geral: M03.
- SBOM, SCA, proveniência e verificação de artefatos: M13. Configuração de cloud, CSPM e IAM de cloud: M11.
- Resposta a incidentes e infraestrutura de *logs*: M14. Continuidade, RPO/RTO e testes de recuperação: M15.
- Fornecedores de modelos e agentes de IA (cadeia de suprimentos de modelos): M18. Segurança física de colocation e instalações: M19.
- Testes de segurança do próprio escopo: M20. Política geral e papéis: M01.

**Sistemas abrangidos:** qualquer relação com terceiros: SaaS, PaaS/IaaS, MSP/MSSP, consultorias, desenvolvedores contratados, processadores de pagamento, provedores de e-mail/CDN/DNS, bibliotecas e componentes comerciais, parceiros de integração e aplicações conectadas ao IdP ou à suíte de escritório.

**Aviso de limite.** Esta FORTRESS não oferece parecer jurídico. Cláusulas, prazos regulatórios e responsabilidades contratuais dependem de jurisdição e de advogado. O agente identifica lacunas e redige requisitos; a decisão contratual é humana. Relatórios e questionários de terceiros são evidência documental (`E1`) sobre o fornecedor e nunca provam o estado dos controles do escopo próprio.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Comprometimento via cadeia de suprimentos de serviços (ATT&CK: Trusted Relationship, Supply Chain Compromise) | MSP com VPN permanente e conta compartilhada é invadido e o atacante entra no ambiente do cliente | Acesso amplo e persistente, difícil de atribuir | TPR-009, TPR-017, TPR-014 |
| Fornecedor desconhecido ou fora do inventário (*shadow IT*) | Equipe contrata SaaS de marketing e envia lista de clientes sem revisão | Vazamento e descumprimento de contrato ou lei | TPR-001, TPR-002, TPR-010 |
| Due diligence aceita atestação sem verificar escopo | Relatório SOC 2 cobre outro produto ou está vencido; exceções ignoradas | Falsa segurança sobre o serviço realmente usado | TPR-003, TPR-004, TPR-012 |
| Aplicação OAuth de terceiros com permissões excessivas (ATT&CK: Steal Application Access Token) | Aplicativo de produtividade com leitura total de e-mail e arquivos, consentido por um usuário | Exfiltração silenciosa de dados sem senha roubada | TPR-010, TPR-011 |
| Notificação tardia de incidente do fornecedor | Fornecedor sofre violação e avisa depois de semanas | Perda de prazo legal e de contenção | TPR-006, TPR-017 |
| Subprocessadores e quartas partes ocultos | Fornecedor repassa dados a subcontratado em outra jurisdição sem aviso | Perda de controle sobre localização e tratamento | TPR-007, TPR-005 |
| Concentração e saída impossível (*lock-in*) | Dependência de um único provedor cloud; falência ou suspensão sem plano de saída | Indisponibilidade prolongada, perda de dados | TPR-013, TPR-014 |
| Credenciais e acessos de fornecedor não revogados | Contrato encerrado; contas, chaves de API e túneis continuam ativos | Acesso não autorizado pós-contrato | TPR-014, TPR-009 |
| Componente de software de fornecedor vulnerável ou malicioso | Biblioteca comercial com falha crítica sem aviso nem SBOM | Exploração do produto do cliente | TPR-015 |
| Responsabilidade compartilhada mal compreendida | Equipe assume que o provedor cloud protege configurações que são do cliente | *Buckets* e identidades expostos | TPR-016 |
| Teste em ativo de terceiro sem autorização | Varredura de homologação alcança API do fornecedor e dispara bloqueio ou incidente | Dano a terceiro, violação contratual e legal | TPR-018 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo escopo que use pelo menos um fornecedor com acesso a dados, a sistemas ou de que dependa operacionalmente. Na prática, todo projeto usa provedor cloud, registro de domínio ou e-mail, portanto o módulo sempre se aplica em profundidade proporcional.

**`NOT_APPLICABLE` (exemplo de justificativa aceitável):** só para requisitos específicos. Ex.: TPR-015 é `NOT_APPLICABLE` se nenhum software ou componente comercial de fornecedor é distribuído ou executado no escopo, confirmado por inventário (T02). TPR-013 (plano de saída detalhado) é `NOT_APPLICABLE` em `P1` se nenhum fornecedor foi classificado como crítico e isso foi registrado. Nunca é aceitável declarar o módulo inteiro como não aplicável por "usamos só SaaS".

**Profundidade por perfil:**

| Perfil | Profundidade esperada |
|---|---|
| `P1` | Lista de fornecedores (planilha ou T02) com dono, dados, acesso e criticidade; uso de termos padrão do fornecedor lidos e registrados; MFA e contas nominais em todo acesso de fornecedor; revisão semestral de aplicações OAuth; plano mínimo de exportação de dados dos fornecedores críticos; revogação no encerramento. |
| `P2` | Tudo de `P1`, mais *due diligence* por camada de criticidade (CAIQ/SIG ou atestação SOC 2/ISO 27001 verificada), cláusulas de notificação de incidentes e subprocessadores, revisão anual de fornecedores críticos, monitoramento de renovação de atestações, plano de saída para os críticos e coordenação de incidentes testada em mesa. |
| `P3` | Tudo de `P2`, mais direito de auditoria exercido ou aceito formalmente, revisão contínua de quartas partes, análise de concentração com cenário de saída testado, acesso de fornecedor com gravação e aprovação *just-in-time*, registro de terceiros ICT quando DORA se aplicar e SBOM exigido de fornecedores de software crítico. |

Sem informação suficiente: assumir `P2` e registrar a premissa (ver [padrao-modulos.md](../core/padrao-modulos.md)).

## 4. Requisitos obrigatórios

#### TPR-001 — Inventário de fornecedores com dono e finalidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo escopo que use fornecedores de software, infraestrutura, serviços ou processamento de dados.
- **Requisito:** Manter inventário de fornecedores (T02, ou planilha com os mesmos campos) contendo, por fornecedor: nome legal, serviço, dono interno nomeado, categorias de dados tratadas, sistemas acessados, localização de processamento, data de contratação e data de renovação. Reconciliar o inventário com ao menos duas fontes independentes (faturas/contas a pagar e lista de aplicações conectadas do IdP ou DNS/e-mail) a cada 6 meses (P1) ou 3 meses (P2/P3). Cada fornecedor encontrado nas fontes e ausente do inventário abre registro de *shadow IT*.
- **Verificação:** ACT-1: ler o inventário e as fontes exportadas (contas a pagar, consentimentos OAuth, registros DNS de verificação de domínio); comparar e listar divergências.
- **Evidência:** Inventário com data da última reconciliação (E1); relatório de divergências redigido (E1). Reconciliação entre fontes técnicas é E2.
- **PASS:** Inventário existe, todos os campos obrigatórios preenchidos para os fornecedores críticos e altos, reconciliação dentro do prazo do perfil e divergências tratadas ou registradas.
- **FAIL:** Inventário ausente, sem dono, ou fornecedor ativo com acesso a dados fora do inventário. PARTIAL quando o inventário existe mas há campos obrigatórios vazios ou reconciliação vencida.
- **Gates:** G0, G1, G7
- **Referências:** NIST CSF 2.0 (GV.SC); CIS Controls v8.1 (15); ISO/IEC 27002:2022 (5.19, 5.21)

#### TPR-002 — Classificação de criticidade do fornecedor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo fornecedor do inventário.
- **Requisito:** Classificar cada fornecedor em Crítico, Alto, Médio ou Baixo com critérios escritos que combinem três eixos: (a) sensibilidade e volume dos dados acessados, (b) nível de acesso a sistemas e identidades do escopo, (c) dependência operacional (tempo máximo tolerável de indisponibilidade e existência de substituto). A classe é a do eixo mais alto (regra do máximo). Os rótulos Crítico/Alto/Médio/Baixo designam a **classe do fornecedor** e não se confundem com a **severidade** de achados e exceções, que segue sempre o core (`core/risco-excecoes.md`); nas seções 9 e 10, "classe" refere-se ao fornecedor e "severidade" ao risco residual. Registrar a classificação com data e responsável, e reclassificar quando o escopo do serviço mudar.
- **Verificação:** ACT-1: ler os critérios e aplicar a regra do máximo a uma amostra de 5 fornecedores (ou todos, se houver menos); comparar com a classe registrada.
- **Evidência:** Documento de critérios (E1); tabela de classificação com data e responsável (E1).
- **PASS:** Critérios escritos, todos os fornecedores classificados e a amostra reproduz a classe registrada.
- **FAIL:** Fornecedor sem classe, critério ausente, ou classe da amostra inferior à resultante da regra do máximo. PARTIAL quando a classificação existe mas está sem data ou responsável.
- **Gates:** G0, G1, G7
- **Referências:** NIST SP 800-161 Rev. 1 (criticidade); ISO/IEC 27002:2022 (5.19); NIST CSF 2.0 (GV.SC)

#### TPR-003 — Due diligence proporcional à criticidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Antes de contratar ou renovar fornecedor com acesso a dados ou sistemas, e na migração de classe.
- **Requisito:** Executar *due diligence* conforme a classe, antes da contratação (ou da renovação, para fornecedores existentes): Baixo: leitura dos termos de segurança e privacidade públicos; Médio: questionário curto ou página de confiança do fornecedor revisada; Alto e Crítico: questionário padrão (CAIQ do CSA STAR, SIG ou equivalente) respondido pelo fornecedor e atestação independente (TPR-004). Registrar as respostas negativas e parciais como achados (`F-`) com decisão: aceitar com risco (T04), exigir correção com prazo ou recusar o fornecedor. Contratar fornecedor Crítico sem *due diligence* concluída exige exceção formal (T10).
- **Verificação:** ACT-1: para cada fornecedor Alto ou Crítico, ler o questionário e a decisão registrada; verificar que respostas negativas têm tratamento.
- **Evidência:** Questionário respondido e datado (E1); registro de decisão por resposta negativa (E1).
- **PASS:** Todo fornecedor Alto e Crítico tem questionário e atestação revisados antes do início ou da última renovação, com decisão registrada para cada resposta negativa.
- **FAIL:** Fornecedor Alto ou Crítico em uso sem *due diligence*, ou respostas negativas sem decisão. PARTIAL quando há questionário mas sem revisão por pessoa responsável ou sem tratamento das lacunas.
- **Gates:** G0, G1, G7
- **Referências:** NIST SP 800-161 Rev. 1 (due diligence); CSA CCM/CAIQ; ISO/IEC 27002:2022 (5.21)

#### TPR-004 — Verificação de atestações independentes (escopo, período e exceções)
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Fornecedores Alto e Crítico que apresentem SOC 2 Tipo II, ISO/IEC 27001, CSA STAR ou relatório equivalente como parte da *due diligence*.
- **Requisito:** Ao receber atestação, verificar e registrar: (a) emissor e acreditação do certificador ou firma de auditoria; (b) se o escopo cobre o produto, a região e o ambiente efetivamente contratados (certificado ISO: ler a Declaração de Aplicabilidade ou o escopo do certificado); (c) período de observação do SOC 2 Tipo II e data de emissão: rejeitar como vigente relatório com período de observação terminado há mais de 12 meses, exigindo relatório novo; carta de ponte (*bridge letter*) só cobre lacuna curta definida em política (sugestão: até 3 meses) entre o fim do período e a data atual; (d) exceções e opiniões qualificadas; (e) critérios de serviço confiáveis cobertos; (f) controles complementares do usuário (CUEC) e o dono interno de cada um; (g) organizações subcontratadas excluídas do relatório (método *carve-out*) e os controles complementares delas, relevantes para quartas partes. Tratar a atestação como `E1` sobre o fornecedor; nunca como evidência dos controles do escopo próprio.
- **Verificação:** ACT-1: ler o relatório ou certificado (sob acordo de confidencialidade) e preencher a lista de verificação (a)–(g); comparar o escopo ao serviço do inventário.
- **Evidência:** Lista de verificação preenchida com data e revisor (E1); registro dos CUEC com dono (E1). Sem sinal de acesso ao relatório: `E0` e estado `NOT_TESTED`.
- **PASS:** Itens (a)–(g) registrados, escopo cobre o serviço contratado, período dentro de 12 meses (ou carta de ponte válida) e exceções tratadas por decisão.
- **FAIL:** Escopo não cobre o serviço, relatório vencido sem ponte, exceções relevantes sem tratamento, ou CUEC sem dono. PARTIAL quando alguns itens da lista não foram verificados. BLOCKED quando o fornecedor recusa mostrar o relatório (registrar e acionar TPR-003).
- **Gates:** G1, G7
- **Referências:** AICPA SOC 2 (critérios de serviço confiáveis); ISO/IEC 27001:2022 (escopo e Declaração de Aplicabilidade); CSA STAR; NIST SP 800-161 Rev. 1

#### TPR-005 — Cláusulas contratuais mínimas de segurança
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo contrato ou termo de serviço com fornecedor Médio, Alto ou Crítico.
- **Requisito:** Verificar que o contrato ou os termos aceitos contêm, no mínimo: requisitos de segurança nomeados (controles ou padrão atestado), obrigação de notificar incidentes (TPR-006), regras de subprocessadores e localização de dados (TPR-007), obrigação de confidencialidade, devolução e exclusão de dados na saída com certificado (TPR-014), direito de auditoria ou de receber atestações (TPR-008) e limites de responsabilidade registrados. Para fornecedor que trate dados pessoais, exigir acordo de tratamento de dados alinhado ao M16. Registrar cláusula ausente como lacuna (`F-`) e encaminhar a decisão de aceitar, negociar ou recusar ao jurídico e ao dono do contrato; o agente não decide termos contratuais.
- **Verificação:** ACT-1: ler o contrato ou termos (redigidos) e marcar presença das cláusulas listadas por fornecedor Alto e Crítico.
- **Evidência:** Matriz cláusula x fornecedor com trecho citado e data (E1).
- **PASS:** Todas as cláusulas mínimas presentes para os fornecedores Alto e Crítico, ou lacuna aceita por decisão registrada pela autoridade contratual.
- **FAIL:** Cláusula obrigatória ausente sem decisão registrada, ou fornecedor tratando dados pessoais sem acordo de tratamento. PARTIAL quando a cláusula existe mas sem prazo ou critério mensurável.
- **Gates:** G0, G1
- **Referências:** ISO/IEC 27002:2022 (5.20); NIST SP 800-161 Rev. 1; LGPD (art. 39); GDPR (art. 28)

#### TPR-006 — Notificação de incidentes pelo fornecedor com prazo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Fornecedores Médio, Alto e Crítico.
- **Requisito:** Exigir contratualmente notificação de incidente de segurança que afete dados ou serviços do escopo, com prazo máximo e canal definidos: até 72 horas após o fornecedor tomar conhecimento (P1), até 24 horas para fornecedor Crítico em `P2`/`P3`, ou prazo menor quando a obrigação regulatória do cliente exigir. Registrar o contato de segurança do fornecedor e o contato interno 24x7 em lista que conste do plano de resposta (M14). Quando o fornecedor recusar prazo numérico, registrar a lacuna como risco (T04) com o prazo regulatório do cliente comparado.
- **Verificação:** ACT-1: ler a cláusula, o contato registrado e o plano de resposta; confirmar que o canal e o contato existem e foram testados por mensagem de teste (sem dados reais) em fornecedor Crítico.
- **Evidência:** Cláusula com prazo (E1); contatos no plano de resposta (E1); registro da mensagem de teste e da resposta (E2).
- **PASS:** Prazo numérico e canal contratados, contatos registrados e testados para fornecedores Críticos.
- **FAIL:** Ausência de obrigação de notificar, prazo indefinido ("sem demora injustificada" sem número) em fornecedor Crítico sem decisão de risco, ou contato inexistente. PARTIAL quando o prazo existe mas o canal nunca foi testado.
- **Gates:** G0, G1, G7
- **Referências:** NIST SP 800-61 Rev. 3; LGPD (art. 48); ANPD Resolução CD/ANPD nº 15/2024; NIS2 (art. 21, cadeia de suprimentos)

#### TPR-007 — Subprocessadores, quartas partes e localização de dados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Fornecedores Alto e Crítico que tratem dados do escopo ou operem partes do serviço por meio de subcontratados.
- **Requisito:** Obter e manter a lista de subprocessadores (quartas partes) com função, localização e categoria de dados; exigir aviso prévio de novos subprocessadores (mínimo 30 dias) com direito de objeção ou de rescisão; registrar as regiões de armazenamento e processamento e confirmar que correspondem às exigências do escopo (M16, transferências internacionais). Identificar quartas partes críticas (as de que depende a continuidade do serviço) e incluí-las no monitoramento (TPR-012).
- **Verificação:** ACT-1: ler a lista de subprocessadores e a cláusula de aviso; comparar as regiões declaradas às configurações do tenant (ACT-2, somente consultas *read-only* na conta própria).
- **Evidência:** Lista de subprocessadores datada (E1); configuração de região do tenant (E2).
- **PASS:** Lista vigente (revisada nos últimos 12 meses), cláusula de aviso e objeção presente, e regiões do tenant coerentes com a exigência.
- **FAIL:** Lista ausente, dados em região não autorizada, ou aviso de novos subprocessadores não contratado. PARTIAL quando a lista existe mas sem localização ou sem revisão recente.
- **Gates:** G1, G7
- **Referências:** LGPD (arts. 33 a 36); GDPR (art. 28, subprocessadores); NIST SP 800-161 Rev. 1; ANPD Resolução CD/ANPD nº 19/2024

#### TPR-008 — Direito de auditoria ou de avaliação independente
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Fornecedores Alto e Crítico.
- **Requisito:** Garantir contratualmente ao menos um dos mecanismos: (a) direito de auditoria ou de avaliação no local ou remota, com aviso razoável; (b) entrega anual de atestação independente com escopo adequado (TPR-004) e carta de ponte; (c) acesso a resultados de *pentest* independentes ou a resumos executivos com achados críticos e correções. Para `P3`, exigir (a) ou (b)+(c) e registrar quando o direito foi exercido. Auditoria do fornecedor ocorre somente com autorização dele e dentro de escopo acordado; nunca testar ativos do fornecedor por conta própria (TPR-018).
- **Verificação:** ACT-1: ler a cláusula e verificar que a última atestação ou resumo de *pentest* foi recebido dentro de 12 meses.
- **Evidência:** Cláusula (E1); atestação ou resumo de *pentest* recebido com data (E1).
- **PASS:** Mecanismo contratado e o insumo mais recente recebido há no máximo 12 meses para fornecedor Alto e Crítico.
- **FAIL:** Nenhum mecanismo contratado, ou insumo vencido sem plano. PARTIAL quando o mecanismo existe mas nunca foi exercido ou recebido.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (5.22); NIST SP 800-161 Rev. 1; CSA STAR

#### TPR-009 — Acesso de fornecedores: nominal, com MFA, temporário e monitorado
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo fornecedor com conta, túnel, chave de API, acesso remoto ou integração com sistemas do escopo, incluindo MSP, MSSP, suporte e consultores.
- **Requisito:** Conceder acesso de fornecedor apenas com: (a) conta nominal por pessoa do fornecedor, nunca credencial compartilhada; (b) MFA (resistente a *phishing* para acesso privilegiado em `P2`/`P3`, ver M03); (c) privilégio mínimo e prazo máximo de validade (90 dias para contas contínuas com revisão trimestral; sessões de suporte *just-in-time* com fim definido, ver M04); (d) origem restrita (VPN/ZTNA com política por fornecedor, ver M10) e registro de atividade enviado ao M14; (e) dono interno que aprova e revisa; (f) em papéis assumidos entre contas ou tenants por fornecedor (SaaS de monitoramento, MSP), condição de confiança que impeça o *confused deputy* (ex.: `ExternalId` único por cliente na nuvem; ver M11 CLD-005). Registrar chaves de API e contas de serviço entregues a fornecedor como identidades não humanas com dono e rotação. Rever todos os acessos de fornecedor com a periodicidade do perfil (semestral em P1, trimestral em P2/P3).
- **Verificação:** ACT-1: exportar contas de fornecedor do IdP, VPN, nuvem e sistemas; verificar nominalidade, MFA, prazo e dono. ACT-3 (com T12, em homologação): tentar autenticar uma conta de teste de fornecedor sem MFA e confirmar a recusa.
- **Evidência:** Exportação redigida das contas e das políticas (E2); registro do teste negativo de MFA (E3) em `P2`/`P3`.
- **PASS:** Nenhuma conta compartilhada ou sem dono; todas com MFA, prazo e privilégio justificado; última revisão dentro do prazo; teste negativo recusado.
- **FAIL:** Conta compartilhada, conta sem MFA, acesso sem prazo ou sem dono, ou acesso de fornecedor sem registro de atividade. PARTIAL quando falta apenas a revisão periódica ou o monitoramento de uma parte dos acessos.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-2, AC-6, SR-3); CIS Controls v8.1 (5, 6); ISO/IEC 27002:2022 (5.19, 8.2)

#### TPR-010 — Governança de aplicações conectadas e consentimento OAuth de terceiros
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Escopos com IdP, suíte de escritório, plataforma de código ou outro SaaS que permita a usuários autorizarem aplicações de terceiros.
- **Requisito:** Configurar o IdP e as plataformas principais para que o consentimento de usuário comum seja restrito a aplicações verificadas e a permissões de baixo risco, com fluxo de aprovação administrativa para as demais (consentimento de administrador apenas após revisão). Manter inventário de aplicações conectadas (nome, publicador, permissões/*scopes*, usuários, dono, data de aprovação) e revisar a cada 6 meses (P1) ou 3 meses (P2/P3), revogando as sem uso por 90 dias, sem dono ou com *scopes* amplos sem justificativa (leitura total de e-mail, arquivos ou repositórios; acesso offline persistente). Em caso de aplicação suspeita, revogar o consentimento e os *tokens* e acionar M14.
- **Verificação:** ACT-2: consultas *read-only* às configurações de consentimento do IdP e à lista de aplicações com *scopes* (autorizado pelo proprietário do tenant); ACT-1: comparar com o inventário. ACT-3 (T12, em `P2`/`P3`, tenant de homologação ou conta de teste): com usuário comum de teste, tentar consentir a aplicativo de escopo amplo e confirmar a recusa.
- **Evidência:** Exportação das configurações de consentimento e da lista de aplicações, redigida (E2); registro da última revisão com revogações (E1); registro do teste negativo de consentimento (E3) em `P2`/`P3`.
- **PASS:** Consentimento de usuário restrito, inventário reconciliado com a lista técnica, revisão dentro do prazo, aplicações sem dono ou excessivas revogadas ou justificadas e, em `P2`/`P3`, consentimento de usuário comum a aplicativo de escopo amplo recusado (E3).
- **FAIL:** Consentimento aberto a qualquer aplicação com *scopes* amplos, ou aplicação com permissões críticas sem dono. PARTIAL quando a restrição existe mas o inventário não foi revisado no prazo.
- **Gates:** G1, G7
- **Referências:** OWASP Non-Human Identities Top 10 2025; IETF RFC 9700 (OAuth 2.0 Security BCP); NIST SP 800-53 Rev. 5 (CM-7, AC-6)

#### TPR-011 — Postura mínima de SaaS: SSO, MFA e exportação de logs
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo SaaS classificado Médio, Alto ou Crítico que armazene dados do escopo ou autentique usuários da organização.
- **Requisito:** Para cada SaaS elegível, registrar e verificar: (a) autenticação de usuários por SSO (OIDC/SAML) quando suportado, com contas locais desabilitadas ou restritas a *break-glass* com MFA; (b) MFA obrigatório para administradores do SaaS; (c) o plano contratado oferece e o escopo habilita registro de auditoria exportável (administração e acesso a dados), enviado ao M14 em `P2`/`P3`; (d) papéis administrativos limitados e nomeados; (e) retenção de dados e opções de exportação documentadas. Quando o SaaS não oferecer SSO, MFA ou *logs*, registrar como risco (T04) e avaliar substituição na renovação.
- **Verificação:** ACT-2: consultas *read-only* às configurações do tenant SaaS (autorizado pelo proprietário), ou ACT-1 sobre exportação de configuração fornecida; comparar à lista (a)–(e). ACT-3 (T12, em `P2`/`P3`, tenant de teste): tentar login de conta de teste administradora sem MFA e acesso por conta local fora do SSO, confirmando a recusa.
- **Evidência:** Exportação ou captura redigida das configurações de SSO, MFA e *logs* (E2); registro do teste negativo de MFA/SSO (E3) em `P2`/`P3`.
- **PASS:** Itens (a)–(e) atendidos ou lacuna registrada como risco aceito pelo dono em fornecedor Médio; Alto e Crítico atendem aos itens (a)–(c); em `P2`/`P3`, o teste negativo recusou o login sem MFA (E3).
- **FAIL:** SaaS Alto ou Crítico sem MFA para administradores, com senhas locais amplamente usadas, ou sem trilha de auditoria. PARTIAL quando um dos itens (d)–(e) está pendente.
- **Gates:** G1, G7
- **Referências:** NIST CSF 2.0 (PR.AA); CIS Controls v8.1 (6, 8); CSA CCM v4 (IAM, LOG)

#### TPR-012 — Monitoramento contínuo de fornecedores
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Fornecedores Alto e Crítico.
- **Requisito:** Revisar fornecedores Críticos ao menos anualmente e os Altos a cada 24 meses, com revisão extra em evento (mudança de controle societário, violação pública, mudança de região ou de subprocessador). Monitorar: validade das atestações (alerta 90 dias antes do vencimento), notícias e avisos de violação do fornecedor, boletins de segurança e mudanças de termos. Usar dados de *security ratings* apenas como sinal para investigar, nunca como prova de conformidade nem como único critério de decisão, porque cobrem só ativos externamente visíveis e têm margem de erro. Registrar a revisão (data, revisor, mudanças e decisão).
- **Verificação:** ACT-1: ler o registro de revisões e o calendário de vencimentos; verificar a última revisão por fornecedor Crítico e as datas de atestações.
- **Evidência:** Registro de revisão por fornecedor com data (E1); calendário de vencimento de atestações (E1).
- **PASS:** Revisões em dia para todos os Críticos e Altos, vencimentos de atestação com alerta e eventos recentes tratados.
- **FAIL:** Fornecedor Crítico sem revisão há mais de 12 meses, atestação vencida sem tratamento, ou evento de violação não avaliado. PARTIAL quando a revisão ocorre mas sem registro de decisão.
- **Gates:** G7
- **Referências:** NIST SP 800-161 Rev. 1 (monitoramento); NIST CSF 2.0 (GV.SC-07); ISO/IEC 27002:2022 (5.22)

#### TPR-013 — Risco de concentração e plano de saída
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Fornecedores Críticos e conjuntos de fornecedores que dependam de um único provedor ou de uma mesma quarta parte.
- **Requisito:** Para cada fornecedor Crítico, manter plano de saída contendo: gatilhos (falência, perda de atestação, violação grave, aumento abusivo, fim de serviço), formato e rota de exportação de dados, dependências a substituir, prazo e custo estimados de migração, alternativa viável identificada e responsável. Em `P3`, testar a exportação de dados ou a restauração em ambiente alternativo ao menos uma vez a cada 24 meses (ligar ao M15). Avaliar concentração: listar fornecedores e quartas partes compartilhados (mesmo provedor cloud, mesma região, mesmo IdP) e registrar o risco (T04) com o cenário "indisponibilidade do provedor X". Para entidades financeiras na UE, aplicar as exigências de estratégia de saída e testes do DORA (C01).
- **Verificação:** ACT-1: ler o plano de saída e o registro de concentração; ACT-3 (com T12, em homologação): executar a exportação de uma amostra de dados sintéticos e medir o tempo, quando o teste for exigido.
- **Evidência:** Plano de saída datado (E1); registro de concentração em T04 (E1); resultado do teste de exportação (E3).
- **PASS:** Plano existente e revisado nos últimos 12 meses para todos os Críticos, risco de concentração registrado e, em `P3`, teste dentro do prazo.
- **FAIL:** Fornecedor Crítico sem plano de saída, ou exportação de dados impossível ou nunca verificada em `P3`. PARTIAL quando o plano existe sem alternativa identificada ou sem estimativa.
- **Gates:** G1, G7
- **Referências:** DORA (arts. 28 e 30, estratégia de saída); NIST SP 800-161 Rev. 1; NIST SP 800-34 Rev. 1; ISO 22301:2019

#### TPR-014 — Offboarding do fornecedor: revogação e exclusão comprovada
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Término, não renovação ou substituição de qualquer fornecedor com acesso a dados ou sistemas, e saída de pessoa do fornecedor da conta.
- **Requisito:** Revogar no encerramento do contrato (D0; em rescisão litigiosa ou por violação, antes do aviso ao fornecedor) contas, chaves de API, certificados, túneis, consentimentos OAuth e *webhooks*, sem janela de acesso posterior; concluir o restante do checklist de saída em até 5 dias úteis: rotacionar segredos que o fornecedor conheceu (ver M07); recuperar os dados em formato utilizável; exigir certificado de exclusão e de devolução, indicando mídias e sistemas cobertos e, quando aplicável, sanitização compatível com NIST SP 800-88; remover o fornecedor do inventário ativo preservando o registro. Revogar o acesso de pessoa do fornecedor que deixou a conta em até 1 dia útil após o aviso. Rescindir ou suspender acesso de fornecedor Crítico com impacto operacional é ponto `⛔ PARE`.
- **Verificação:** ACT-1: ler o checklist de saída e os certificados; ACT-2: consulta *read-only* de contas e chaves ativas do fornecedor encerrado no IdP, nuvem e SaaS, confirmando zero resultados no dia seguinte ao fim do contrato.
- **Evidência:** Checklist assinado e datado (E1); consulta de contas e chaves do fornecedor retornando vazio (E2); certificado de exclusão (E1).
- **PASS:** Nenhuma credencial ou integração ativa do fornecedor encerrado; certificado de exclusão recebido; segredos rotacionados.
- **FAIL:** Conta, chave, túnel ou consentimento ativo após o fim do contrato, ou certificado de exclusão ausente para fornecedor que guardou dados. PARTIAL quando a revogação ocorreu mas o certificado ou a rotação está pendente.
- **Gates:** G6, G7
- **Referências:** ISO/IEC 27002:2022 (5.20, 5.22, 8.10); NIST SP 800-88 Rev. 2; NIST SP 800-53 Rev. 5 (PS-7, SR-12); OWASP NHI Top 10 2025 (Improper Offboarding)

#### TPR-015 — Fornecedores de software: SBOM, vulnerabilidades e atualização
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Fornecedores cujo software, biblioteca, agente ou aplicação comercial é distribuído ou executado no escopo, ou fornecedores que desenvolvam software sob medida.
- **Requisito:** Exigir contratualmente de fornecedor Alto e Crítico de software: (a) SBOM em formato padrão (CycloneDX ou SPDX) na entrega e a cada versão relevante, tratado conforme o M13; (b) divulgação de vulnerabilidades com política de correção e prazo de aviso; (c) política de suporte e de fim de vida com aviso mínimo; (d) para software sob medida, prática de desenvolvimento seguro atestada (SSDF ou equivalente) e entrega com resultados de testes. Registrar os agentes e componentes de fornecedor instalados em sistemas do escopo no inventário e acompanhá-los no processo de *patching* (M09). Em fornecedor sem SBOM, registrar a lacuna como risco.
- **Verificação:** ACT-1: ler a cláusula e o último SBOM recebido; comparar a lista de componentes de fornecedor instalados com o inventário de ativos.
- **Evidência:** SBOM do fornecedor com data (E1); cláusula (E1); lista de agentes e versões instalados (E2).
- **PASS:** SBOM e política de divulgação presentes para fornecedores Altos e Críticos de software e componentes instalados mapeados no inventário.
- **FAIL:** Software crítico de fornecedor sem SBOM nem política de vulnerabilidades, ou versão em fim de vida sem plano. PARTIAL quando o SBOM existe mas está desatualizado.
- **Gates:** G3, G7
- **Referências:** NIST SP 800-218 (SSDF); NIST SP 800-161 Rev. 1; CycloneDX (ECMA-424) / SPDX; OpenSSF SLSA

#### TPR-016 — Garantia de provedores cloud e responsabilidade compartilhada
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo escopo que use IaaS, PaaS ou SaaS de provedor cloud.
- **Requisito:** Para cada provedor cloud em uso, documentar a matriz de responsabilidade compartilhada do serviço específico (quem opera o quê: configuração, identidades, dados, rede, *patching*), registrando as responsabilidades do cliente como requisitos de verificação nos módulos donos (M11 para configuração cloud). Obter e revisar as atestações do provedor (CSA STAR, SOC 2, ISO/IEC 27001, quando disponíveis) conforme TPR-004, verificando que os serviços e regiões usados constam do escopo. Registrar atestação do provedor como evidência `E1` apenas das camadas que o provedor opera.
- **Verificação:** ACT-1: ler a documentação de responsabilidade compartilhada do provedor para os serviços usados e a atestação; comparar o escopo da atestação com os serviços e regiões em uso (lista exportada da conta, ACT-2 *read-only*).
- **Evidência:** Matriz de responsabilidade por serviço (E1); atestação com escopo conferido (E1); lista de serviços em uso (E2).
- **PASS:** Matriz por serviço documentada, atestação do provedor revisada com escopo cobrindo os serviços e regiões usados, responsabilidades do cliente vinculadas a requisitos verificados.
- **FAIL:** Responsabilidade do cliente não mapeada, ou serviço em uso fora do escopo da atestação sem decisão de risco. PARTIAL quando a matriz existe mas cobre apenas parte dos serviços.
- **Gates:** G1, G7
- **Referências:** CSA CCM v4.1 / CSA STAR; NIST SP 800-53 Rev. 5 (SA-9); ISO/IEC 27017 (controles de nuvem)

#### TPR-017 — Coordenação de incidentes com fornecedores
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Fornecedores Críticos e Altos que possam causar, sofrer ou ajudar a conter incidente que afete o escopo.
- **Requisito:** Incluir no plano de resposta a incidentes (M14) os fornecedores Críticos, com: contatos de segurança de ambos os lados, critérios de acionamento, responsabilidade pela comunicação a titulares, autoridades e clientes, canal seguro para troca de indicadores, e passos para revogar integrações do fornecedor em contenção (TPR-009, TPR-010). Realizar exercício de mesa que inclua o cenário "fornecedor Crítico comprometido" ao menos uma vez por ano em `P3` e a cada 24 meses em `P2`, registrando lições aprendidas. Recebimento de notificação de fornecedor abre registro de incidente (T13) em até 4 horas úteis.
- **Verificação:** ACT-1: ler o plano de resposta, a lista de contatos e o relatório do último exercício; confirmar que o cenário de fornecedor foi exercitado.
- **Evidência:** Seção de fornecedores no plano (E1); relatório do exercício com data e participantes (E1).
- **PASS:** Fornecedores Críticos no plano com contatos válidos e exercício dentro do prazo do perfil.
- **FAIL:** Fornecedor Crítico ausente do plano, contatos inválidos ou nenhum exercício do cenário. PARTIAL quando o plano existe mas o exercício está vencido.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST SP 800-161 Rev. 1; ISO/IEC 27002:2022 (5.24, 5.26)

#### TPR-018 — Nenhum teste em ativo de fornecedor sem autorização dele
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer atividade de teste, varredura ou avaliação que possa alcançar infraestrutura, aplicações ou contas pertencentes a fornecedor ou a provedor cloud.
- **Requisito:** Antes de qualquer teste ACT-2 ou ACT-3, identificar quais alvos pertencem a terceiros (endereços de SaaS, APIs de fornecedor, infraestrutura do provedor, redes de colocation) e excluí-los do escopo a menos que exista autorização por escrito do proprietário do ativo (T12 com assinatura do fornecedor ou aceite de política de testes publicada pelo provedor, obedecendo seus limites). Em teste do escopo próprio que dependa de integração externa, usar ambientes de teste ou simuladores do fornecedor. Sem autorização documentada, o estado é `NOT_TESTED`; não inferir resultado de fornecedor a partir de teste não autorizado.
- **Verificação:** ACT-1: ler o T12 e a lista de alvos do plano de testes (T09); verificar que ativos de terceiros estão excluídos ou autorizados por escrito. ACT-3 não se aplica a ativos de terceiros sem a autorização descrita.
- **Evidência:** T12 e T09 com lista de alvos e exclusões (E1); autorização do fornecedor quando houver (E1).
- **PASS:** Todos os alvos de terceiros excluídos ou com autorização escrita do proprietário, e limites do provedor respeitados.
- **FAIL:** Teste ou varredura direcionado a ativo de terceiro sem autorização. É violação de regra proibida (PRH-08) e interrompe o teste.
- **Gates:** G0, G5
- **Referências:** NIST SP 800-115; política de testes de segurança do provedor cloud (por provedor); [autorizacao-mudancas.md](../core/autorizacao-mudancas.md)

## 5. Recomendações condicionais

#### TPR-C01 — Registro de informações e requisitos DORA para terceiros ICT
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Entidade financeira sujeita ao Regulamento (UE) 2022/2554 (DORA), ou fornecedor ICT que a atenda; no Brasil, instituições sujeitas à Res. CMN 4.893/2021 e alterações (validar no BCB).
- **Requisito:** Manter registro estruturado de todos os acordos contratuais com terceiros ICT, identificando os que sustentam funções críticas ou importantes; incluir nos contratos as cláusulas exigidas pela regulação aplicável (localização, acesso, auditoria, estratégia de saída, cooperação com autoridades); validar o enquadramento com o jurídico e com o responsável de conformidade. A FORTRESS não declara conformidade regulatória.
- **Verificação:** ACT-1: ler o registro e os contratos de uma amostra de fornecedores Críticos; comparar às cláusulas exigidas pela norma identificada pelo jurídico.
- **Evidência:** Registro de terceiros ICT datado (E1); matriz de cláusulas da amostra (E1).
- **PASS:** Registro completo e cláusulas obrigatórias presentes para a amostra.
- **FAIL:** Terceiro de função crítica fora do registro ou sem cláusulas exigidas. PARTIAL quando o registro existe mas está incompleto.
- **Gates:** G1, G7
- **Referências:** DORA (Reg. UE 2022/2554); Res. CMN 4.893/2021; NIS2 (art. 21)

#### TPR-C02 — SSPM para postura contínua de SaaS
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Mais de 10 SaaS Médio ou superior, ou SaaS Crítico com configuração de segurança complexa (suíte de escritório, CRM, plataforma de código).
- **Requisito:** Adotar verificação contínua de configuração dos SaaS críticos (ferramenta SSPM ou *scripts* de consulta *read-only* via API com credencial de leitura), cobrindo SSO, MFA, compartilhamento externo, papéis administrativos e *scopes* de aplicações; tratar desvios como achados com dono e prazo. A credencial de leitura é uma identidade não humana com dono, mínimo privilégio e rotação.
- **Verificação:** ACT-2: executar a verificação *read-only* nos tenants próprios autorizados e comparar à linha de base de TPR-011.
- **Evidência:** Relatório da verificação com data e desvios (E2).
- **PASS:** Verificação periódica ativa e desvios com tratamento.
- **FAIL:** Ferramenta sem cobertura dos SaaS críticos ou desvios sem dono. PARTIAL quando a cobertura é parcial.
- **Gates:** G7
- **Referências:** NIST SP 800-53 Rev. 5 (CM-6); CIS Controls v8.1 (4); CSA CCM v4.1

#### TPR-C03 — Uso cauteloso de *security ratings* e inteligência externa de fornecedores
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Organização que assina serviço de *security ratings* ou recebe pontuações como parte do monitoramento (TPR-012).
- **Requisito:** Tratar pontuação como indício: validar manualmente cada alerta relevante antes de agir, registrar falsos positivos, informar o fornecedor e dar prazo de contestação antes de decisão contratual, e nunca substituir atestações (TPR-004) por pontuação.
- **Verificação:** ACT-1: ler o procedimento e 3 alertas recentes com a validação registrada.
- **Evidência:** Procedimento (E1); registros de validação (E1).
- **PASS:** Procedimento descreve validação e contestação, e os alertas amostrados têm validação registrada.
- **FAIL:** Decisão de rescisão ou de risco baseada apenas em pontuação sem validação.
- **Gates:** G7
- **Referências:** NIST SP 800-161 Rev. 1 (monitoramento); NIST CSF 2.0 (GV.SC)

#### TPR-C04 — Custódia de código-fonte e continuidade de fornecedor de software crítico
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Software crítico licenciado, fornecedor pequeno ou único, sem alternativa viável em menos de 90 dias.
- **Requisito:** Avaliar custódia (*escrow*) de código-fonte, instruções de *build* e chaves de assinatura necessárias, com gatilhos de liberação contratuais, e verificar anualmente que o depósito é compilável; tratar o conteúdo como segredo (ver M07).
- **Verificação:** ACT-1: ler o contrato de custódia e o último relatório de verificação do depósito.
- **Evidência:** Contrato e relatório de verificação datados (E1).
- **PASS:** Custódia contratada e verificada nos últimos 12 meses, ou decisão de risco registrada.
- **FAIL:** Software crítico sem alternativa nem custódia nem decisão registrada.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-161 Rev. 1; ISO 22301:2019

#### TPR-C05 — Fornecedores de IA, modelos e agentes
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Fornecedor cujo serviço recebe dados do escopo para inferência, ajuste fino ou execução de agentes.
- **Requisito:** Acrescentar à *due diligence* as perguntas sobre retenção e uso de dados para treinamento, isolamento entre clientes, subprocessadores de modelo e registro de uso; registrar a decisão sobre uso de dados com o M16 e as demais exigências com o M18.
- **Verificação:** ACT-1: ler termos, política de dados e acordo de tratamento do fornecedor de IA.
- **Evidência:** Questionário complementar e termos (E1).
- **PASS:** Retenção e uso para treinamento definidos contratualmente e compatíveis com a classificação dos dados enviados.
- **FAIL:** Dados do escopo enviados a fornecedor de IA sem termos sobre retenção e treinamento.
- **Gates:** G0, G1
- **Referências:** NIST AI RMF 1.0; LGPD; ISO/IEC 42001

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Intake de dependências externas (`ACT-0`/`ACT-1`).** Listar no T01 e T02 todo fornecedor previsto (cloud, IdP, pagamentos, e-mail, observabilidade). Artefato: T02. Gate G0.
2. **Classificar (`ACT-1`).** Aplicar TPR-002 antes de escolher. Preferir fornecedor com atestação cobrindo o serviço e opção de SSO, MFA e *logs*. Artefato: T02, T04.
3. **Due diligence e contrato (`ACT-1`).** Executar TPR-003 a TPR-008 antes de assinar; encaminhar lacunas ao jurídico. ⛔ PARE: a decisão de aceitar cláusula ausente ou fornecedor Crítico sem *due diligence* é humana (T10).
4. **Desenhar acesso (`ACT-4`).** Contas nominais, MFA, escopo mínimo e prazo (TPR-009), consentimento OAuth restrito (TPR-010) e SSO/logs do SaaS (TPR-011) em desenvolvimento ou homologação. Artefato: T07 para promoção.
5. **Plano de saída e incidentes (`ACT-1`).** Registrar TPR-013 e TPR-017 antes do *go-live* dos Críticos. Artefato: T04, T13 (contatos).
6. **Teste do escopo próprio (`ACT-3`, T12, não-produção).** Testar MFA de contas de fornecedor e exportação de dados com dados sintéticos; excluir ativos de terceiros (TPR-018). ⛔ PARE: aprovação T12 antes do teste.
7. **Gate G1/G6.** Registrar estados por requisito; `NOT_TESTED` permanece até haver evidência.

### 6.2 Assess & Harden

1. **Descobrir fornecedores (`ACT-1`).** Reconciliar contas a pagar, DNS, IdP e consentimentos OAuth com o inventário (TPR-001). Artefato: T02.
2. **Classificar e priorizar (`ACT-1`).** Aplicar TPR-002; começar pelos Críticos e por fornecedores com acesso privilegiado ou *tokens* amplos.
3. **Medir acessos e OAuth (`ACT-2`).** Consultas *read-only* a IdP, VPN, nuvem e SaaS (TPR-009, TPR-010, TPR-011); redigir dados pessoais nas evidências. Pré-requisito: autorização do proprietário do tenant.
4. **Revisar documentos (`ACT-1`).** Verificar atestações, contratos, subprocessadores e planos de saída (TPR-003 a TPR-008, TPR-012, TPR-013). Relatório de fornecedor recusado: `BLOCKED`.
5. **Registrar achados.** Cada FAIL vira `F-NNN` (T05) com severidade por [risco-excecoes.md](../core/risco-excecoes.md); monte plano em T06.
6. **Aprovar correções.** ⛔ PARE: revogar, reduzir ou rescindir acesso de fornecedor Crítico com impacto operacional exige T07 aprovado por pessoa autorizada, janela e T08. Mudança em produção é `ACT-6`.
7. **Revalidar (`ACT-2`/`ACT-3`).** Repetir consultas e, em homologação com T12, o teste negativo; atualizar estados e fechar no G7.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Plataformas de TPRM | Ferramentas de gestão de fornecedores, planilhas controladas | ACT-0/ACT-1 | Valem pelo processo e pelos dados; automação não substitui a leitura de relatórios |
| Questionários padrão | CAIQ (CSA STAR), SIG, questionários próprios | ACT-1 | Resposta é autodeclaração (`E1`); verificar contra atestação |
| Atestações | SOC 2 Tipo II, ISO/IEC 27001 (certificado + escopo), STAR | ACT-1 | Verificar escopo, período, exceções e CUEC (TPR-004) |
| Revisão de consentimentos OAuth | Consoles do IdP e da suíte de escritório, CLI/API *read-only* do tenant | ACT-2 | Credencial de leitura mínima; não revogar sem T07 |
| SSPM | Produtos SSPM ou *scripts* de API de leitura | ACT-2 | Cobertura limitada aos SaaS integrados; falsos positivos |
| Inventário de acessos | Exportações de IdP, VPN/ZTNA, nuvem, SaaS | ACT-2 | Ler listas de contas e papéis; não alterar |
| Security ratings | Serviços de classificação externa | ACT-1 | Ver TPR-C03; só ativos visíveis externamente |
| SBOM e SCA | Ver M13 | ACT-1/ACT-2 | Qualidade do SBOM do fornecedor varia |
| Repositório de contratos | Gestão de contratos, calendário de renovações | ACT-1 | Redigir informação comercial nas evidências |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Inventário e classificação | E1 | Exportar T02 com data | Redigir valores contratuais |
| Questionários e decisões | E1 | Anexar com decisão por resposta negativa | Confidencialidade do fornecedor |
| Verificação de atestação | E1 | Lista de verificação (a)–(f) | Não reproduzir o relatório SOC 2 (sob NDA) |
| Cláusulas contratuais | E1 | Matriz cláusula x fornecedor com citação curta | Citar trecho mínimo; sem anexos comerciais |
| Contas de fornecedor e MFA | E2 (E3 em P2/P3) | Exportação de IdP/VPN; teste negativo em homologação | Mascarar e-mails e IDs de usuário |
| Consentimentos OAuth | E2 | Lista de aplicações e *scopes* | Remover nomes de usuários |
| Plano de saída e teste | E1 (E3 para teste) | Plano datado; registro do teste de exportação | Sem dados reais no teste |
| Offboarding | E2 | Consulta de contas e chaves vazia; certificado | Não registrar segredos rotacionados |
| Exercício de incidente | E1 | Relatório do exercício | Dados fictícios |

## 9. Critérios PASS/FAIL

**Regra de agregação.** O módulo é `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil são `PASS`. Qualquer FAIL ou PARTIAL em requisito obrigatório impede `APROVADO` sem exceção (T10). `NOT_TESTED`, `BLOCKED` e `E0` nunca contam como `PASS`. Relatório de terceiros (`E1`) não promove controle comportamental do escopo próprio a `PASS`.

**Falhas tipicamente Críticas ou Altas:**
- Fornecedor com acesso privilegiado por conta compartilhada ou sem MFA (TPR-009).
- Aplicação OAuth desconhecida com leitura ampla de e-mail, arquivos ou repositórios (TPR-010).
- Fornecedor Crítico sem notificação de incidente, sem plano de saída ou com atestação vencida (TPR-004, TPR-006, TPR-013).
- Acessos ou chaves ativos de fornecedor com contrato encerrado (TPR-014).
- Teste direcionado a ativo de terceiro sem autorização (TPR-018).
- Dados pessoais enviados a fornecedor sem acordo de tratamento (TPR-005).

## 10. Exceções e escalonamento

**Pode ser excepcionado (T10, duração máxima conforme a severidade original do achado (antes dos compensatórios), nunca acima do limite de `core/risco-excecoes.md` §9, com controles compensatórios):** ausência de SSO ou *logs* em SaaS Médio (compensar com MFA local, revisão trimestral de contas e uso apenas de dados de baixa sensibilidade); fornecedor sem prazo numérico de notificação (compensar com monitoramento de avisos públicos e cláusula de cooperação); ausência de SBOM em software não exposto (compensar com varredura de binários do lado do cliente).

**Não pode ser excepcionado:** credencial compartilhada com acesso privilegiado em produção sem compensação aprovada; teste em ativo de terceiro sem autorização (PRH-08); fornecedor com dados pessoais sem acordo de tratamento; manutenção de acesso de fornecedor após encerramento.

**Aprovação:** conforme a tabela da seção 8 de `core/risco-excecoes.md` (severidade residual × perfil); a classe do fornecedor não substitui a severidade e só pode tornar a exigência mais restritiva. **Escalar:** violação confirmada em fornecedor Crítico aciona M14 e o jurídico (prazos regulatórios) imediatamente; rescisão contratual e comunicação a autoridades são decisões humanas.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Restringir consentimento OAuth de usuários | Quebra de integrações legítimas; chamados | Inventariar antes; fluxo de aprovação; comunicar | Restaurar política anterior por T08 e manter inventário |
| Revogar aplicações OAuth sem uso | Integração dormente quebra em ciclo mensal | Notificar dono; revogar em janela; manter lista | Reconsentir a aplicação após revisão |
| Impor MFA e prazos a contas de fornecedor | Fornecedor perde acesso em manutenção | Aviso prévio; janela; conta de contingência com aprovação | Prorrogar prazo por exceção curta (T10) |
| Suspender acesso de fornecedor Crítico | Indisponibilidade de serviço ou de suporte | ⛔ PARE: T07, janela e plano de contingência | Reativar acesso mínimo conforme T08 |
| Desativar contas locais de SaaS | Bloqueio por falha do SSO | Manter *break-glass* com MFA, testar antes | Reabilitar conta local de emergência |
| Migrar fornecedor (plano de saída) | Perda ou corrupção de dados; inatividade | Teste em homologação; dados sintéticos; *backup* | Manter fornecedor antigo ativo até aceitação |
| Exigir exclusão de dados do fornecedor | Exclusão antes da conciliação da migração | Confirmar cópia íntegra e retenção legal antes | Irreversível: confirmar por T07 antes de solicitar |

## 12. Exemplos seguros e anti-padrões

| Faça | Não faça |
|---|---|
| Registrar o relatório SOC 2 com período, escopo, exceções e CUEC verificados | Anexar o certificado e marcar "fornecedor conforme" sem ler o escopo |
| Dar ao MSP contas nominais, MFA, prazo de 30 dias e gravação de sessão | Compartilhar uma conta administrativa "msp-admin" com VPN permanente |
| Exigir notificação em 24 h para fornecedor Crítico e testar o canal | Aceitar "notificaremos quando apropriado" |
| Restringir consentimento de usuário e revisar *scopes* a cada trimestre | Deixar qualquer usuário autorizar aplicativo com leitura total de e-mail |
| Revogar chaves, túneis e consentimentos no dia do encerramento e exigir certificado de exclusão | Encerrar o contrato e esquecer as credenciais |
| Usar pontuação de *security ratings* para decidir o que investigar | Rescindir contrato por pontuação sem validar |

Exemplo (fictício) de entrada de inventário, com dados de exemplo:

```text
fornecedor: Example Suporte Ltda (example.com)
servico: suporte remoto de TI | criticidade: Alto (acesso a sistemas)
dados: nenhum pessoal | acesso: contas nominais via ZTNA, validade 30 dias
dono_interno: gerente de TI | atestacao: ISO/IEC 27001, escopo cobre suporte (conferido)
proxima_revisao: 2027-06-30 | notificacao_incidente: 24 h
```

## 13. Exemplo de atuação do agente

**Usuário:** "Vamos contratar uma plataforma de CRM que receberá a base de clientes. Pode aprovar?"

**Agente (FORTRESS, modo `SB`, assumindo `P2` por falta de dados; premissa registrada):** "Não posso aprovar a contratação. Posso preparar a análise. Classifiquei o CRM como **Crítico** (dados pessoais em volume e dependência operacional). Estado atual dos requisitos:
- TPR-001: `PARTIAL`: o registro foi feito por mim (`E1`, sem reconciliação nem revisão por outra pessoa); `PASS` só após reconciliação e revisão independente (evidencias-estados §3).
- TPR-003: `NOT_TESTED` (o questionário CAIQ ainda não foi respondido).
- TPR-004: `BLOCKED`: o fornecedor ainda não enviou o relatório SOC 2; o certificado da página pública é `E0` até o escopo ser lido.
- TPR-005 e TPR-006: `FAIL` até decisão de risco: os termos padrão não têm prazo numérico de notificação nem lista de subprocessadores, e o fornecedor é Crítico.
- TPR-011: `NOT_TESTED`: depende de configuração do tenant de teste (SSO, MFA, exportação de *logs*).
Artefatos: T02 atualizado, T04 com os riscos, solicitação de CAIQ e SOC 2, lista de cláusulas a negociar (**T10 será necessário** se for aceita sem prazo de notificação). ⛔ PARE: cláusulas e aceite de risco são decisões do jurídico e do responsável pelo contrato. Posso testar SSO e MFA no tenant de homologação do CRM mediante T12 assinado pelo proprietário do tenant (confirmo antes a autoridade de quem autoriza; autodeclaração não basta) com alvos e exclusões, janela, limites de taxa, contas de teste, contatos e critérios de parada preenchidos, sem tocar a infraestrutura do fornecedor (TPR-018). Se faltar campo, listo-os e paro."

## 14. Referências oficiais

- NIST Cybersecurity Framework 2.0 (CSWP 29), função Govern, categoria de riscos da cadeia de suprimentos — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Estrutura os requisitos de governança de fornecedores.
- NIST SP 800-53 Rev. 5 (controles AC, PS, SA, SR) — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Base dos controles de acesso e de cadeia de suprimentos.
- NIST SP 800-161 Rev. 1 Update 1 (C-SCRM) — NIST — https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final — registro: REF-018. Referência principal para *due diligence*, monitoramento e criticidade.
- NIST SP 800-61 Rev. 3 (resposta a incidentes) — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Coordenação de incidentes com fornecedores.
- NIST SP 800-34 Rev. 1 (planejamento de contingência) — NIST — https://www.nist.gov/publications/contingency-planning-guide-federal-information-systems — registro: REF-011. Planos de saída e continuidade.
- NIST SP 800-88 Rev. 2 (sanitização de mídia) — NIST — https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf — registro: REF-015. Exclusão comprovada na saída.
- NIST SP 800-115 (testes de segurança) — NIST — https://csrc.nist.gov/pubs/sp/800/115/final — registro: REF-017. Limites de teste e autorização.
- NIST SP 800-218 SSDF v1.1 — NIST — https://csrc.nist.gov/pubs/sp/800/218/final — registro: REF-002. Prática de desenvolvimento seguro exigida de fornecedores de software.
- OWASP Non-Human Identities Top 10 2025 — OWASP — https://owasp.org/www-project-non-human-identities-top-10/2025/ — registro: REF-044. Chaves, aplicações OAuth e *offboarding*.
- IETF RFC 9700 (OAuth 2.0 Security BCP) — IETF — https://www.rfc-editor.org/rfc/rfc9700 — registro: REF-069. Governança de consentimento e *tokens*.
- CIS Controls v8.1 (controle 15, gestão de provedores de serviço) — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Salvaguardas de inventário e avaliação.
- ISO/IEC 27001:2022 — ISO/IEC — https://www.iso.org/standard/27001 — registro: REF-052. Leitura de escopo de certificado.
- ISO/IEC 27002:2022 (5.19 a 5.23) — ISO/IEC — https://www.iso.org/standard/75652.html — registro: REF-053. Controles de relações com fornecedores.
- ISO 22301:2019 — ISO — https://www.iso.org/standard/75106.html — registro: REF-054. Continuidade e estratégia de saída.
- CSA Cloud Controls Matrix v4.1 e CAIQ — Cloud Security Alliance — https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1 — registro: REF-056. Questionário CAIQ e STAR (transição até 2027-12).
- CycloneDX (ECMA-424) — OWASP/Ecma — https://cyclonedx.org/specification/overview/ — registro: REF-059. Formato de SBOM exigido de fornecedores.
- SPDX — Linux Foundation — https://spdx.dev/ — registro: REF-060. Formato alternativo de SBOM.
- LGPD, Lei 13.709/2018 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — registro: REF-072. Operador e acordo de tratamento.
- Res. CD/ANPD nº 15/2024 (comunicação de incidente) — ANPD — https://www.gov.br/anpd/ — registro: REF-073. Prazos que condicionam a notificação do fornecedor.
- Res. CD/ANPD nº 19/2024 (transferência internacional) — ANPD — https://www.gov.br/anpd/ — registro: REF-074. Localização de dados e subprocessadores.
- Res. CMN nº 4.893/2021 e alterações (validar no BCB) — Banco Central do Brasil — https://www.bcb.gov.br/ — registro: REF-077. Contratação de nuvem no setor financeiro.
- GDPR, Reg. (UE) 2016/679 — União Europeia — https://eur-lex.europa.eu/eli/reg/2016/679/oj — registro: REF-078. Art. 28 e subprocessadores.
- NIS2, Diretiva (UE) 2022/2555 — União Europeia — https://eur-lex.europa.eu/eli/dir/2022/2555/oj — registro: REF-079. Segurança da cadeia de suprimentos.
- DORA, Reg. (UE) 2022/2554 — União Europeia — https://eur-lex.europa.eu/eli/reg/2022/2554/oj — registro: REF-080. Terceiros ICT, registro e estratégia de saída.
- EU Cyber Resilience Act, Reg. (UE) 2024/2847 (obrigações principais a partir de 2027-12-11) — União Europeia — https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act — registro: REF-083. Obrigações de fabricantes de produtos digitais fornecidos.
- MITRE ATT&CK v20 (Trusted Relationship, Supply Chain Compromise) — MITRE — https://attack.mitre.org/ — registro: REF-048. Técnicas de ameaça da seção 2.
- AICPA SOC 2 (critérios de serviço confiáveis) — AICPA — https://www.aicpa-cima.com/ — registro: REF-131
- ISO/IEC 27017 (controles de nuvem) — ISO/IEC — https://www.iso.org/standard/43757.html — registro: REF-132

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 Governança | Papéis, apetite de risco, política de terceiros e exceções | TPR-001, TPR-002 |
| M03 Identidade | MFA, SSO, ciclo de vida de contas de fornecedor | TPR-009, TPR-011 |
| M04 PAM | Acesso privilegiado de MSP, JIT, gravação de sessão e revisão | TPR-009 |
| M07 Dados | Rotação de segredos, sanitização e exclusão | TPR-014 |
| M09 Sistemas | *Patching* de agentes de fornecedor | TPR-015 |
| M11 Cloud | Configuração do lado do cliente (responsabilidade compartilhada) | TPR-016 |
| M13 Cadeia de suprimentos | SBOM, SCA, proveniência | TPR-015 |
| M14 Detecção e resposta | Logs de acesso de fornecedor, plano de incidentes | TPR-009, TPR-011, TPR-017 |
| M15 Resiliência | Plano de saída, continuidade, testes de restauração | TPR-013 |
| M16 Privacidade | Acordo de tratamento, transferências internacionais, subprocessadores | TPR-005, TPR-007 |
| M18 IA | Fornecedores de modelos e agentes | TPR-C05 |
| M19 Segurança física | Garantia de colocation e provedores de instalações | TPR-016 |
| M20 Testes | Autorização de testes e exclusão de ativos de terceiros | TPR-018 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Enterprise & Insider Risk — Terceiros e Física | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-055, RC-056, RC-057, RC-058, RC-059, RC-079, RC-084, RC-007)  |
