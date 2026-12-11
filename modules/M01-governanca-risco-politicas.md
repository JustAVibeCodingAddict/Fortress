# M01 — Governança, gestão de risco e políticas

| Campo | Valor |
|---|---|
| ID | M01 |
| Código de requisitos | GOV |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Privacy & Compliance |
| Autor | Subagente Privacy & Compliance (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Governança de segurança (papéis, RACI, apetite de risco), políticas e seu ciclo de vida, processo organizacional de gestão de riscos e exceções, registro de obrigações regulatórias, processo do inventário de ativos, programa de segurança (roadmap, KPIs/KRIs, revisão pela direção), conscientização e treinamento, VDP e security.txt |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [risco-excecoes.md](../core/risco-excecoes.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [gates.md](../core/gates.md), [triagem-perfis.md](../core/triagem-perfis.md), [T04](../templates/T04-registro-riscos.md), [T10](../templates/T10-registro-excecoes.md), [M16](M16-privacidade-protecao-dados.md), [M17](M17-terceiros-fornecedores.md), [M20](M20-testes-validacao-auditoria.md) |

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

**Objetivo.** Garantir que a segurança tenha responsáveis nomeados, regras escritas e aprovadas, um processo repetível de decisão sobre risco e um programa que se mede e se revisa. Este módulo alinha-se à função Govern (GV) do NIST CSF 2.0 (contexto organizacional, estratégia de risco, papéis, políticas, supervisão e gestão de risco da cadeia de suprimentos). O alinhamento é indicativo: a FORTRESS não declara nem certifica conformidade.

**Cobre:** executivo responsável, dono da segurança, donos de risco e RACI; conjunto mínimo de políticas proporcional ao perfil e seu ciclo de vida; apetite e tolerância a risco; **processo organizacional** que aplica o método de [risco-excecoes.md](../core/risco-excecoes.md) (pontuação, severidades, prazos e exceções são definidos lá, não aqui); registro de obrigações regulatórias por jurisdição e setor; processo e responsabilidade do inventário de ativos; programa de segurança (roadmap, KPIs/KRIs, revisão pela direção); conscientização e treinamento por função; VDP e `security.txt` (RFC 9116); ISMS/ISO 27001 como opção.

**Não cobre (módulo dono):**
- Modelagem de ameaças e revisão de arquitetura: M02.
- Descoberta técnica de ativos (varredura, CSPM, inventário de dependências): módulos de domínio (M09, M10, M11, M13); este módulo define apenas **processo e dono**.
- Conteúdo técnico das políticas de criptografia, acesso, logging e backup: M07, M03, M14 e M15 (este módulo exige a existência, o dono e o ciclo da política).
- Bases legais, direitos de titulares, RIPD e incidentes de dados pessoais: M16.
- *Due diligence* e contratos com fornecedores: M17.
- Resposta técnica a incidentes: M14. Programa de testes e auditoria independente: M20.
- Governança específica de IA: M18.

**Sistemas abrangidos:** qualquer organização ou projeto que a FORTRESS avalie, de uma pessoa desenvolvedora (`P1`) a empresa regulada (`P3`).

**Aviso.** A FORTRESS não é aconselhamento jurídico. Obrigações regulatórias listadas ou inferidas pelo agente são hipóteses até validação por jurídico, DPO/encarregado ou assessoria especializada.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Ausência de responsabilidade (falha de governança) | Ninguém "é dono" da segurança; achados Altos ficam sem responsável | Riscos sem tratamento; atrasos de correção | GOV-001, GOV-002, GOV-011 |
| Políticas inexistentes, genéricas ou obsoletas | Política copiada de modelo, sem dono, nunca revisada | Controles inconsistentes; falha em auditoria e em incidente | GOV-003, GOV-004, GOV-005 |
| Aceite de risco informal ou por quem não tem autoridade | Desenvolvedor aceita risco Alto por mensagem de chat | Risco assumido sem lastro; responsabilização difusa | GOV-006, GOV-007, GOV-008 |
| Descumprimento regulatório por desconhecimento | Operação em nova jurisdição sem verificar obrigações setoriais | Sanções, bloqueio de operação, perda de contratos | GOV-009 |
| Ativos desconhecidos ("shadow IT") | Serviço *cloud* criado fora do processo, sem dono nem patch | Superfície de ataque não gerida (ATT&CK: Initial Access via ativo exposto) | GOV-010 |
| Engenharia social e erro humano (ATT&CK: Phishing) | Colaborador entrega credencial em página falsa | Comprometimento de conta | GOV-013, GOV-C02 |
| Vulnerabilidade divulgada sem canal | Pesquisador não encontra contato e publica falha | Exposição pública da falha, dano reputacional | GOV-014 |
| Alegação indevida de conformidade | Site declara "conforme ISO 27001" sem certificação | Responsabilidade contratual e publicidade enganosa | GOV-016 |
| Programa sem medição nem supervisão | Métricas inexistentes; direção nunca revisa risco | Deriva de postura; investimento mal direcionado | GOV-011, GOV-012, GOV-015 |

## 3. Critérios de aplicabilidade

**Aplica-se** sempre que há um sistema ou organização a avaliar ou construir. Governança é de proporção variável, não opcional: a existência de dono, regra e registro vale para todos os perfis.

**`NOT_APPLICABLE`** apenas para requisitos específicos, com justificativa factual. Exemplos aceitáveis: GOV-014 não se aplica a sistema sem qualquer exposição externa nem usuários (ex.: *script* local de uso pessoal, sem repositório público); GOV-C01 não se aplica quando não há decisão de buscar certificação ISO 27001 nem exigência contratual.

**Profundidade por perfil:**

| Perfil | Governança | Políticas | Revisão e treinamento |
|---|---|---|---|
| `P1` | Uma pessoa nomeada como dona de tudo (registrar a limitação de segregação de funções) | Política enxuta (1–2 páginas) com dono, versão e data | Revisão anual; leitura e orientação básica na entrada |
| `P2` | Executivo responsável, dono da segurança e donos de risco; RACI simples | Conjunto mínimo (GOV-004 coluna `P2`) | Revisão anual; treinamento por função; revisão de riscos trimestral |
| `P3` | Comitê de risco/segurança, dono da segurança independente da engenharia, supervisão da direção | Conjunto completo (GOV-004), padrões e procedimentos derivados | Revisão anual e após eventos; treinamento por função com métricas; revisão pela direção documentada |

Sem informação suficiente para definir perfil, assumir `P2` e registrar a premissa (ver [triagem-perfis.md](../core/triagem-perfis.md)).

## 4. Requisitos obrigatórios

#### GOV-001 — Executivo responsável e dono da segurança nomeados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda organização ou sistema avaliado.
- **Requisito:** Registrar por escrito o nome (ou cargo) do executivo responsável pelo risco de segurança e do dono da segurança (pessoa que coordena o programa), com data de designação e substituto/suplente. Em `P1` com uma única pessoa, registrar que ela acumula os dois papéis e a limitação de segregação de funções.
- **Verificação:** ACT-1: ler o documento de papéis (política, organograma, T01) e conferir a presença de nomes/cargos, data e suplente; ACT-0: perguntar ao responsável quem aprova aceite de risco Alto.
- **Evidência:** Documento de designação ou política com papéis nomeados (E1).
- **PASS:** Ambos os papéis nomeados, datados e com suplente (ou limitação registrada em `P1`).
- **FAIL:** Papel não nomeado, nomeado de forma genérica ("equipe de TI") ou sem data. PARTIAL quando apenas um dos papéis está nomeado.
- **Gates:** G0, G7
- **Referências:** NIST CSF 2.0 (GV.RR); ISO/IEC 27001:2022 (liderança e papéis)

#### GOV-002 — RACI de segurança e donos de risco
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com mais de uma pessoa envolvida em sistemas, ou sistemas em produção com clientes.
- **Requisito:** Manter matriz RACI (Responsável, Aprovador, Consultado, Informado) cobrindo no mínimo: aprovação de políticas, aceite de risco por severidade, aprovação de mudança em produção (T07), tratamento de achados, resposta a incidentes, comunicação a autoridades, gestão do inventário de ativos e treinamento. Atribuir cada risco do T04 a um dono nomeado que pertença ao negócio ou à engenharia do ativo.
- **Verificação:** ACT-1: ler a RACI e o T04; verificar que cada atividade listada tem exatamente um Aprovador e que todo risco aberto tem dono nomeado.
- **Evidência:** RACI versionada (E1); T04 com coluna Dono preenchida (E1).
- **PASS:** Todas as atividades mínimas cobertas, um Aprovador por atividade, e 100% dos riscos abertos com dono.
- **FAIL:** Atividade sem Aprovador ou com mais de um; risco aberto sem dono. PARTIAL quando a RACI existe mas cobre apenas parte das atividades mínimas.
- **Gates:** G0, G1, G7
- **Referências:** NIST CSF 2.0 (GV.RR); NIST SP 800-30 Rev. 1 (papéis na avaliação de risco); ISO/IEC 27001:2022 (papéis, responsabilidades e autoridades)

#### GOV-003 — Política de segurança com dono, aprovação e versão
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda organização ou sistema avaliado.
- **Requisito:** Existir ao menos uma política de segurança da informação escrita, com dono nomeado, aprovador, número de versão, data de aprovação, data da próxima revisão e escopo. Em `P1`, a política pode ter 1–2 páginas e cobrir: acesso e senhas/MFA, atualização, *backup*, tratamento de dados pessoais e a quem reportar incidentes.
- **Verificação:** ACT-1: ler a política e conferir os campos de controle (dono, aprovador, versão, datas, escopo) e a presença dos temas mínimos do perfil.
- **Evidência:** Política aprovada com cabeçalho de controle (E1).
- **PASS:** Política com todos os campos de controle e temas mínimos, aprovada por pessoa com autoridade (GOV-001).
- **FAIL:** Política ausente, sem dono, sem aprovação ou sem data. PARTIAL quando existe mas sem revisão agendada ou sem temas mínimos.
- **Gates:** G0, G7
- **Referências:** NIST CSF 2.0 (GV.PO); ISO/IEC 27001:2022 (política de segurança da informação)

#### GOV-004 — Conjunto mínimo de políticas por perfil
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações `P2` e `P3`. Em `P1`, GOV-003 é suficiente.
- **Requisito:** Manter e aprovar o conjunto de políticas a seguir, cada uma com dono e ciclo conforme GOV-005. `P2`: segurança da informação, uso aceitável, controle de acesso, desenvolvimento seguro, resposta a incidentes, classificação de dados, privacidade (ver M16), gestão de vulnerabilidades e *patching* e fornecedores. `P3`: as anteriores mais criptografia e gestão de chaves, continuidade/*backup*, *logging* e monitoramento, gestão de mudanças e descarte de mídia. Cada política cita o módulo FORTRESS que detalha os controles técnicos, sem duplicá-los.
- **Verificação:** ACT-1: comparar a lista de políticas existentes com a lista exigida para o perfil; abrir cada uma e conferir os campos de GOV-003.
- **Evidência:** Índice de políticas com dono, versão e data de aprovação (E1).
- **PASS:** Todas as políticas exigidas para o perfil existem, aprovadas e com dono.
- **FAIL:** Três ou mais políticas exigidas ausentes, ou qualquer ausente em `P2`. PARTIAL: até duas ausentes em `P3`, ou todas presentes com alguma sem aprovação.
- **Gates:** G0, G1, G7
- **Referências:** NIST CSF 2.0 (GV.PO); ISO/IEC 27002:2022 (controles organizacionais)

#### GOV-005 — Ciclo de vida de políticas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda política existente.
- **Requisito:** Definir e aplicar ciclo de vida para políticas: elaboração, aprovação pelo aprovador de GOV-001/GOV-002, publicação ao público afetado, aceite/ciência registrado, revisão no máximo a cada 12 meses e após evento relevante (incidente Alto ou Crítico, mudança regulatória, mudança de arquitetura ou de perfil), histórico de versões e arquivamento das versões anteriores. Desvios da política seguem o processo de exceção de GOV-008.
- **Verificação:** ACT-1: para cada política, conferir data da última revisão (≤ 12 meses), histórico de versões e registro de ciência; verificar se houve evento relevante sem revisão posterior.
- **Evidência:** Histórico de versões e registro de ciência/publicação (E1).
- **PASS:** Todas as políticas revisadas há ≤ 12 meses (ou após o último evento relevante) com histórico e ciência registrados.
- **FAIL:** Política com revisão vencida (> 12 meses) ou sem registro de ciência. PARTIAL quando a revisão está vencida há ≤ 30 dias com data de renovação agendada (tolerância padrão, ajustável pela política da organização; a mesma de GOV-007).
- **Gates:** G7
- **Referências:** ISO/IEC 27001:2022 (informação documentada; melhoria contínua); NIST CSF 2.0 (GV.PO)

#### GOV-006 — Apetite e tolerância a risco definidos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda organização ou sistema avaliado.
- **Requisito:** Registrar o apetite de risco (nível geral que a organização aceita buscar) e a tolerância (limites operacionais), em termos mensuráveis que permitam decidir aceite: por exemplo, "nenhum risco Crítico aberto em produção; riscos Altos corrigidos em ≤ 30 dias (core §6) ou cobertos por `EXC-` com expiração ≤ 90 dias (core §9); perda máxima de dados aceitável definida em M15". Definir por escrito quem pode aceitar cada severidade, no mínimo conforme a tabela de autoridade de [risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco). Declaração de apetite é decisão humana.
- **Verificação:** ACT-1: ler o documento de apetite e tolerância; conferir que há limites mensuráveis e que a autoridade de aceite por severidade não é inferior à tabela do core.
- **Evidência:** Declaração de apetite e tolerância aprovada pelo executivo responsável (E1).
- **PASS:** Apetite e tolerância mensuráveis, aprovados, com autoridade de aceite ≥ tabela do core.
- **FAIL:** Ausência de declaração, declaração apenas qualitativa ("baixo risco") ou autoridade de aceite inferior à do core. PARTIAL quando há apetite mas sem limites por severidade.
- **Gates:** G0, G1
- **Referências:** NIST CSF 2.0 (GV.RM); NIST SP 800-30 Rev. 1 (tolerância e apetite); ISO/IEC 27001:2022 (critérios de aceitação de risco)

#### GOV-007 — Processo periódico de gestão de riscos com registro T04
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda organização ou sistema avaliado.
- **Requisito:** Operar processo de gestão de riscos que: identifica riscos (achados, modelagem de ameaças, incidentes, mudanças), pontua com o método de [risco-excecoes.md](../core/risco-excecoes.md), registra no [T04](../templates/T04-registro-riscos.md) com dono, tratamento (mitigar, evitar, transferir ou aceitar), prazo conforme o SLA do core e risco residual, e revisa o registro no mínimo trimestralmente em `P2`/`P3` e semestralmente em `P1`, além de após incidente ou mudança relevante. Não registrar risco residual como inexistente.
- **Verificação:** ACT-1: abrir o T04; conferir campos obrigatórios por risco, prazos coerentes com o SLA e data da última revisão dentro da periodicidade.
- **Evidência:** T04 preenchido e com data de revisão (E1); atas ou registro das revisões (E1).
- **PASS:** T04 existente, com todos os campos, revisado dentro da periodicidade do perfil e sem risco aberto com prazo vencido sem exceção.
- **FAIL:** Ausência de registro; riscos sem dono ou sem prazo; revisão vencida. PARTIAL quando o registro existe mas a revisão está vencida há ≤ 30 dias.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-30 Rev. 1; NIST CSF 2.0 (GV.RM, ID.RA); ISO/IEC 27001:2022 (avaliação e tratamento de riscos)

#### GOV-008 — Aceite de risco e exceções com autoridade e prazo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sempre que um requisito obrigatório não for atendido no prazo ou um risco for aceito.
- **Requisito:** Tratar toda exceção e todo aceite de risco por [T10](../templates/T10-registro-excecoes.md) e T04, aprovados por pessoa com a autoridade mínima da tabela de [risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco), com prazo de expiração dentro da duração máxima por severidade da seção 9 do core, controles compensatórios e plano de saída. Em `P2`/`P3`, aprovador diferente do solicitante. Em `P3`, o aceite de risco Alto/Crítico exige decisão de comitê com quórum e ata (core §8; ver GOV-C03 para o estatuto). Manter o painel de exceções vigentes e revisar as que vencem em até 30 dias. O agente redige a exceção; nunca aprova.
- **Verificação:** ACT-1: listar `EXC-` vigentes; conferir aprovador versus autoridade exigida, datas de aprovação e expiração, controles compensatórios e plano de saída; procurar achados vencidos sem `EXC-`.
- **Evidência:** T10 com aprovações nomeadas (E1); lista cruzada de achados vencidos versus exceções (E1).
- **PASS:** Toda exceção vigente cumpre os campos do core, com aprovador autorizado e dentro do prazo máximo; não há achado vencido sem exceção.
- **FAIL:** Aceite sem aprovador autorizado (inclusive Alto/Crítico em `P3` sem decisão do comitê), exceção expirada ainda em uso, ou achado vencido sem `EXC-`. PARTIAL quando o campo de plano de saída ou de controle compensatório falta em exceção de severidade Baixa ou Média.
- **Gates:** G0, G5, G7
- **Referências:** NIST CSF 2.0 (GV.RM); ISO/IEC 27001:2022 (aceitação de riscos residuais); NIST SP 800-30 Rev. 1

#### GOV-009 — Registro de obrigações regulatórias por jurisdição e setor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda organização ou sistema avaliado. Em `P1`, registro mínimo (dados pessoais, jurisdição dos usuários), validado pelo dono do sistema.
- **Requisito:** Manter registro de obrigações legais, regulatórias e contratuais aplicáveis, com colunas: norma, jurisdição, gatilho de aplicabilidade (setor, tipo de dado, localização de usuários ou operações), requisito relevante, dono, controle FORTRESS relacionado e status de validação jurídica. Candidatas a verificar, conforme o contexto: LGPD, Marco Civil da Internet, GDPR, NIS2, DORA, EU AI Act, PCI DSS e normas setoriais e contratuais; EU Cyber Resilience Act (REF-083; gatilho: produto com elementos digitais colocado no mercado da UE; notificações em vigor desde 2026-09-11); Res. CMN 4.893/2021 (REF-077; gatilho: instituição do Sistema Financeiro Nacional ou fornecedora dela); Res. CD/ANPD 15/2024 (REF-073; gatilho: tratamento de dados pessoais sujeito à LGPD, para comunicação de incidentes). Toda entrada permanece `NOT_TESTED` ou "hipótese" até validação por jurídico/compliance; em `P1`, o dono do sistema pode validar o registro mínimo, com a premissa "não validado por jurídico" e a limitação declarada no relatório; a validação jurídica é exigida em `P1` apenas para dado sensível, setor regulado ou transferência internacional. ⛔ PARE antes de afirmar a aplicabilidade de qualquer norma ao cliente.
- **Verificação:** ACT-1: ler T01, descrição de negócio e contratos fornecidos; propor o registro; conferir que cada entrada tem gatilho, dono e estado de validação jurídica.
- **Evidência:** Registro de obrigações com validação jurídica datada (E1); entradas sem validação marcadas como hipótese (E0 não conta como PASS).
- **PASS:** Registro existente, cada entrada com gatilho, dono e validação jurídica registrada (em `P1` sem dado sensível, setor regulado ou transferência internacional: validação pelo dono do sistema com a limitação declarada).
- **FAIL:** Sem registro. PARTIAL quando o registro existe, mas há entradas sem validação jurídica (estado `NOT_TESTED` nessas entradas).
- **Gates:** G0, G1, G7
- **Referências:** NIST CSF 2.0 (GV.OC); ISO/IEC 27001:2022 (requisitos legais e contratuais); LGPD (Lei 13.709/2018); GDPR (Regulamento (UE) 2016/679)

#### GOV-010 — Processo e responsabilidade do inventário de ativos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda organização ou sistema avaliado.
- **Requisito:** Definir dono do inventário de ativos e processo que o mantém atualizado: registro de novo ativo antes do uso em produção (aprovação de compra ou criação de recurso), atribuição de dono, criticidade e classificação de dados por ativo, revisão no mínimo semestral e baixa na desativação. Usar o [T02](../templates/T02-inventario-ativos.md) como formato. Descoberta técnica (varredura, listagem de contas *cloud*) é executada pelos módulos de domínio e reconciliada com o inventário; divergências viram achado.
- **Verificação:** ACT-1: ler o T02 e o procedimento; amostrar cinco ativos visíveis em outra fonte (conta *cloud*, repositório, DNS) a partir de export fornecido pelo responsável (ACT-1) ou de consulta somente leitura pelo agente com autorização registrada (ACT-2), e verificar presença e dono no inventário.
- **Evidência:** T02 com dono, criticidade e data de revisão (E1); amostra de reconciliação (E2).
- **PASS:** Dono e processo definidos, revisão dentro da periodicidade e todos os ativos da amostra inventariados com dono.
- **FAIL:** Sem dono do inventário, sem processo, ou ativo da amostra ausente. PARTIAL quando o inventário existe mas há ativos sem dono ou a revisão está vencida.
- **Gates:** G1, G7
- **Referências:** NIST CSF 2.0 (ID.AM); CIS Controls v8.1 (Controles 1 e 2); ISO/IEC 27002:2022 (inventário de ativos)

#### GOV-011 — Programa de segurança com roadmap, KPIs e KRIs
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações `P2` e `P3`. Em `P1`, recomenda-se lista priorizada de melhorias com datas.
- **Requisito:** Manter programa de segurança com roadmap de 12 meses priorizado por risco (itens ligados a `R-`, `F-` ou `REM-`), responsáveis, marcos e orçamento/recursos declarados, e um conjunto de indicadores com definição, fonte, meta e frequência. KPIs mínimos: percentual de achados Críticos/Altos tratados no prazo do SLA; idade média de achados abertos; cobertura de MFA em contas administrativas; cobertura do inventário; percentual de treinamento concluído. KRIs mínimos: exceções vigentes e vencidas; riscos acima da tolerância; incidentes por severidade.
- **Verificação:** ACT-1: ler roadmap e painel de indicadores; conferir que cada indicador tem fonte, meta e última medição dentro da frequência.
- **Evidência:** Roadmap e relatório de indicadores com datas (E1); fonte dos dados dos indicadores (E2 quando extraída de sistema).
- **PASS:** Roadmap vigente, indicadores mínimos definidos e medidos na frequência.
- **FAIL:** Sem roadmap ou sem indicadores. PARTIAL quando há indicadores sem meta ou sem medição recente.
- **Gates:** G1, G7
- **Referências:** NIST CSF 2.0 (GV.OV); NIST SP 800-55 (medição de segurança; verificar edição vigente); OWASP SAMM 2.x (Governança); ISO/IEC 27001:2022 (monitoramento e medição)

#### GOV-012 — Revisão pela direção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações `P2` e `P3`.
- **Requisito:** Realizar e registrar revisão do programa pela direção (executivo responsável) no mínimo semestralmente em `P3` e anualmente em `P2`, com pauta mínima: desempenho dos KPIs/KRIs, riscos acima da tolerância, exceções vigentes, incidentes relevantes, resultados de auditorias e testes (M20), mudanças regulatórias e recursos necessários; registrar decisões e ações com responsável e prazo.
- **Verificação:** ACT-1: ler a ata da última revisão; conferir data dentro da periodicidade, pauta mínima, participação do executivo responsável e ações atribuídas.
- **Evidência:** Ata assinada ou aprovada, com decisões e ações (E1).
- **PASS:** Ata dentro da periodicidade, pauta completa, ações com responsável e prazo.
- **FAIL:** Sem revisão registrada no período. PARTIAL quando a ata existe mas sem pauta mínima ou sem ações atribuídas.
- **Gates:** G7
- **Referências:** ISO/IEC 27001:2022 (análise crítica pela direção); NIST CSF 2.0 (GV.OV)

#### GOV-013 — Conscientização e treinamento por função
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda pessoa com acesso a sistemas ou dados da organização.
- **Requisito:** Prover treinamento de segurança na admissão (antes de acesso privilegiado, quando possível) e no mínimo anual, por função: todos (phishing, senhas/MFA, uso aceitável, reporte de incidente, dados pessoais); desenvolvedores (codificação segura, segredos, dependências); administradores/operação (acesso privilegiado, mudanças, resposta a incidentes); gestores e executivos (risco, aceite, comunicação de incidente); pessoal de suporte (verificação de identidade). Registrar conclusão por pessoa e tratar atrasos como indicador (GOV-011). Em `P1`, orientação escrita básica com ciência registrada é suficiente.
- **Verificação:** ACT-1: ler o plano de treinamento e os registros de conclusão; amostrar três pessoas com funções distintas e verificar conteúdo adequado à função e data dentro de 12 meses.
- **Evidência:** Plano por função e registros de conclusão (E1).
- **PASS:** Conteúdo por função definido e, na amostra, treinamento concluído nos últimos 12 meses (ou na admissão).
- **FAIL:** Sem treinamento ou sem registro. PARTIAL quando o conteúdo não é distinto por função ou a conclusão, medida sobre a mesma base do PASS (amostra), é incompleta em parte dela; a meta de conclusão da população (ex.: 90%) é indicador de GOV-011, padrão ajustável pela política.
- **Gates:** G1, G7
- **Referências:** NIST CSF 2.0 (PR.AT); CIS Controls v8.1 (Controle 14); ISO/IEC 27002:2022 (conscientização, educação e treinamento)

#### GOV-014 — Política de divulgação de vulnerabilidades (VDP) e security.txt
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com exposição à internet ou usuários externos. `NOT_APPLICABLE` somente sem exposição externa.
- **Requisito:** Publicar VDP com: escopo, canal de contato monitorado, compromisso de acusar recebimento em até 5 dias úteis (padrão ajustável pela política; sem prazo normativo) e de informar andamento, princípios de boa-fé (*safe harbor*) validados pelo jurídico (opcional em `P1` até haver validação jurídica), o que é proibido (DoS, acesso a dados de terceiros, engenharia social) e como reportar de forma criptografada se aplicável. Publicar `/.well-known/security.txt` conforme RFC 9116 com campos `Contact` e `Expires` (data futura, recomendado < 1 ano, RFC 9116 §2.5.5; renovada antes de expirar) e, quando existirem, `Policy`, `Encryption` e `Preferred-Languages`. Atribuir dono do canal e definir triagem usando o método do core. Em `P1`, o mínimo é `security.txt` com `Contact` e `Expires` e canal monitorado. O texto de *safe harbor* é decisão jurídica: ⛔ PARE antes de publicá-lo.
- **Verificação:** ACT-1: ler a VDP e o arquivo `security.txt`, conferir campos e `Expires`; ACT-2 (apenas em site próprio, com autorização registrada): requisitar `/.well-known/security.txt` por HTTPS e confirmar acessibilidade e conteúdo; verificar que a caixa de contato recebe mensagem de teste (envio por pessoa autorizada).
- **Evidência:** Texto da VDP aprovado (E1); captura do `security.txt` publicado com `Expires` válido (E2); registro do teste de recebimento do canal (E2).
- **PASS:** VDP publicada e aprovada; `security.txt` servido por HTTPS com `Contact` e `Expires` válidos; canal com dono e teste de recebimento bem-sucedido.
- **FAIL:** Ausência de canal; `security.txt` expirado ou inacessível; canal sem monitoramento. PARTIAL quando há contato mas sem VDP ou sem `Expires` válido.
- **Gates:** G5, G7
- **Referências:** RFC 9116 (security.txt); ISO/IEC 29147 (divulgação de vulnerabilidades; verificar edição); NIST CSF 2.0 (ID.RA); OWASP Cheat Sheet Series (Vulnerability Disclosure)

#### GOV-015 — Ligação com auditoria e acompanhamento de achados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações `P2` e `P3` com achados de auditoria, teste ou avaliação.
- **Requisito:** Registrar todo achado de auditoria, teste ou avaliação (interna, externa, cliente) como `F-` com dono e prazo conforme SLA do core, vinculá-lo ao risco do T04 e acompanhá-lo até `VERIFICADO` por reteste conforme o programa de M20. Manter calendário anual de auditorias e testes aprovado pela direção (GOV-012) e garantir que o auditor seja independente de quem implementou o controle.
- **Verificação:** ACT-1: cruzar o relatório de auditoria mais recente com o T04 e o plano de remediação; verificar vínculo, dono, prazo e estado de reteste; ler o calendário de auditorias.
- **Evidência:** Relatório de auditoria, T04 e T06 vinculados (E1); registro de reteste (E2).
- **PASS:** Todos os achados do último ciclo com `F-`, dono, prazo e vínculo com risco; os vencidos têm `EXC-`; calendário vigente.
- **FAIL:** Achados sem registro ou sem dono; sem calendário. PARTIAL quando os achados estão registrados, mas sem reteste planejado.
- **Gates:** G5, G7
- **Referências:** ISO/IEC 27001:2022 (auditoria interna e ações corretivas); NIST CSF 2.0 (GV.OV, ID.IM)

#### GOV-016 — Alegações de conformidade somente com base em auditoria
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer comunicação (site, contrato, questionário de cliente, relatório) que afirme aderência a norma, framework ou certificação.
- **Requisito:** Permitir afirmações de conformidade ou certificação apenas quando houver relatório/certificado emitido por entidade independente e competente, com escopo e validade citados; caso contrário, usar linguagem de alinhamento indicativo (ex.: "mapeado de forma indicativa ao NIST CSF 2.0; sem auditoria externa"). Inventariar alegações públicas e contratuais existentes e submetê-las a revisão jurídica. O agente da FORTRESS não declara conformidade nem emite parecer de certificação.
- **Verificação:** ACT-1: procurar no site, em materiais comerciais e em respostas a questionários as expressões "conforme", "certificado", "compliant" e "aderente"; comparar cada alegação com a evidência de auditoria.
- **Evidência:** Lista de alegações com evidência de suporte ou plano de correção (E1); certificados com escopo e validade (E1).
- **PASS:** Toda alegação possui evidência independente vigente ou foi reescrita como alinhamento indicativo.
- **FAIL:** Alegação sem suporte, certificado vencido, ou escopo da alegação maior que o auditado.
- **Gates:** G0, G7
- **Referências:** ISO/IEC 27001:2022 (certificação e escopo); NIST CSF 2.0 (perfis; não é certificação); legislação de publicidade e consumidor aplicável (validação jurídica)

## 5. Recomendações condicionais

#### GOV-C01 — ISMS alinhado à ISO/IEC 27001
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Exigência contratual, regulatória ou decisão estratégica de buscar certificação ISO/IEC 27001.
- **Requisito:** Estruturar um sistema de gestão (ISMS) com escopo, contexto, partes interessadas, política, objetivos, avaliação e tratamento de riscos, declaração de aplicabilidade (SoA), auditoria interna e análise crítica pela direção, reaproveitando T04, T10, T02 e os requisitos GOV-001 a GOV-016; declarar o ciclo de certificação como decisão da direção e contratar organismo certificador acreditado para a avaliação. Não declarar conformidade antes do certificado (GOV-016).
- **Verificação:** ACT-1: ler escopo do ISMS, SoA, plano de auditoria interna e ata de análise crítica; verificar vínculo entre riscos e controles da SoA.
- **Evidência:** Documentos do ISMS com versões e datas (E1).
- **PASS:** ISMS documentado com escopo, SoA, auditoria interna e análise crítica realizados no ciclo.
- **FAIL:** Alegação de alinhamento ao ISMS sem escopo, SoA ou auditoria interna.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27001:2022; ISO/IEC 27002:2022; ISO/IEC 27005 (gestão de riscos; verificar edição)

#### GOV-C02 — Simulação de phishing
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Organização com colaboradores, e-mail corporativo e decisão de executar campanhas de simulação.
- **Requisito:** Executar simulações de phishing somente com autorização formal (T12) assinada pelo executivo responsável, com aprovação prévia de RH e jurídico, aviso na política de uso aceitável, escopo e janela definidos, mensagens sem exploração de temas sensíveis (saúde, demissão, remuneração), tratamento de resultados de forma agregada (sem punição individual) e plano de treinamento para quem interage. ⛔ PARE: sem T12 e aprovação de RH/jurídico o agente não prepara nem dispara campanha.
- **Verificação:** ACT-1: ler T12, aprovação de RH/jurídico e relatório agregado; ACT-3 (somente com T12 aprovado): acompanhar a execução pela plataforma autorizada.
- **Evidência:** T12 e aprovações (E1); relatório agregado com taxa de interação e relatos (E2).
- **PASS:** Campanha executada com T12, aprovações e resultados agregados tratados em treinamento.
- **FAIL:** Campanha sem autorização, resultados individuais divulgados, ou temas vetados usados.
- **Gates:** G7
- **Referências:** NIST CSF 2.0 (PR.AT); NIST SP 800-115 (planejamento de testes técnicos); CIS Controls v8.1 (Controle 14)

#### GOV-C03 — Comitê de risco e segurança
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** `P3` (obrigatório na prática: o core §8 exige comitê para aceitar Alto/Crítico; não há opção de não adotar), ou organização com riscos Altos/Críticos aceitáveis somente por comitê.
- **Requisito:** Constituir comitê de risco e segurança com estatuto (membros, quórum, periodicidade mínima trimestral, alçadas), pauta padrão (riscos acima da tolerância, exceções Altas/Críticas, incidentes, indicadores) e atas arquivadas. O comitê aprova aceite de risco Alto/Crítico conforme [risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco).
- **Verificação:** ACT-1: ler estatuto e três últimas atas; conferir quórum, periodicidade e rastreio das decisões em T04/T10.
- **Evidência:** Estatuto e atas (E1).
- **PASS:** Comitê ativo, reuniões na periodicidade, decisões rastreadas.
- **FAIL:** Aceite Alto/Crítico em `P3` sem decisão do comitê, ou comitê sem estatuto, quórum ou atas.
- **Gates:** G1, G7
- **Referências:** NIST CSF 2.0 (GV.RM, GV.OV); ISO/IEC 27001:2022 (liderança)

#### GOV-C04 — Mapeamento indicativo a frameworks
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Clientes, reguladores ou direção pedem visão de aderência a NIST CSF 2.0, CIS Controls v8.1, ISO/IEC 27002 ou similares.
- **Requisito:** Produzir mapeamento entre requisitos da FORTRESS e controles do framework solicitado, marcando cada linha como indicativa, citando versão do framework e deixando explícito que não constitui avaliação de conformidade. Atualizar o mapeamento quando o framework mudar de versão.
- **Verificação:** ACT-1: conferir presença do aviso, da versão do framework e do estado (`PASS`/`PARTIAL`/`NOT_TESTED`) de cada requisito mapeado.
- **Evidência:** Documento de mapeamento com versão e data (E1).
- **PASS:** Mapeamento com aviso, versão e estados honestos.
- **FAIL:** Mapeamento que afirma conformidade ou omite requisitos `NOT_TESTED`.
- **Gates:** G7
- **Referências:** NIST CSF 2.0; CIS Controls v8.1; ISO/IEC 27002:2022

#### GOV-C05 — Plataforma GRC ou repositório central de governança
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Mais de 25 políticas, riscos ou exceções ativos, ou mais de uma equipe de produto.
- **Requisito:** Centralizar políticas, riscos, exceções, obrigações e indicadores em plataforma GRC ou repositório versionado com controle de acesso por papel, trilha de auditoria de alterações e exportação; mapear campos ao T04, T10 e T02. Registrar a decisão de não adotar quando o gatilho estiver presente.
- **Verificação:** ACT-1: inspecionar papéis de acesso, histórico de alterações e exportação do repositório.
- **Evidência:** Captura do controle de acesso e trilha de auditoria, sem dados sensíveis (E2).
- **PASS:** Repositório com acesso por papel, trilha e exportação, ou decisão registrada de não adotar.
- **FAIL:** Registros dispersos, sem versionamento nem trilha, com gatilho presente e sem decisão registrada.
- **Gates:** G7
- **Referências:** NIST CSF 2.0 (GV.PO); ISO/IEC 27001:2022 (informação documentada)

#### GOV-C06 — Programa de recompensa por vulnerabilidades
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** VDP operando há pelo menos 6 meses com triagem estável e orçamento aprovado para recompensas.
- **Requisito:** Antes de lançar recompensa pública ou privada, definir escopo, regras, valores, SLA de triagem, limites de teste (sem DoS nem acesso a dados reais de terceiros), revisão jurídica e plano de capacidade de correção. ⛔ PARE: lançamento exige aprovação do executivo responsável e jurídico.
- **Verificação:** ACT-1: ler regras, escopo, orçamento e métricas de triagem da VDP.
- **Evidência:** Regras aprovadas e métricas de triagem (E1).
- **PASS:** Regras e aprovações registradas, com capacidade de triagem e correção demonstrada.
- **FAIL:** Programa lançado sem VDP estável, sem escopo ou sem aprovação.
- **Gates:** G5, G7
- **Referências:** ISO/IEC 29147 (divulgação de vulnerabilidades; verificar edição); RFC 9116; NIST CSF 2.0 (ID.RA)

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Intake de governança (ACT-0/ACT-1, G0).** Preencher [T01](../templates/T01-intake-projeto.md): dono do sistema, executivo responsável, setor, jurisdições, tipos de dados e perfil proposto. Artefato: T01. Registrar premissas quando faltar informação (assumir `P2`).
2. **Nomear papéis (ACT-0, G0).** Propor papéis e RACI (GOV-001, GOV-002). ⛔ PARE: a nomeação do executivo responsável e do dono da segurança é decisão humana; aguardar confirmação por escrito.
3. **Definir políticas por perfil (ACT-0, G0/G1).** Redigir minutas conforme GOV-003/GOV-004, cada uma com dono, versão e data de revisão; referenciar módulos técnicos sem copiar controles. ⛔ PARE: aprovação das políticas é humana.
4. **Registrar obrigações (ACT-1, G0/G1).** Montar o registro de GOV-009 a partir do T01 e dos contratos; marcar tudo como hipótese. ⛔ PARE: validação jurídica antes de qualquer afirmação de aplicabilidade.
5. **Apetite e riscos iniciais (ACT-0, G1).** Propor apetite/tolerância (GOV-006) e abrir o [T04](../templates/T04-registro-riscos.md) com riscos da modelagem de ameaças (M02). ⛔ PARE: apetite e aceite de risco são decisões humanas.
6. **Inventário e dono (ACT-1, G1).** Abrir o [T02](../templates/T02-inventario-ativos.md), nomear dono do inventário e definir o gatilho de registro de novos ativos (GOV-010).
7. **Programa e treinamento (ACT-0, G1).** Montar roadmap, indicadores e plano de treinamento por função (GOV-011, GOV-013).
8. **VDP e security.txt (ACT-0, G5).** Redigir VDP e `security.txt` com `Expires` futuro e canal com dono (GOV-014); publicar apenas após aprovação jurídica e confirmação do canal. ⛔ PARE: a publicação em produção segue [autorizacao-mudancas.md](../core/autorizacao-mudancas.md) (ACT-6 com T07).
9. **Operação contínua (ACT-1, G7).** Agendar revisões: políticas (12 meses), T04 (trimestral em `P2`/`P3`), exceções (30 dias antes do vencimento), `security.txt` (antes de `Expires`), revisão pela direção (GOV-012).

### 6.2 Assess & Harden

1. **Descobrir papéis e documentos (ACT-1, G0).** Coletar políticas, organograma, atas, T04 ou planilha de riscos, lista de exceções e inventário existentes. Registrar o que não foi fornecido como `NOT_TESTED`.
2. **Avaliar GOV-001 a GOV-016 (ACT-1, G1).** Para cada requisito, atribuir estado (`PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED`) com força de evidência; documental pode ser `E1`. Artefato: [T05](../templates/T05-relatorio-auditoria.md).
3. **Reconciliar inventário (ACT-1/ACT-2, G1).** Comparar o inventário com fontes técnicas já exportadas ou autorizadas (contas *cloud*, DNS, repositórios). Consultas a sistemas vivos exigem autorização registrada (ACT-2). Divergências viram `F-`.
4. **Verificar `security.txt` (ACT-2, G5).** Somente em site próprio e com autorização registrada, checar a publicação, `Expires` e o canal.
5. **Pontuar e registrar riscos (ACT-0, G1).** Aplicar o método do core, registrar no T04, propor dono e prazo. ⛔ PARE: aceite e atribuição de dono são decisões humanas.
6. **Tratar exceções (ACT-0, G5).** Redigir `EXC-` para requisitos obrigatórios não cumpridos no prazo ([T10](../templates/T10-registro-excecoes.md)). ⛔ PARE: aprovação pela autoridade da tabela do core.
7. **Plano de remediação (ACT-0, G5).** Priorizar por risco no [T06](../templates/T06-plano-remediacao.md); incluir marcos de governança (papéis, políticas, treinamento) antes de controles técnicos custosos.
8. **Reteste e acompanhamento (ACT-1, G7).** Confirmar fechamento documental, marcar `VERIFICADO` com evidência e agendar a próxima revisão.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Registro de riscos | Planilha T04, Jira/Linear com campos de risco, módulos de risco de plataformas GRC | ACT-1 | Depende de dados fornecidos pelo cliente; não substitui validação humana |
| Plataformas GRC | Ferramentas de governança, risco e conformidade de mercado, repositórios documentais versionados (Git, wiki) | ACT-1 | Verificar controle de acesso e trilha; o agente não instala nem cria contas sem autorização |
| Gestão de políticas | Repositórios com aprovação por *pull request*, ferramentas de ciência/aceite de políticas | ACT-1 | Aprovação registrada em sistema vale como evidência documental |
| Treinamento | Plataformas LMS, relatórios de conclusão | ACT-1 | Dados individuais devem ser agregados nos relatórios (privacidade de trabalhadores) |
| Simulação de phishing | Plataformas de simulação | ACT-3 (com T12) | Exige T12, RH e jurídico (GOV-C02); resultados agregados |
| Verificação de security.txt | `curl` sobre HTTPS, validadores públicos do formato RFC 9116 | ACT-2 | Apenas sites próprios, poucas requisições; conferir `Expires` e assinatura quando houver |
| Inventário e reconciliação | Exportações de console *cloud*, CMDB, listas de domínios DNS | ACT-1/ACT-2 | Descoberta técnica pertence aos módulos de domínio |
| Acompanhamento de achados | T05/T06 em planilha, rastreadores de tarefas | ACT-1 | Garantir vínculo `F-`, `R-` e `EXC-` |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Designação de executivo responsável e dono da segurança | E1 | Documento assinado ou aprovado em sistema | Nomes pessoais só quando necessários; preferir cargos |
| RACI | E1 | Arquivo versionado | Sem dados pessoais além de cargo/nome profissional |
| Políticas aprovadas e índice | E1 | Exportação com versão, data e aprovador | Não incluir informações confidenciais de arquitetura nas versões compartilhadas |
| Declaração de apetite e tolerância | E1 | Documento aprovado pelo executivo | — |
| T04 com revisões | E1 | Exportação com datas | Referenciar evidências por `EV-`; sem segredos |
| T10 de exceções | E1 | Exportação com aprovações | Descrever controles compensatórios sem detalhes exploráveis |
| Registro de obrigações regulatórias | E1 | Planilha com validação jurídica datada | Marcar entradas sem validação como hipótese |
| Inventário e amostra de reconciliação | E1 (inventário); E2 (amostra) | T02 e consulta/exportação de fonte técnica | Redigir identificadores de contas e IPs internos |
| Roadmap e indicadores | E1 | Relatório com fonte dos dados | Indicadores agregados |
| Ata de revisão pela direção | E1 | Ata aprovada | Resumir decisões; omitir detalhes de incidente confidenciais |
| Registros de treinamento | E1 | Relatório do LMS | Agregar por função; não expor notas individuais |
| VDP e `security.txt` publicado | E1 (VDP); E2 (arquivo servido) | Captura da resposta HTTPS | O arquivo é público; não incluir contato pessoal |
| Teste de recebimento do canal | E2 | Registro de mensagem de teste e resposta | Sem conteúdo real de pesquisador |
| Lista de alegações de conformidade | E1 | Varredura em materiais públicos e questionários | Citar localização, não copiar documentos sigilosos |

## 9. Critérios PASS/FAIL

**Agregação.** Decisão do domínio e do gate: somente nos termos de [evidencias-estados.md](../core/evidencias-estados.md) §9.3 e do algoritmo de [gates.md](../core/gates.md) §2; este módulo não os redefine. Reportar a contagem por estado; GOV-001, GOV-003, GOV-007, GOV-008, GOV-014 e GOV-016 são os requisitos de maior impacto (orientação para priorização). Requisitos documentais aceitam `E1` para `PASS`; `NOT_TESTED` nunca vira `PASS` por inferência. Com `EXC-` vigente o estado do requisito permanece `FAIL` (ver core); o gate pode ser `APROVADO COM EXCEÇÕES`.

**Falhas que tipicamente são `Alto` ou `Crítico` neste domínio (orientação, não substituto da pontuação do core):**
- Aceite de risco Alto ou Crítico por pessoa sem autoridade (Alto).
- Ausência de executivo responsável ou de dono da segurança em `P2`/`P3` (Alto).
- Alegação pública de certificação ou conformidade sem auditoria (Alto, com risco jurídico).
- Obrigação regulatória com prazo legal ignorada, quando validada pelo jurídico (Alto; Crítico se houver exposição a sanção imediata e dados sensíveis).
- Ausência total de canal de divulgação de vulnerabilidades em sistema exposto (Médio; Alto em `P3`).
- Política desatualizada há mais de 24 meses (Médio).
- Treinamento inexistente para administradores com acesso privilegiado (Médio a Alto).

## 10. Exceções e escalonamento

**Pode ser excepcionado** (com T10, controles compensatórios e prazo): periodicidade de revisão de políticas e de treinamento por tempo limitado; ausência de comitê formal em `P2`; indicadores ainda sem fonte automatizada; ausência de ISMS (condicional).

**Não pode ser excepcionado:** falsificação de evidências ou datas; alegação de conformidade sem auditoria (GOV-016) enquanto a alegação estiver publicada; obrigações legais e regulatórias; aprovação por quem não tem a autoridade mínima do core; existência de pessoa dona do risco aceito.

**Quem aprova (papel):** autoridade mínima: tabela de [risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco) §8 (por severidade residual e perfil). Este módulo acrescenta: em `P2`/`P3`, aprovador diferente do solicitante e, em `P3`, decisão de comitê com ata para Alto/Crítico (GOV-008). Em `P1` com uma única pessoa, registrar "aceite sem segregação de funções".

**Escalonar quando:** exceção atingir o limite de renovações de `core/risco-excecoes.md` §9 (Crítico 1, Alto 2) ou for renovada sem progresso; risco acima da tolerância sem plano; descumprimento de prazo legal; conflito entre política e requisito contratual; indício de incidente relacionado a falha de governança. Escalonar para o executivo responsável e, em `P3`, para o comitê; envolver jurídico para temas regulatórios.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Publicar nova política | Política inexequível trava equipes ou gera exceções em massa | Piloto com equipe representativa; consulta aos donos; período de transição | Manter versão anterior em vigor; restaurar versão arquivada |
| Alterar alçadas de aceite de risco | Decisões represadas ou aceite sem autoridade | Delegação temporária registrada; substitutos | Reverter RACI para versão anterior registrada |
| Publicar `security.txt` e VDP | Aumento de relatos sem capacidade de triagem | Dimensionar triagem; resposta automática de recebimento; começar por VDP simples | Retirar o arquivo (ACT-6 com T07) mantendo canal de contato alternativo registrado |
| Lançar treinamento obrigatório | Fadiga, atraso de entregas | Treinamentos curtos por função; prazos escalonados | Suspender módulos específicos e reprogramar |
| Simulação de phishing | Dano à confiança, questões trabalhistas | T12, RH e jurídico, resultados agregados | Interromper a campanha pelo critério de parada do T12 |
| Centralizar registros em plataforma GRC | Perda de dados na migração; acesso excessivo | Migração por amostra; controle por papel; cópia do repositório anterior | Retomar o repositório anterior congelado |
| Consolidar inventário de ativos | Ativos desativados por engano ao "limpar" | Baixa só com aprovação do dono; quarentena antes de remover | Restaurar o registro e o ativo conforme T08 |

## 12. Exemplos seguros e anti-padrões

**Faça:** declarar apetite em termos mensuráveis.

```text
Apetite (exemplo): nenhum risco Crítico aberto em produção por mais de 7 dias;
riscos Altos aceitos somente pelo executivo responsável + dono da segurança,
com revisão em 90 dias; perda de dados aceitável conforme RPO definido em M15.
```

**Não faça:** "A empresa tem baixa tolerância a risco." (sem limites, impossível testar e decidir.)

**Faça:** `security.txt` mínimo e válido (exemplo com domínio fictício).

```text
Contact: mailto:security@example.com
Expires: 2027-06-30T23:59:59Z
Policy: https://example.com/security-policy
Preferred-Languages: pt-BR, en
Canonical: https://example.com/.well-known/security.txt
```

**Não faça:** `Expires` no passado, contato em caixa não monitorada, ou arquivo servido apenas por HTTP.

**Faça:** "Mapeado de forma indicativa ao NIST CSF 2.0; sem auditoria externa." **Não faça:** "Somos 100% conformes com ISO 27001." (alegação sem certificado e promessa absoluta.)

**Faça:** exceção com aprovador diferente do solicitante, expiração e plano de saída. **Não faça:** aceitar risco Alto por mensagem de chat sem registro T10/T04.

**Faça:** treinar por função e medir conclusão agregada. **Não faça:** treinamento genérico único anual sem registro nem conteúdo para quem opera produção.

**Faça:** tratar o registro de obrigações como hipótese até validação jurídica. **Não faça:** afirmar ao cliente "a LGPD não se aplica a vocês" sem parecer jurídico.

## 13. Exemplo de atuação do agente

**Usuário:** "Somos uma startup SaaS com 12 pessoas, atendemos clientes no Brasil e na Europa. Preciso de governança de segurança antes de fechar um contrato grande. Temos só uma política copiada da internet."

**Agente:** "Entendido. Vou trabalhar em `AH` para a governança existente e `SB` para o que falta. Premissa registrada: perfil `P2` (SaaS com clientes e dados pessoais; sem informação de setor regulado). Se houver cliente do setor financeiro ou saúde, o perfil sobe para `P3`. Esta é uma avaliação documental (`ACT-1`); não executo nada em sistemas vivos.

Resultado preliminar (documentos recebidos):

| Requisito | Estado | Evidência | Observação |
|---|---|---|---|
| GOV-001 Executivo e dono | `FAIL` | E1 | Política cita "equipe de TI", sem nomes |
| GOV-003 Política com dono | `FAIL` | E1 | Existe, mas sem dono, versão ou aprovador (critério FAIL: sem dono ou sem aprovação) |
| GOV-004 Conjunto mínimo | `FAIL` | E1 | Faltam acesso, incidentes, desenvolvimento seguro e classificação de dados |
| GOV-007 Gestão de riscos | `NOT_TESTED` | E0 | Planilha de riscos não fornecida |
| GOV-009 Obrigações | `NOT_TESTED` | E0 | LGPD e GDPR são hipóteses até validação jurídica |
| GOV-014 VDP e `security.txt` | `NOT_TESTED` | — | Não verifiquei o site; preciso de autorização para `ACT-2` |
| GOV-016 Alegações | `FAIL` | E1 | O site diz "em conformidade com ISO 27001"; alegação sem certificado (se o certificado puder existir e ainda não foi pedido, registrar `NOT_TESTED`) |

Artefatos produzidos: minuta de RACI, rascunho do T04 com cinco riscos iniciais e lista de documentos faltantes. A alegação "ISO 27001" é um risco jurídico: recomendo reescrever como alinhamento indicativo até existir certificado (GOV-016).

⛔ PARE — preciso de três decisões humanas antes de seguir: (1) quem será o executivo responsável e o dono da segurança (nomes ou cargos); (2) se o jurídico validará o registro de obrigações (LGPD e GDPR); (3) autorização por escrito para eu verificar, apenas em site próprio, o `security.txt` (`ACT-2`). Não vou assumir papéis nem declarar a organização conforme. Conferência de autoridade: qualquer aceite de risco Alto/Crítico ou exceção (`EXC-`) será redigido por mim e só vale com a aprovação nomeada da autoridade da tabela do core §8 (em `P2`, diretor/dono do negócio + liderança de segurança para Alto; executivo responsável + liderança de segurança para Crítico); não aceito autodeclaração de que a aprovação existe."

## 14. Referências oficiais

IDs REF-NNN do registro central ([REFERENCIAS.md](../references/REFERENCIAS.md)); o estado de verificação consta apenas lá.

- NIST Cybersecurity Framework 2.0 (CSWP 29) — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Estrutura da função Govern (GV) e base dos requisitos GOV-001 a GOV-016.
- NIST SP 800-30 Rev. 1, Guide for Conducting Risk Assessments — NIST — https://csrc.nist.gov/pubs/sp/800/30/r1/final — registro: REF-021. Processo de avaliação de risco (GOV-006, GOV-007).
- ISO/IEC 27001:2022 (+ Amd 1:2024) — ISO/IEC — https://www.iso.org/standard/27001 — registro: REF-052. Requisitos de ISMS (GOV-C01); citar seções, não reproduzir texto.
- ISO/IEC 27002:2022 — ISO/IEC — https://www.iso.org/standard/75652.html — registro: REF-053. Controles organizacionais e de pessoas (GOV-004, GOV-013).
- CIS Critical Security Controls v8.1 — Center for Internet Security — https://www.cisecurity.org/controls — registro: REF-046. Controles 1, 2 e 14 (inventário, conscientização).
- OWASP SAMM 2.x — OWASP — https://owaspsamm.org/ — registro: REF-045. Modelo de maturidade de governança (GOV-011).
- RFC 9116, A File Format to Aid in Security Vulnerability Disclosure (security.txt) — IETF — https://www.rfc-editor.org/rfc/rfc9116 — registro: REF-070. Formato e campos de `security.txt` (GOV-014).
- LGPD, Lei 13.709/2018 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — registro: REF-072. Obrigações para o registro regulatório (GOV-009); validar com jurídico.
- Marco Civil da Internet, Lei 12.965/2014 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm — registro: REF-076. Obrigações de guarda de registros (GOV-009).
- GDPR, Regulamento (UE) 2016/679 — União Europeia — https://eur-lex.europa.eu/eli/reg/2016/679/oj — registro: REF-078. Obrigações para operações com a UE (GOV-009).
- NIS2, Diretiva (UE) 2022/2555 — União Europeia — https://eur-lex.europa.eu/eli/dir/2022/2555/oj — registro: REF-079. Governança e gestão de risco de entidades essenciais e importantes (GOV-009).
- DORA, Regulamento (UE) 2022/2554 — União Europeia — https://eur-lex.europa.eu/eli/reg/2022/2554/oj — registro: REF-080. Resiliência operacional no setor financeiro da UE (GOV-009).
- EU AI Act, Regulamento (UE) 2024/1689 — União Europeia — https://eur-lex.europa.eu/eli/reg/2024/1689/oj — registro: REF-081. Obrigações de IA, tratadas em M18 (GOV-009).
- ISO/IEC 29147, Vulnerability disclosure — ISO/IEC — https://www.iso.org/ — registro: REF-086. Prática de recebimento e divulgação de vulnerabilidades (GOV-014, GOV-C06); verificar edição.
- NIST SP 800-55 (medição de segurança) e ISO/IEC 27005 (gestão de riscos) — NIST/ISO — https://csrc.nist.gov/ ; https://www.iso.org/ — registro: REF-087. Apoio a indicadores e riscos (GOV-011, GOV-C01); verificar edições.
- PCI DSS v4.0.1 — PCI Security Standards Council — https://www.pcisecuritystandards.org/ — registro: REF-084. Obrigação contratual em pagamentos com cartão (GOV-009).

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M02 — Modelagem de ameaças | Fornece riscos e ameaças que alimentam o T04; recebe o apetite de risco | GOV-006, GOV-007 |
| M03/M04 — Identidade e PAM | Aplicam políticas de acesso e revisão de acessos; M04 trata segregação de funções e *insider risk* | GOV-004, GOV-002 |
| M07 — Dados, criptografia e segredos | Dono da classificação técnica e inventário de dados; GOV define o processo e o dono do inventário | GOV-010, GOV-004 |
| M14 — Logging, detecção e resposta | Dono da resposta a incidentes; GOV exige política, papéis e alçadas de comunicação | GOV-002, GOV-004 |
| M15 — Backup e continuidade | Define RPO/RTO usados na tolerância de risco | GOV-006 |
| M16 — Privacidade | Dono de bases legais, RIPD e incidentes de dados pessoais; GOV registra obrigações e papéis | GOV-009, GOV-002 |
| M17 — Terceiros e fornecedores | Dono de *due diligence* e contratos; GOV exige política de fornecedores e donos de risco | GOV-004, GOV-007 |
| M18 — IA/LLM e agentes | Dono da governança específica de IA; GOV oferece o processo geral de risco e exceção | GOV-007, GOV-008 |
| M20 — Testes e auditoria | Dono do programa de auditoria e evidências; GOV cuida do acompanhamento de achados e da independência | GOV-015, GOV-016 |
| M12/M13 — DevSecOps e cadeia de suprimentos | Dono das práticas técnicas que a política de desenvolvimento seguro exige | GOV-004 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Privacy & Compliance | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-B (RB-001, RB-002, RB-004, RB-006, RB-008 a RB-017) |
