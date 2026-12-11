# M16 — Privacidade e proteção de dados

| Campo | Valor |
|---|---|
| ID | M16 |
| Código de requisitos | PRV |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Privacy & Compliance |
| Autor | Subagente Privacy & Compliance (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Privacidade por concepção e por padrão, LINDDUN, bases legais, finalidade e minimização, transparência, registro de operações de tratamento, RIPD/DPIA, direitos dos titulares, consentimento e cookies, retenção e eliminação, transferências internacionais, encarregado/DPO, incidentes com dados pessoais, crianças e adolescentes, dados sensíveis, privacidade em logs, testes e IA |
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

**Aviso.** A FORTRESS não é aconselhamento jurídico. Este módulo organiza controles e evidências de privacidade; interpretações legais, escolha de base legal, prazos aplicáveis, comunicação a autoridades e a titulares e redação de avisos e contratos devem ser validados com o jurídico e o encarregado/DPO. Artigos de lei são citados quando há segurança sobre a referência; prazos e obrigações **dependem da jurisdição, do setor e do porte** e devem ser confirmados.

**Objetivo.** Garantir que dados pessoais sejam tratados com finalidade, base legal, minimização, transparência, segurança e ciclo de vida definidos, que os direitos dos titulares possam ser atendidos nos prazos legais e que incidentes com dados pessoais sejam comunicados conforme a lei. Alinha-se de forma indicativa à LGPD (Lei 13.709/2018), ao GDPR (Regulamento (UE) 2016/679) e ao NIST Privacy Framework 1.0.

**Cobre:** privacy by design/default e modelagem de ameaças de privacidade (LINDDUN); bases legais (LGPD arts. 7 e 11; GDPR arts. 6 e 9); finalidade, necessidade/minimização, transparência; registro das operações de tratamento; gatilhos e conteúdo mínimo de RIPD/DPIA; direitos dos titulares; consentimento e *cookies*/rastreadores; retenção e eliminação; anonimização e pseudonimização (decisão e risco de reidentificação); transferências internacionais; encarregado/DPO; processo de comunicação de incidentes com dados pessoais; dados de crianças e adolescentes; dados sensíveis; privacidade em *logs*, telemetria e *analytics*, em ambientes de teste e em IA; requisitos de privacidade nos contratos com operadores.

**Não cobre (módulo dono):**
- Técnicas de anonimização, pseudonimização, tokenização, mascaramento e criptografia: M07.
- Resposta técnica, contenção, forense e notificações técnicas de incidentes: M14 (aqui, o prazo legal e o conteúdo da comunicação).
- *Due diligence* e cláusulas contratuais com fornecedores e subprocessadores: M17 (aqui, os requisitos de privacidade que o contrato precisa conter).
- Controles de aplicações LLM e agentes: M18 (aqui, base legal e minimização aplicadas à IA).
- Dados de teste e programa de testes: M20 (aqui, a restrição ao uso de dados pessoais reais).
- Governança, papéis e registro geral de obrigações regulatórias: M01.
- Modelagem de ameaças geral: M02.

**Sistemas abrangidos:** qualquer sistema que trate dado pessoal de clientes, usuários, colaboradores, candidatos, parceiros ou visitantes de site/aplicativo.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Tratamento sem base legal ou finalidade (LINDDUN: Non-compliance) | Dados coletados para cadastro reutilizados para marketing sem base | Sanção, nulidade do tratamento, perda de confiança | PRV-002, PRV-003, PRV-004 |
| Coleta excessiva (LINDDUN: Data disclosure) | Formulário pede CPF e data de nascimento sem necessidade | Maior impacto em vazamento; descumprimento do princípio da necessidade | PRV-003, PRV-001 |
| Vinculação e identificação (LINDDUN: Linking, Identifying) | Reidentificação por combinação de IDs de *analytics* e e-mail | Rastreamento não consentido; perfis | PRV-001, PRV-012, PRV-C02 |
| Não atendimento de direitos | Pedido de acesso/exclusão sem resposta no prazo | Reclamação à autoridade; sanção | PRV-007, PRV-008 |
| Consentimento inválido (LINDDUN: Non-compliance) | Caixa pré-marcada, consentimento agrupado, sem revogação | Tratamento ilícito; invalidação da base | PRV-009, PRV-010 |
| Retenção indefinida | Dados de contas encerradas mantidos por anos | Superfície de vazamento maior; descumprimento do término do tratamento | PRV-011 |
| Transferência internacional irregular | Envio de dados a provedor no exterior sem mecanismo válido | Sanção; suspensão do fluxo | PRV-013 |
| Incidente sem comunicação tempestiva | Vazamento de dados notado e não comunicado a autoridade/titulares quando exigido | Sanção; dano ao titular agravado | PRV-015, PRV-016 |
| Dados de crianças e sensíveis tratados sem salvaguardas | App infantil com *analytics* publicitário | Dano severo, vedações legais | PRV-017, PRV-018 |
| Dados pessoais em *logs*, testes e IA | CPF em *log* de depuração; cópia de produção em homologação; prompt com dados pessoais enviado a LLM externo | Exposição por superfície secundária (ATT&CK: Collection) | PRV-019, PRV-020, PRV-021 |
| Operador sem obrigações contratuais | Fornecedor SaaS trata dados sem contrato com cláusulas de proteção | Responsabilidade solidária; ausência de controle | PRV-014 |

## 3. Critérios de aplicabilidade

**Aplica-se** sempre que há dado pessoal (inclusive e-mail de login, IP e identificadores de dispositivo em contexto que permita identificar pessoa). Um sistema sem qualquer dado pessoal (ex.: ferramenta local que não coleta nada, sem telemetria) pode ser `NOT_APPLICABLE` com justificativa factual (inventário de dados mostrando ausência de dado pessoal, inclusive em *logs* e *analytics*).

**Quando o perfil muda a profundidade:**

| Perfil | Profundidade |
|---|---|
| `P1` | Aviso de privacidade, base legal e finalidade registradas, minimização, canal para titulares, retenção simples, regra de incidente. RoPA em tabela simples; RIPD só se houver gatilho |
| `P2` | RoPA completo, processo de direitos com prazo e registro, consentimento granular, contratos com operadores, RIPD por gatilho, política de retenção por categoria |
| `P3` | Tudo anterior, mais LINDDUN em sistemas de alto risco, RIPD/DPIA sistemático, encarregado/DPO formal e independente de conflito, auditoria periódica de privacidade, testes de direitos e de exclusão ponta a ponta |

**Regra do maior rigor:** operações com dados sensíveis, de crianças e adolescentes, em larga escala ou com decisão automatizada são tratadas como `P3` para este módulo, mesmo em sistema `P2`.

**Jurisdição.** Obrigações dependem de onde estão os titulares e de onde ocorre o tratamento (LGPD: arts. 3 e 4 tratam do âmbito; GDPR: art. 3). O agente consulta o registro de obrigações (M01) e marca qualquer inferência jurídica como hipótese até validação.

## 4. Requisitos obrigatórios

#### PRV-001 — Privacidade por concepção e por padrão com LINDDUN
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Novo sistema, nova funcionalidade ou mudança que colete, use ou compartilhe dado pessoal.
- **Requisito:** Incluir revisão de privacidade no desenho: listar dados, fluxos e finalidades; aplicar LINDDUN (vinculação, identificação, não repúdio, detecção, divulgação de dados, desconhecimento/não intervenção e não conformidade) sobre o diagrama de fluxo de dados (M02) ao menos para fluxos novos em `P2`/`P3`; definir configurações padrão com o mínimo de coleta, compartilhamento e visibilidade (privacy by default) e registrar as decisões e os riscos de privacidade no [T04](../templates/T04-registro-riscos.md). Em `P1`, uma checklist de uma página equivale à análise.
- **Verificação:** ACT-1: ler o diagrama de fluxo de dados, a análise LINDDUN ou checklist e o T04; inspecionar as configurações padrão de conta nova (campos opcionais desmarcados, perfil não público).
- **Evidência:** Análise LINDDUN/checklist datada e ligada ao T04 (E1); captura da configuração padrão em ambiente de teste (E2).
- **PASS:** Existe análise por funcionalidade com dado pessoal, riscos no T04 com dono, e padrões configurados para o mínimo.
- **FAIL:** Funcionalidade nova com dado pessoal sem análise, ou padrões que ativam coleta/compartilhamento opcional. PARTIAL quando a análise existe mas não cobre todos os fluxos.
- **Gates:** G1, G5
- **Referências:** GDPR art. 25 (proteção desde a concepção e por padrão); LGPD art. 46 §2º (segurança desde a concepção); LINDDUN (metodologia); NIST Privacy Framework 1.0 (Identify-P, Control-P)

#### PRV-002 — Bases legais e finalidade por operação de tratamento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda operação de tratamento de dado pessoal.
- **Requisito:** Registrar, para cada finalidade, a base legal escolhida (LGPD art. 7 para dados pessoais; art. 11 para dados sensíveis; GDPR art. 6 e, para categorias especiais, art. 9), a justificativa, o responsável e o aviso ao titular correspondente. Para legítimo interesse, registrar o teste de balanceamento (finalidade, necessidade, expectativa do titular, salvaguardas). A escolha da base é decisão jurídica e do negócio: o agente propõe e documenta, nunca decide. ⛔ PARE antes de fixar a base legal de qualquer finalidade.
- **Verificação:** ACT-1: ler o registro de operações (PRV-005) e conferir, por finalidade, base, justificativa e aprovador; cruzar com o aviso de privacidade e com os fluxos do diagrama de dados.
- **Evidência:** Registro de bases legais aprovado pelo jurídico/encarregado (E1); teste de legítimo interesse quando usado (E1).
- **PASS:** Todas as finalidades têm base, justificativa e aprovação registrada; sensíveis seguem art. 11 / art. 9.
- **FAIL:** Finalidade sem base ou com base inadequada identificada pelo jurídico; reutilização de dados para nova finalidade sem nova análise. PARTIAL quando há base sem aprovação formal.
- **Gates:** G0, G1, G7
- **Referências:** LGPD arts. 6, 7 e 11; GDPR arts. 5, 6 e 9; NIST Privacy Framework 1.0 (Identify-P)

#### PRV-003 — Necessidade e minimização de dados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo formulário, API, evento, integração e tabela que coleta ou armazena dado pessoal.
- **Requisito:** Justificar cada campo de dado pessoal coletado com a finalidade registrada em PRV-002; remover ou tornar opcional o campo sem justificativa; limitar o compartilhamento ao necessário; preferir dados agregados, derivados ou pseudonimizados (técnica em M07) quando a finalidade permitir; impedir que campos livres recebam dados pessoais desnecessários (orientação ao usuário e validação).
- **Verificação:** ACT-1: comparar o esquema de dados e os formulários com o registro de finalidades; listar campos sem justificativa; ACT-2 (autorização registrada, ambiente de teste ou próprio): observar os campos enviados nas requisições de cadastro.
- **Evidência:** Matriz campo-finalidade (E1); lista de campos removidos ou tornados opcionais (E2).
- **PASS:** Cada campo tem finalidade registrada; nenhum campo injustificado permanece.
- **FAIL:** Campo coletado sem finalidade, ou compartilhado com terceiro além do necessário. PARTIAL quando há justificativa genérica para campos específicos.
- **Gates:** G1, G5
- **Referências:** LGPD art. 6 (necessidade, finalidade, adequação); GDPR art. 5(1)(c) (minimização); NIST Privacy Framework 1.0 (Control-P)

#### PRV-004 — Transparência: aviso de privacidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema que trate dado pessoal de titulares externos ou internos.
- **Requisito:** Publicar aviso de privacidade em linguagem clara, acessível antes ou no momento da coleta, contendo: identidade e contato do controlador, contato do encarregado/DPO (PRV-014), finalidades e bases legais, categorias de dados, compartilhamentos e destinatários, transferências internacionais, prazo ou critério de retenção, direitos e como exercê-los, e consequências de não fornecer dados quando aplicável; manter versão datada e histórico. O texto é validado pelo jurídico. ⛔ PARE antes de publicar o aviso.
- **Verificação:** ACT-1: ler o aviso e comparar com o registro de operações (PRV-005); ACT-2 (site próprio, autorização registrada): confirmar a acessibilidade do aviso a partir do formulário de coleta e do rodapé.
- **Evidência:** Aviso vigente com data e histórico (E1); captura do ponto de acesso na coleta (E2).
- **PASS:** Aviso completo, coerente com o registro e acessível antes da coleta.
- **FAIL:** Aviso ausente, genérico ou contraditório com as operações reais (ex.: omite um compartilhamento). PARTIAL quando faltam itens obrigatórios menores.
- **Gates:** G0, G5, G7
- **Referências:** LGPD arts. 6 (transparência), 9 e 23 (se poder público); GDPR arts. 12 a 14

#### PRV-005 — Registro das operações de tratamento (RoPA)
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo controlador e operador que trate dado pessoal. Em `P1`, versão simplificada de profundidade. Dispensas legais para agentes de pequeno porte dependem da qualificação legal, validada pelo jurídico, e não do perfil `P1` (a confirmar com jurídico/encarregado).
- **Requisito:** Manter registro das operações com no mínimo: finalidade, base legal, categorias de titulares e de dados (incluindo sensíveis e de menores), origem, sistemas e ativos (`A-` do T02), destinatários e operadores, transferências internacionais e mecanismo, prazo de retenção, medidas de segurança (referência a controles) e dono. Atualizar a cada mudança relevante e revisar no mínimo anualmente (semestralmente em `P3`). O registro das operações é exigido pela LGPD (art. 37) e pelo GDPR (art. 30, com hipóteses de dispensa que dependem do porte e do risco).
- **Verificação:** ACT-1: ler o RoPA; amostrar três sistemas do inventário de ativos (M01) que tratam dados pessoais e verificar se constam; conferir campos obrigatórios e data de revisão.
- **Evidência:** RoPA com versão, dono e data de revisão (E1); amostra de reconciliação com T02 (E1).
- **PASS:** RoPA com campos mínimos, revisado no período e com todos os sistemas da amostra presentes.
- **FAIL:** Sem registro, ou sistema com dado pessoal ausente. PARTIAL quando faltam campos (ex.: retenção ou transferência) ou a revisão está vencida em até 90 dias.
- **Gates:** G1, G7
- **Referências:** LGPD art. 37; GDPR art. 30; NIST Privacy Framework 1.0 (Identify-P)

#### PRV-006 — RIPD/DPIA: gatilhos e conteúdo mínimo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Operação com algum gatilho: dados sensíveis em escala, dados de crianças e adolescentes, decisão automatizada com efeito relevante, monitoramento sistemático, uso de tecnologia nova ou IA com dado pessoal, cruzamento de bases em larga escala, ou legítimo interesse de alto impacto. Em `P1`, aplicar se algum gatilho estiver presente (regra do maior rigor: gatilho presente leva a profundidade de `P3` neste requisito).
- **Requisito:** Elaborar relatório de impacto (RIPD, LGPD art. 38; DPIA, GDPR art. 35) antes do início da operação com: descrição das operações e finalidades, necessidade e proporcionalidade, riscos aos titulares (impacto sobre direitos e liberdades, não só risco à organização), medidas e salvaguardas, parecer do encarregado/DPO e decisão registrada de prosseguir, mitigar ou abandonar. Reavaliar quando houver mudança relevante. A autoridade pode solicitar o RIPD (ANPD) e, no GDPR, certos casos exigem consulta prévia (art. 36). ⛔ PARE: a decisão de prosseguir com risco residual alto é humana (executivo, com parecer do encarregado/DPO).
- **Verificação:** ACT-1: aplicar a lista de gatilhos ao RoPA; para cada operação com gatilho, localizar o RIPD/DPIA e conferir conteúdo mínimo, data anterior ao início da operação e parecer do encarregado.
- **Evidência:** RIPD/DPIA aprovado com parecer (E1); mapeamento gatilhos-operações (E1).
- **PASS:** Toda operação com gatilho tem RIPD/DPIA completo e aprovado antes da operação.
- **FAIL:** Operação com gatilho sem RIPD/DPIA, ou RIPD posterior ao início. PARTIAL quando o RIPD existe mas sem avaliação de riscos aos titulares ou sem parecer.
- **Gates:** G1, G5
- **Referências:** LGPD arts. 5 (XVII), 10 §3º e 38; GDPR arts. 35 e 36; NIST Privacy Framework 1.0 (Govern-P)

#### PRV-007 — Processo de atendimento a direitos dos titulares
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo controlador de dados pessoais.
- **Requisito:** Operar canal público e processo documentado para receber e atender direitos dos titulares: confirmação de existência de tratamento, acesso, correção, anonimização/bloqueio/eliminação, portabilidade, informação sobre compartilhamento, informação sobre a possibilidade de não consentir, revogação do consentimento e revisão de decisões automatizadas (LGPD arts. 18, 19 e 20); no GDPR, direitos dos arts. 12 a 22. Definir: verificação de identidade proporcional, prazos internos menores que o prazo legal, responsável, registro do pedido e da resposta (sem guardar dados desnecessários), e hipóteses de recusa fundamentada. Os prazos legais **dependem da jurisdição**: na LGPD, a confirmação e o acesso em formato simplificado são imediatos e a declaração completa em até 15 dias (art. 19), e regulamentos da ANPD podem detalhar outros prazos; no GDPR, em geral um mês, prorrogável nos termos do art. 12(3). Confirmar com o jurídico.
- **Verificação:** ACT-1: ler o procedimento, o canal e o registro de pedidos; amostrar cinco pedidos e comparar datas de recebimento e resposta com o prazo adotado; ACT-3 (com T12, em homologação ou conta de teste): submeter pedido de acesso de uma conta fictícia e acompanhar o fluxo até a resposta.
- **Evidência:** Procedimento aprovado (E1); registro de pedidos com datas (E1); teste de ponta a ponta com conta fictícia (E3).
- **PASS:** Canal e procedimento existem, o prazo interno respeita o legal, e os pedidos da amostra foram atendidos no prazo ou justificados.
- **FAIL:** Sem canal; pedido sem resposta no prazo; identidade exigida de forma desproporcional. PARTIAL quando o procedimento existe sem registro de pedidos ou sem teste.
- **Gates:** G1, G5, G7
- **Referências:** LGPD arts. 17 a 22; GDPR arts. 12 a 22; NIST Privacy Framework 1.0 (Communicate-P)

#### PRV-008 — Execução técnica dos direitos: localizar, exportar, corrigir e excluir
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas com contas ou perfis de titulares e dados distribuídos em mais de um armazenamento (bancos, caches, *logs*, *backups*, fornecedores).
- **Requisito:** Mapear onde o dado de um titular reside (incluindo operadores e cópias) e implementar procedimentos para exportar em formato estruturado, corrigir e eliminar ou anonimizar nos prazos de PRV-007; documentar as exceções de eliminação (obrigação legal ou regulatória, exercício regular de direitos) e a estratégia para *backups* (expiração por ciclo; marcação para não restaurar dado eliminado). Garantir que a eliminação alcance os operadores (M17).
- **Verificação:** ACT-1: ler o mapa de dados por titular e os procedimentos; ACT-3 (com T12, em homologação com conta fictícia): executar exclusão e verificar ausência do identificador no banco, no *cache*, no índice de busca e nos *logs* de aplicação; confirmar a evidência da propagação aos operadores.
- **Evidência:** Mapa de localização de dados por titular (E1); resultado do teste de exclusão com consultas negativas (E3).
- **PASS:** Procedimentos técnicos existem, o teste de exclusão remove ou anonimiza o dado em todos os armazenamentos mapeados e os operadores confirmaram.
- **FAIL:** Dado do titular permanece em armazenamento mapeado após a exclusão sem justificativa legal; sem procedimento de exportação. PARTIAL quando a exclusão cobre o banco principal mas não caches, índices ou operadores.
- **Gates:** G5, G7
- **Referências:** LGPD arts. 16 e 18; GDPR arts. 15, 16, 17 e 20; NIST Privacy Framework 1.0 (Control-P)

#### PRV-009 — Consentimento granular, informado e revogável
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer finalidade cuja base legal seja consentimento.
- **Requisito:** Coletar consentimento livre, informado e inequívoco, por finalidade (sem agrupamento nem caixa pré-marcada), com ação afirmativa do titular, texto claro sobre a finalidade e fácil revogação (tão simples quanto conceder); registrar prova do consentimento (identificador do titular, versão do texto, finalidades, data/hora UTC, canal) e da revogação; interromper o tratamento baseado em consentimento ao revogar. Para consentimento de sensíveis e de crianças aplicam-se regras reforçadas (PRV-017, PRV-018). Não condicionar a prestação do serviço a consentimento desnecessário.
- **Verificação:** ACT-1: ler o texto de consentimento, o modelo de registro e o fluxo de revogação; ACT-3 (com T12, em homologação): conceder consentimento a uma finalidade, verificar o registro, revogar e confirmar que o tratamento cessa e o registro da revogação existe.
- **Evidência:** Texto e versões do consentimento (E1); registro de consentimento e de revogação em ambiente de teste (E3).
- **PASS:** Granularidade por finalidade, ação afirmativa, prova registrada e revogação efetiva comprovada.
- **FAIL:** Caixa pré-marcada, consentimento agrupado, ausência de prova ou revogação inoperante. PARTIAL quando a revogação existe mas é mais difícil que a concessão.
- **Gates:** G1, G5, G7
- **Referências:** LGPD arts. 5 (XII), 8 e 9; GDPR arts. 4(11), 6(1)(a), 7 e 8

#### PRV-010 — Cookies e rastreadores
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sites e aplicativos que usam cookies, SDKs, *pixels* ou identificadores de dispositivo.
- **Requisito:** Inventariar todos os cookies e rastreadores por categoria (estritamente necessários, funcionais, desempenho/analytics, publicidade), finalidade, duração e terceiro; bloquear os não essenciais até o consentimento quando exigido pela jurisdição e pela base legal; oferecer escolha por categoria com rejeição tão fácil quanto aceitação; refletir o inventário no aviso/política de cookies; revisar o inventário a cada nova integração e no mínimo semestralmente. A obrigatoriedade de consentimento para cookies depende da jurisdição (ex.: regras de e-Privacy na UE; no Brasil, a base legal escolhida e orientações da ANPD).
- **Verificação:** ACT-2 (apenas em site próprio, com autorização registrada): carregar páginas em navegador limpo antes de qualquer escolha, listar cookies e requisições a terceiros e comparar com o inventário; repetir após recusar e após aceitar.
- **Evidência:** Inventário de cookies (E1); captura de cookies e destinos de rede antes e depois da escolha, sem valores de identificadores (E2); teste negativo: com recusa, nenhum rastreador não essencial é carregado (E3).
- **PASS:** Inventário completo; antes do consentimento e após a recusa, apenas rastreadores necessários são carregados quando a jurisdição exige consentimento.
- **FAIL:** Rastreador não essencial carregado antes do consentimento ou após recusa; categoria no aviso diferente da real. PARTIAL quando o inventário está incompleto.
- **Gates:** G5, G7
- **Referências:** Directiva 2002/58/CE art. 5(3) (e-Privacy; validar transposição nacional); GDPR arts. 6 e 7; LGPD arts. 7 e 8; orientações da ANPD sobre cookies (verificar edição)

#### PRV-011 — Retenção e eliminação de dados pessoais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo dado pessoal armazenado.
- **Requisito:** Definir prazos de retenção por categoria de dado e finalidade, com base na finalidade cumprida ou em obrigação legal/regulatória (ex.: guarda de registros de acesso conforme o Marco Civil, a validar), e implementar eliminação ou anonimização automatizada ou rotineira ao fim do prazo; tratar contas inativas; registrar execuções e exceções (como obrigação legal ou retenção para defesa em processo). Incluir *backups*, *logs*, dados em operadores e cópias analíticas. A LGPD (arts. 15 e 16) trata do término do tratamento e da eliminação; o GDPR (art. 5(1)(e)) limita a conservação. Sanitização de mídia é tratada em M07.
- **Verificação:** ACT-1: ler a política de retenção e comparar com o RoPA; ACT-2 (somente leitura, em ambiente autorizado): consultar a contagem de registros com idade superior ao prazo de retenção em uma tabela amostrada.
- **Evidência:** Política de retenção aprovada (E1); consulta de contagem de registros vencidos (E2); registro de execução da rotina de eliminação (E2).
- **PASS:** Prazos definidos por categoria e dados vencidos eliminados ou anonimizados dentro de tolerância definida; exceções documentadas.
- **FAIL:** Sem prazos, ou retenção indefinida sem base; rotina de eliminação inexistente. PARTIAL quando os prazos existem mas a rotina não cobre todos os armazenamentos.
- **Gates:** G1, G5, G7
- **Referências:** LGPD arts. 15, 16 e 6 (necessidade); GDPR art. 5(1)(e); Marco Civil da Internet (guarda de registros; validar)

#### PRV-012 — Anonimização e pseudonimização: decisão e risco de reidentificação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Conjunto de dados descrito como "anonimizado" ou pseudonimizado, usado em analytics, pesquisa, testes ou compartilhamento.
- **Requisito:** Tratar dado como anonimizado somente após avaliação do risco de reidentificação com meios razoáveis (singularização, vinculação e inferência) e decisão registrada pelo encarregado/DPO; tratar dado pseudonimizado como dado pessoal; documentar técnica usada (escolha técnica em M07), quem detém a chave ou a tabela de reversão e a separação de acessos. Proibir o rótulo "anonimizado" para dados mascarados de forma reversível ou com quase-identificadores combináveis.
- **Verificação:** ACT-1: ler a avaliação de reidentificação, a descrição técnica e a decisão; verificar a separação de acesso à chave de reversão.
- **Evidência:** Avaliação de risco de reidentificação e decisão do encarregado (E1); configuração de acesso à chave de reversão (E2).
- **PASS:** Cada conjunto "anonimizado" tem avaliação e decisão; pseudonimizados são tratados como dados pessoais no RoPA.
- **FAIL:** Rotular como anonimizado sem avaliação, ou conjunto reidentificável compartilhado como anônimo. PARTIAL quando a avaliação existe sem decisão formal.
- **Gates:** G1, G5
- **Referências:** LGPD arts. 5 (III e XI) e 12; GDPR considerando 26 e art. 4(5); NIST Privacy Framework 1.0 (Control-P)

#### PRV-013 — Transferências internacionais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Dados pessoais enviados, armazenados, acessados remotamente ou suportados por operadores fora da jurisdição de origem, inclusive por provedores *cloud*, suporte e *analytics*.
- **Requisito:** Mapear todos os fluxos para outros países (incluindo acesso remoto e suporte) e registrar, para cada um, o mecanismo legal: no Brasil, uma das hipóteses do art. 33 da LGPD e o regulamento da ANPD sobre transferência internacional e cláusulas-padrão (Resolução CD/ANPD nº 19/2024); para dados da UE, o capítulo V do GDPR (decisão de adequação, garantias adequadas como cláusulas-padrão ou normas corporativas globais, ou derrogações restritas). Avaliar o risco do país de destino e as medidas suplementares quando aplicável. A adequação de cada mecanismo é validação jurídica. ⛔ PARE antes de autorizar novo fluxo internacional.
- **Verificação:** ACT-1: ler o mapa de fluxos, os contratos e as cláusulas-padrão assinadas; conferir se cada operador/destino listado no RoPA tem mecanismo registrado e se há regiões de armazenamento coerentes com o declarado; ACT-1 em consoles *cloud* (exportação já fornecida): confirmar regiões de armazenamento.
- **Evidência:** Mapa de transferências com mecanismo por fluxo (E1); contratos/cláusulas-padrão (E1); configuração de região (E2).
- **PASS:** Todo fluxo internacional tem mecanismo legal registrado, validado e refletido no aviso de privacidade.
- **FAIL:** Fluxo sem mecanismo, região de armazenamento diferente da declarada, ou acesso de suporte no exterior não mapeado. PARTIAL quando o mecanismo existe sem validação jurídica.
- **Gates:** G0, G1, G7
- **Referências:** LGPD arts. 33 a 36; Resolução CD/ANPD nº 19/2024; GDPR arts. 44 a 49

#### PRV-014 — Encarregado/DPO e requisitos de privacidade em contratos com operadores
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo controlador; todo contrato com fornecedor que trata dados pessoais em nome do controlador.
- **Requisito:** Designar encarregado (LGPD art. 41; GDPR arts. 37 a 39 quando exigido, a validar por porte e atividade) com identidade e canal divulgados, acesso à direção e ausência de conflito de interesses em `P3`; em pequenos agentes, verificar com o jurídico as hipóteses de dispensa regulamentadas pela ANPD. Exigir contrato com cada operador (LGPD art. 39; GDPR art. 28) contendo: objeto e duração, tipos de dados e titulares, instruções documentadas, confidencialidade, medidas de segurança, uso de subprocessadores com autorização, assistência nos direitos e incidentes, devolução/eliminação no término, auditoria e transferências. A negociação e a revisão contratual são de M17 e do jurídico. ⛔ PARE antes de designar o encarregado ou assinar contrato.
- **Verificação:** ACT-1: ler o ato de designação, a divulgação do canal e os contratos de uma amostra de três operadores listados no RoPA; verificar as cláusulas mínimas.
- **Evidência:** Designação e canal publicado (E1); contratos com cláusulas verificadas (E1).
- **PASS:** Encarregado designado e divulgado (ou dispensa justificada pelo jurídico); operadores da amostra com cláusulas mínimas.
- **FAIL:** Ausência de designação sem justificativa; operador sem contrato ou sem cláusulas de segurança e incidentes. PARTIAL quando faltam cláusulas específicas (ex.: subprocessadores).
- **Gates:** G0, G1, G7
- **Referências:** LGPD arts. 39 e 41; GDPR arts. 28 e 37 a 39; Resolução CD/ANPD sobre o encarregado (verificar texto vigente)

#### PRV-015 — Processo de comunicação de incidentes com dados pessoais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo controlador de dados pessoais; operadores quanto à notificação ao controlador.
- **Requisito:** Manter procedimento que, a partir da confirmação ou suspeita razoável de incidente que possa acarretar risco ou dano relevante a titulares, avalia a obrigação de comunicar e respeita os prazos legais aplicáveis: no Brasil, comunicação à ANPD e aos titulares conforme LGPD art. 48 e a Resolução CD/ANPD nº 15/2024 (3 dias úteis, conforme o registro desta construção, e complementação posterior prevista no regulamento); no GDPR, notificação à autoridade em até 72 horas após tomar conhecimento (art. 33) e comunicação aos titulares sem demora injustificada quando houver alto risco (art. 34). Definir critérios de avaliação de risco, modelo de comunicação, responsáveis, registro de todos os incidentes (inclusive os não comunicados) e a justificativa, com guarda mínima conforme a Res. CD/ANPD 15/2024 (5 anos, a confirmar com jurídico/encarregado; eventual contagem em dobro para agentes de pequeno porte conforme Res. 2/2022, ponto pendente no registro REF-075). Operadores devem avisar o controlador sem demora, conforme contrato. A resposta técnica é de M14. Prazos dependem de jurisdição: confirmar com o jurídico. ⛔ PARE: a decisão de comunicar ou não a autoridade e os titulares, e seu conteúdo, é humana (jurídico, encarregado, executivo).
- **Verificação:** ACT-1: ler o procedimento, o modelo e o registro de incidentes; conferir prazos citados contra a legislação aplicada, papéis e critérios; ACT-0: conduzir exercício de mesa com um cenário fictício e medir o tempo até a decisão de comunicação.
- **Evidência:** Procedimento aprovado com prazos e responsáveis (E1); registro de exercício de mesa e de incidentes anteriores (E1).
- **PASS:** Procedimento com prazos legais corretos para as jurisdições aplicáveis, critérios e responsáveis; exercício de mesa realizado no último ano.
- **FAIL:** Sem procedimento, prazos incorretos ou ausência de papel responsável pela decisão. PARTIAL quando falta o exercício ou o modelo de comunicação.
- **Gates:** G1, G7
- **Referências:** LGPD art. 48; Resolução CD/ANPD nº 15/2024; GDPR arts. 33 e 34; NIST SP 800-61 Rev. 3

#### PRV-016 — Gestão de violações: avaliação de dados envolvidos e registro
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Todo incidente de segurança que envolva ou possa envolver dados pessoais.
- **Requisito:** Em cada incidente `INC-NNN` com dados pessoais, registrar: categorias e quantidade aproximada de titulares e registros, natureza dos dados (incluindo sensíveis e de menores), causa provável, medidas de contenção (de M14), risco aos titulares, decisão de comunicar com justificativa, data/hora UTC do conhecimento e das comunicações e medidas de mitigação para titulares. Fornecer esses dados à decisão de PRV-015 em até 24 horas do conhecimento do incidente.
- **Verificação:** ACT-1: amostrar três incidentes recentes (ou o exercício de mesa) e verificar o preenchimento dos campos no [T13](../templates/T13-registro-incidente.md) e a decisão de comunicação registrada com justificativa.
- **Evidência:** T13 preenchidos com campos de privacidade e decisão de comunicação (E1).
- **PASS:** Todos os campos presentes e decisão registrada nos incidentes da amostra, no prazo interno.
- **FAIL:** Incidente com dados pessoais sem avaliação de risco aos titulares ou sem decisão registrada. PARTIAL quando faltam campos secundários (ex.: quantidade aproximada).
- **Gates:** G7
- **Referências:** LGPD art. 48 §1º; GDPR art. 33(3) e (5); Resolução CD/ANPD nº 15/2024

#### PRV-017 — Dados de crianças e adolescentes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas dirigidos a menores de 18 anos ou cujo público inclua crianças e adolescentes de forma previsível.
- **Requisito:** Tratar dados de crianças e adolescentes no seu melhor interesse (LGPD art. 14), com consentimento específico e em destaque de ao menos um dos pais ou responsável legal quando exigido para crianças, esforços razoáveis de verificação, linguagem adequada à idade, coleta limitada ao necessário para a atividade, proibição de condicionar a participação em jogos ou aplicações ao fornecimento de dados além do necessário e **sem perfilamento comportamental publicitário** nesses públicos: prática tratada como vedada e de altíssimo risco (por exemplo, DSA art. 28(2) para plataformas online na UE; ECA Digital, Lei 15.211/2025, no Brasil — a confirmar com jurídico/encarregado). Somente parecer jurídico documentado, que demonstre a inaplicabilidade da vedação ao caso, altera esse estado; o agente não libera a prática. Em operações UE, observar a idade para consentimento do art. 8 do GDPR (que varia por Estado-membro). RIPD obrigatório (PRV-006).
- **Verificação:** ACT-1: ler o RIPD, o fluxo de cadastro e o aviso dedicado; ACT-3 (com T12, em homologação): criar conta de teste de criança e confirmar que o fluxo exige consentimento do responsável e que rastreadores publicitários não carregam.
- **Evidência:** RIPD e aviso dedicado (E1); resultado do teste do fluxo de consentimento parental e de rastreadores (E3).
- **PASS:** Consentimento parental e minimização comprovados; ausência de rastreamento publicitário para menores.
- **FAIL:** Coleta de menores sem consentimento do responsável quando exigido, rastreadores publicitários ativos ou perfilamento publicitário de menores sem parecer jurídico documentado de inaplicabilidade. PARTIAL quando o consentimento existe, mas a verificação do responsável é frágil.
- **Gates:** G1, G5, G7
- **Referências:** LGPD art. 14; DSA (Regulamento (UE) 2022/2065) art. 28; GDPR art. 8; ECA Digital e regulamentos aplicáveis (verificar legislação vigente com o jurídico)

#### PRV-018 — Dados pessoais sensíveis e categorias especiais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Tratamento de dados de origem racial ou étnica, convicção religiosa, opinião política, filiação sindical, saúde, vida sexual, genéticos ou biométricos (LGPD art. 5, II; GDPR art. 9) ou equivalentes locais.
- **Requisito:** Identificar e marcar dados sensíveis no RoPA e no inventário de dados, aplicar apenas as bases do art. 11 da LGPD ou do art. 9 do GDPR com justificativa aprovada, restringir acesso por necessidade, exigir criptografia e registro de acesso conforme M07 e M14, e realizar RIPD/DPIA (PRV-006). Impedir inferência de dados sensíveis em *analytics* e em IA sem base e avaliação. Para dados de saúde, biometria e financeiros, validar regimes setoriais (por exemplo, normas do setor de saúde ou financeiro) com o jurídico.
- **Verificação:** ACT-1: filtrar o RoPA por sensíveis e verificar base do art. 11/9, RIPD e a lista de acessos por papel; ACT-2 (em ambiente autorizado, somente leitura): confirmar que o campo sensível não aparece em *logs* de aplicação de exemplo (conteúdo de *logs*: DET-003); em `P2`/`P3`, ACT-3 (com T12, conta de teste sem papel autorizado): teste negativo de que a leitura do dado sensível é negada e teste positivo com papel autorizado.
- **Evidência:** RoPA com marcação de sensíveis (E1); RIPD (E1); lista de acessos (E2); em `P2`/`P3`, teste positivo e negativo de acesso (E3).
- **PASS:** Sensíveis identificados, com base adequada, RIPD e acesso restrito comprovado.
- **FAIL:** Dado sensível tratado com base inadequada ou sem restrição de acesso. PARTIAL quando o acesso é restrito mas o RIPD está pendente.
- **Gates:** G1, G5, G7
- **Referências:** LGPD arts. 5 (II), 11 e 13; GDPR art. 9; NIST Privacy Framework 1.0 (Control-P)

#### PRV-019 — Privacidade em logs, telemetria e analytics
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que geram *logs* de aplicação e infraestrutura, telemetria, *crash reports* ou *analytics* de produto.
- **Requisito:** Proibir em *logs*, traços e telemetria o registro de dados pessoais além do necessário para segurança e operação (sem senhas, *tokens*, documentos completos, conteúdo de mensagens, dados de saúde ou financeiros); mascarar ou pseudonimizar identificadores; definir retenção própria para *logs* e *analytics* (PRV-011); aplicar controle de acesso aos *logs*; revisar integrações de *analytics* de terceiros (finalidade, contrato, transferência) e configurar anonimização de IP e consentimento quando a jurisdição exigir. A coleta de *logs* para segurança, quando fundamentada em base legal, é compatível com este requisito. O dono do conteúdo proibido em *logs* e da varredura de *logs* exportados é DET-003 (M14); este requisito trata apenas dos aspectos de privacidade: finalidade e base de *analytics*, anonimização de IP, consentimento, retenção e integrações de terceiros.
- **Verificação:** ACT-1: ler a política de *logging* e as configurações de *analytics*; ACT-1: usar o resultado da varredura de DET-003 (*logs* exportados, janela de 7 dias) para o conteúdo; ACT-1: conferir finalidade, base legal, anonimização de IP, consentimento e retenção de *analytics*.
- **Evidência:** Política de conteúdo de *logs* (E1); resultado de DET-003 citado por referência, com contagens sem valores (E2).
- **PASS:** DET-003 em `PASS` para conteúdo; retenção definida; integrações de *analytics* registradas no RoPA.
- **FAIL:** DET-003 em `FAIL` por dados pessoais em *logs* ou telemetria; *analytics* de terceiros não registrado. PARTIAL quando há mascaramento parcial.
- **Gates:** G1, G5, G7
- **Referências:** LGPD arts. 6 e 46; GDPR arts. 5 e 25; OWASP Cheat Sheet Series (Logging)

#### PRV-020 — Dados pessoais em ambientes de teste e desenvolvimento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Ambientes não produtivos que recebam dados de produção ou usem dados de pessoas reais.
- **Requisito:** Proibir cópia de dados pessoais reais de produção para desenvolvimento, teste ou treinamento; usar dados sintéticos ou anonimizados (avaliação de PRV-012); quando a cópia for indispensável e aprovada, aplicar mascaramento irreversível dos identificadores, mesmos controles de acesso de produção, prazo curto de retenção e eliminação ao término. Registrar a aprovação como exceção quando necessário ([T10](../templates/T10-registro-excecoes.md)). Técnicas de mascaramento em M07; estratégia de dados de teste em M20.
- **Verificação:** ACT-1: ler o procedimento de provisionamento de dados de teste e as aprovações; ACT-2 (consulta a sistema vivo com credencial; somente leitura, em homologação autorizado): varredura automatizada do conjunto, quando viável, buscando padrões de dados reais (e-mail em domínio de produção, documentos válidos), com relato de contagens; se por amostra, registrar "PASS (amostra n/N)" com justificativa e uniformidade da população.
- **Evidência:** Procedimento aprovado (E1); resultado da varredura ou amostra n/N sem valores reais (E2).
- **PASS:** Ambientes não produtivos usam dados sintéticos ou mascarados; cópias aprovadas têm controles e prazo.
- **FAIL:** Dados reais de titulares em ambiente de teste sem aprovação ou mascaramento.
- **Gates:** G1, G5
- **Referências:** LGPD arts. 6 e 46; GDPR arts. 5 e 25; NIST SP 800-88 Rev. 2 (sanitização)

#### PRV-021 — Privacidade em IA: base legal, minimização e uso de dados para treinamento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Em `P1`, profundidade proporcional (RoPA, base legal e contrato do fornecedor; ver PRV-002 e PRV-013), pois a obrigação legal subjacente alcança todos os perfis. Sistemas que enviem dados pessoais a modelos de IA (internos ou de terceiros), usem dados pessoais para ajuste fino, RAG ou avaliação, ou tomem decisões automatizadas sobre pessoas.
- **Requisito:** Registrar no RoPA cada uso de dado pessoal por IA com finalidade e base legal; minimizar e mascarar dados pessoais em *prompts* e contextos; exigir do fornecedor de IA contrato que proíba uso dos dados para treinamento sem base, defina retenção, localização e subprocessadores (M17); realizar RIPD/DPIA quando houver gatilho (PRV-006); respeitar o direito de revisão de decisões automatizadas (LGPD art. 20; GDPR art. 22) e informar o titular sobre critérios gerais; exigir controles técnicos de M18 para isolamento e autorização de dados no contexto. Controles técnicos da aplicação de IA não são repetidos aqui.
- **Verificação:** ACT-1: ler o RoPA, o contrato do fornecedor de IA, o RIPD e a descrição do fluxo de *prompts*; ACT-3 (com T12, em homologação): enviar *prompt* com dado pessoal fictício e verificar se é mascarado antes de sair do ambiente, se aplicável.
- **Evidência:** Registro de uso de IA no RoPA (E1); cláusulas contratuais (E1); teste de mascaramento (E3).
- **PASS:** Usos de IA com base e finalidade registradas, contrato adequado, minimização demonstrada e canal de revisão de decisões automatizadas.
- **FAIL:** Dados pessoais enviados a IA externa sem base ou contrato, ou decisão automatizada sem canal de revisão. PARTIAL quando falta RIPD em uso com gatilho.
- **Gates:** G1, G5, G7
- **Referências:** LGPD arts. 6, 7 e 20; GDPR arts. 22 e 35; NIST AI RMF 1.0; EU AI Act (Regulamento (UE) 2024/1689; validar aplicabilidade)

## 5. Recomendações condicionais

#### PRV-C01 — LINDDUN aprofundado para sistemas de alto risco
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistema com localização, comportamento, saúde, finanças, monitoramento sistemático ou menores, ou com RIPD de risco residual médio ou alto.
- **Requisito:** Executar LINDDUN completo (seus sete tipos de ameaça) sobre o DFD com árvores de ameaça, priorizar por impacto ao titular, registrar mitigações e riscos residuais no T04 e revisar a cada mudança relevante.
- **Verificação:** ACT-1: ler o documento LINDDUN, o DFD e o T04; conferir cobertura dos sete tipos e vínculo de mitigações.
- **Evidência:** Relatório LINDDUN vinculado ao T04 (E1).
- **PASS:** Cobertura completa dos tipos de ameaça com mitigação ou aceite registrado.
- **FAIL:** Gatilho presente sem análise e sem decisão registrada.
- **Gates:** G1, G5
- **Referências:** LINDDUN (metodologia); NIST Privacy Framework 1.0; GDPR art. 25

#### PRV-C02 — Plataforma de gestão de consentimento e preferências
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Mais de uma finalidade baseada em consentimento, várias propriedades web/apps ou volume que torne inviável o controle manual.
- **Requisito:** Adotar plataforma de consentimento e preferências com registro por titular, versionamento de textos, sincronização de revogação com sistemas e operadores, exportação para auditoria e controle de acesso; testar que o bloqueio de *tags* respeita a escolha. Registrar a decisão de não adotar quando o gatilho existir.
- **Verificação:** ACT-1: inspecionar configuração, versionamento e exportação; ACT-2 (site próprio, autorização registrada): confirmar o bloqueio de *tags* após recusa.
- **Evidência:** Configuração e exportação da plataforma (E2); teste de bloqueio após recusa (E3).
- **PASS:** Plataforma com registro, versionamento, propagação da revogação e bloqueio demonstrado.
- **FAIL:** Revogação não propagada a sistemas/operadores, ou *tags* ativas após recusa.
- **Gates:** G5, G7
- **Referências:** LGPD art. 8; GDPR art. 7; Directiva 2002/58/CE art. 5(3)

#### PRV-C03 — Ferramenta de mapeamento de dados e automação do RoPA
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Mais de 20 sistemas com dado pessoal, ou mudanças frequentes de arquitetura que tornem o RoPA manual defasado.
- **Requisito:** Usar ferramenta de descoberta e mapeamento de dados (integrada a catálogo, DLP, *cloud*) para sugerir sistemas e categorias de dados pessoais, com revisão humana do RoPA; usar descoberta em ambientes autorizados e sem exportar valores reais; reconciliar mensalmente com o inventário de ativos (M01).
- **Verificação:** ACT-2 (somente leitura, autorizada): comparar resultados da ferramenta com o RoPA e listar divergências.
- **Evidência:** Relatório de divergências RoPA versus ferramenta, sem valores de dados (E2).
- **PASS:** Divergências tratadas no ciclo e RoPA atualizado.
- **FAIL:** Sistemas com dados pessoais detectados e ausentes do RoPA por mais de 30 dias.
- **Gates:** G7
- **Referências:** NIST Privacy Framework 1.0 (Identify-P); GDPR art. 30; LGPD art. 37

#### PRV-C04 — Auditoria periódica de privacidade e testes de direitos
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** `P3`, setor regulado, grande volume de titulares ou exigência contratual.
- **Requisito:** Executar auditoria anual de privacidade (processos, contratos, retenção, cookies, direitos) com independência de quem opera, com testes ponta a ponta de exclusão e exportação; registrar achados como `F-` e acompanhá-los pelo processo de M01 e M20.
- **Verificação:** ACT-1: ler relatório de auditoria e testes de direitos; ACT-3 (com T12, em homologação): repetir uma amostra de teste de exclusão.
- **Evidência:** Relatório de auditoria com achados (E1); resultado dos testes (E3).
- **PASS:** Auditoria anual realizada, achados registrados e tratados no prazo.
- **FAIL:** Ausência de auditoria no período, ou achados Altos vencidos sem exceção.
- **Gates:** G7
- **Referências:** NIST Privacy Framework 1.0 (Govern-P); LGPD art. 50; GDPR art. 24

#### PRV-C05 — Avaliação de transferência com medidas suplementares
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Transferência de dados da UE ou do Brasil para país sem decisão de adequação, com dados sensíveis ou em grande volume.
- **Requisito:** Realizar avaliação do impacto da transferência (risco de acesso por autoridades do país de destino, medidas contratuais, técnicas e organizacionais suplementares como criptografia com chaves sob controle do exportador) e registrar a decisão; reavaliar em mudança de legislação ou de fornecedor. ⛔ PARE: decisão de manter o fluxo é jurídica e do negócio.
- **Verificação:** ACT-1: ler a avaliação, os contratos e as configurações de criptografia de chaves.
- **Evidência:** Avaliação documentada e aprovada (E1); configuração de chaves (E2).
- **PASS:** Avaliação aprovada com medidas implementadas e verificadas.
- **FAIL:** Fluxo de alto risco sem avaliação.
- **Gates:** G1, G7
- **Referências:** GDPR arts. 46 e 49; Resolução CD/ANPD nº 19/2024; LGPD art. 33

#### PRV-C06 — Programa de privacidade com métricas e treinamento específico
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Organização com mais de uma área tratando dados pessoais ou com encarregado dedicado.
- **Requisito:** Manter indicadores de privacidade (pedidos de titulares e tempo de resposta, incidentes com dados pessoais, RIPDs concluídos, contratos de operadores adequados, cobertura do RoPA) reportados na revisão pela direção (M01) e treinamento específico em privacidade por função (atendimento, desenvolvimento, marketing, RH).
- **Verificação:** ACT-1: ler o painel de indicadores, o plano de treinamento e a ata de revisão.
- **Evidência:** Relatório de indicadores e registros de treinamento (E1).
- **PASS:** Indicadores medidos na periodicidade e reportados à direção.
- **FAIL:** Ausência de indicadores com gatilho presente e sem decisão registrada.
- **Gates:** G7
- **Referências:** NIST Privacy Framework 1.0 (Govern-P); LGPD art. 50; ISO/IEC 27701 (verificar edição)

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Intake de privacidade (ACT-0/ACT-1, G0).** Preencher o [T01](../templates/T01-intake-projeto.md): categorias de dados, titulares (incluindo crianças e sensíveis), jurisdições, operadores e países de destino. Registrar o perfil proposto (regra do maior rigor da seção 3). Artefato: T01.
2. **Hipóteses legais (ACT-0, G0).** Listar normas candidatas (M01, GOV-009) e marcá-las como hipóteses. ⛔ PARE: validação do jurídico/encarregado antes de afirmar aplicabilidade.
3. **Mapa de dados e LINDDUN (ACT-0/ACT-1, G1).** Desenhar o diagrama de fluxo de dados (M02), listar finalidades e campos, aplicar LINDDUN e propor minimização (PRV-001, PRV-003). Artefatos: [T03](../templates/T03-modelo-ameacas.md), [T04](../templates/T04-registro-riscos.md).
4. **Bases legais e RoPA (ACT-0, G1).** Propor bases por finalidade e montar o RoPA (PRV-002, PRV-005). ⛔ PARE: a escolha da base legal é do jurídico/negócio.
5. **RIPD/DPIA por gatilho (ACT-0, G1).** Aplicar a lista de gatilhos; redigir o relatório com riscos aos titulares (PRV-006). ⛔ PARE: decisão de prosseguir com risco residual alto é humana.
6. **Direitos, consentimento e cookies (ACT-4, G2/G5).** Implementar canal de direitos, consentimento granular e inventário/bloqueio de cookies em desenvolvimento; testar em homologação (ACT-5 com aprovação) e, com conta fictícia, testar exportação e exclusão (ACT-3 com [T12](../templates/T12-autorizacao-regras-engajamento.md)).
7. **Contratos e transferências (ACT-0, G1).** Listar operadores e países, indicar cláusulas mínimas e mecanismo de transferência. ⛔ PARE: assinatura de contratos e autorização de fluxo internacional são humanas (M17).
8. **Aviso de privacidade (ACT-0, G5).** Redigir o aviso a partir do RoPA. ⛔ PARE: publicação em produção exige validação jurídica e aprovação conforme [autorizacao-mudancas.md](../core/autorizacao-mudancas.md) (ACT-6 com T07).
9. **Operação (ACT-1, G7).** Agendar revisão do RoPA, do inventário de cookies, da retenção e do exercício de mesa de incidentes; acompanhar indicadores (PRV-C06).

### 6.2 Assess & Harden

1. **Coletar documentos (ACT-1, G0).** Reunir RoPA, aviso, política de cookies, contratos, políticas de retenção, registros de pedidos e incidentes. O que não foi fornecido fica `NOT_TESTED`.
2. **Descobrir dados pessoais (ACT-1/ACT-2, G1).** Reconciliar o inventário de ativos (M01) com esquemas, *buckets*, *logs* e integrações de *analytics* para localizar dados pessoais e sensíveis. Descoberta em sistemas vivos exige autorização registrada (ACT-2); sem exportar valores reais.
3. **Avaliar PRV-001 a PRV-021 (ACT-1, G1).** Atribuir estado e força de evidência; documental pode ser `E1`; comportamento (direitos, consentimento, cookies, exclusão) requer `E3` em `P2`/`P3`. Artefato: [T05](../templates/T05-relatorio-auditoria.md).
4. **Testar cookies e rastreadores (ACT-2, G5).** Somente em site próprio e com autorização, comparar o carregamento antes e depois da escolha (PRV-010).
5. **Testar direitos (ACT-3, G5).** Com T12 e conta fictícia em homologação, executar acesso, exportação e exclusão e conferir os armazenamentos (PRV-008). Nunca excluir ou alterar dados reais de titulares como teste.
6. **Pontuar riscos e propor plano (ACT-0, G5).** Registrar no T04, aplicar o método do core e propor o [T06](../templates/T06-plano-remediacao.md). ⛔ PARE: aceite de risco e comunicação a autoridade são decisões humanas.
7. **Redigir exceções (ACT-0, G5).** Para requisitos obrigatórios não atendidos no prazo, redigir `EXC-` (T10). ⛔ PARE: aprovação humana.
8. **Reteste (ACT-1/ACT-3, G7).** Reaplicar as verificações dos requisitos corrigidos e marcar `VERIFICADO` com evidência.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Mapeamento de dados e RoPA | Planilha RoPA, ferramentas de *data mapping*/catálogo de dados, módulos de plataformas GRC | ACT-1 | Revisão humana obrigatória; não exportar valores reais |
| Descoberta de dados pessoais | Classificadores de DLP de provedores *cloud*, ferramentas de descoberta de dados sensíveis | ACT-2 | Somente leitura e com autorização; relatar contagens, não valores |
| Gestão de consentimento | Plataformas de gestão de consentimento (CMP), logs de consentimento próprios | ACT-1/ACT-2 | Verificar bloqueio real de *tags*, não só o banner |
| Scanner de cookies | Auditoria de cookies em navegador limpo, ferramentas de varredura de cookies e *tags* | ACT-2 | Apenas em sites próprios; poucas requisições; nunca em ativos de terceiros |
| Revisão de logs | `grep`/consultas com expressões regulares sobre amostras exportadas | ACT-1/ACT-2 | Registrar apenas contagens e padrões |
| Gestão de direitos | Ferramentas de DSAR, fila de tickets com prazos | ACT-1 | Teste ponta a ponta com conta fictícia (ACT-3 com T12) |
| Avaliação de impacto | Modelos de RIPD/DPIA, LINDDUN (cartas de ameaça) | ACT-0/ACT-1 | Modelos não substituem parecer do encarregado |
| Avaliação de operadores | Questionários, relatórios independentes dos fornecedores | ACT-1 | Detalhes em M17 |
| Teste de anonimização | Verificação de singularidade e k-anonimato em amostra | ACT-2 | Em ambiente autorizado; resultado depende do modelo de ataque |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| RoPA versionado | E1 | Exportação com data e dono | Sem dados pessoais de titulares; apenas categorias |
| Registro de bases legais com aprovação jurídica | E1 | Documento aprovado | Aprovador por cargo; marcar hipóteses |
| Aviso de privacidade e histórico | E1 | Versões datadas e captura do ponto de acesso | — |
| RIPD/DPIA com parecer do encarregado | E1 | Documento aprovado | Não incluir dados reais de titulares |
| Matriz campo-finalidade | E1 | Comparação esquema versus finalidades | Não expor valores |
| Registros de pedidos de titulares | E1 | Exportação do canal | Agregar ou pseudonimizar; nunca incluir cópia de documento de identidade |
| Teste de exclusão/exportação em conta fictícia | E3 | Roteiro e consultas negativas | Conta fictícia; sem dados reais |
| Registro de consentimento e revogação | E3 | Teste em homologação com conta fictícia | Redigir identificadores |
| Inventário e teste de cookies | E1 (inventário); E3 (teste negativo) | Captura de cookies/redes antes e depois da escolha | Omitir valores de identificadores |
| Política de retenção e execução da eliminação | E1; E2 (execução) | Documento e *log* da rotina | Contagens, sem valores |
| Mapa de transferências, contratos e cláusulas | E1 | Documentos do jurídico | Redigir condições comerciais |
| Procedimento de incidentes, exercício e registros | E1 | Documento e ata do exercício | Sem detalhes exploráveis |
| Varredura de ambientes de teste (conteúdo de *logs*: DET-003) | E2 | Consulta somente leitura | Contagens, sem valores reais |

## 9. Critérios PASS/FAIL

**Agregação.** O domínio PRV é `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil estão em `PASS` ou `NOT_APPLICABLE` justificado. O estado do domínio e a reprovação de gate seguem o algoritmo de `core/gates.md` §2 (qualquer requisito OBRIGATÓRIO em `FAIL`/`PARTIAL` reprova o gate, sem exceção de perfil ou severidade); a lista PRV-002, PRV-004, PRV-007, PRV-009, PRV-013, PRV-015 e PRV-017 é apenas destaque de maior impacto. Requisitos de comportamento (PRV-007 a PRV-010, PRV-017, PRV-018) exigem `E3` em `P2`/`P3`. Requisitos documentais aceitam `E1`. Nenhuma avaliação equivale a parecer jurídico nem a declaração de conformidade com LGPD, GDPR ou outra norma.

**Falhas que tipicamente são `Alto` ou `Crítico` (orientação, não substituto da pontuação do core):**
- Dados sensíveis, financeiros ou de crianças expostos ou tratados sem base legal (Crítico/Alto).
- Incidente com dados pessoais sem comunicação tempestiva quando exigida (Alto/Crítico).
- Transferência internacional sem mecanismo legal de dados em escala (Alto).
- Dados reais de produção em ambiente de teste acessível amplamente (Alto).
- Rastreadores publicitários em público infantil (Alto).
- Direitos dos titulares sem canal ou sem execução técnica (Alto em `P2`/`P3`).
- Ausência de RoPA ou RIPD em operação com gatilho (Médio a Alto).
- Dados pessoais em *logs* sem retenção ou controle de acesso (Médio a Alto).

## 10. Exceções e escalonamento

**Pode ser excepcionado** (com T10, controles compensatórios e prazo): prazos internos de rotina de eliminação por tempo limitado; automação parcial do atendimento de direitos com processo manual compensatório; inventário de cookies incompleto durante migração de plataforma; cópia temporária mascarada de dados para teste, com aprovação do encarregado.

**Não pode ser excepcionado:** obrigações legais (prazos de comunicação de incidentes, direitos dos titulares, base legal inexistente); tratamento de dados de crianças sem as salvaguardas legais; transferência internacional sem mecanismo legal; falsificação de registros de consentimento; qualquer proibição absoluta de [autorizacao-mudancas.md](../core/autorizacao-mudancas.md).

**Quem aprova (papel):** conforme [risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco) (autoridade, prazo e duração pelo core; pode ser mais restritivo), com parecer obrigatório do encarregado/DPO e do jurídico para qualquer exceção que afete direitos de titulares.

**Escalonar quando:** suspeita de incidente com dados pessoais (acionar M14 e o procedimento de PRV-015 imediatamente, informando o executivo responsável e o encarregado); pedido de autoridade; reclamação de titular; novo fluxo internacional; operação com gatilho de RIPD sem relatório; conflito entre prazo legal e processo interno. Em `P3`, envolver o comitê de risco (M01).

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Banner e bloqueio de cookies | Quebra de funcionalidades dependentes de *tags*; perda de métricas | Testar em homologação; categorizar *tags*; liberar gradualmente | Reverter a configuração da plataforma de consentimento para a versão anterior |
| Rotina de eliminação por retenção | Exclusão indevida de dados necessários (financeiros, legais) | Simulação (*dry run*), lista de exceções legais, *backup* conforme M15, aprovação do dono do dado | Restaurar do *backup* aprovado (T08); suspender a rotina |
| Exclusão atendendo pedido de titular | Remoção de dados de outro titular ou de registros que deveriam ser retidos | Verificação de identidade, escopo restrito, conta fictícia nos testes | Restaurar do *backup* quando permitido pelo titular e pela lei |
| Mascaramento de *logs* | Perda de capacidade de investigação | Pseudonimização reversível sob controle de chaves (M07); manter campos de correlação | Reverter a configuração do mascaramento; reprocessar *logs* retidos |
| Bloqueio de envio a IA externa | Quebra de fluxos de produto | Piloto, *fallback* local, comunicação ao negócio | Reabilitar fluxo com mascaramento ativo |
| Consentimento parental | Fricção no cadastro e queda de conversão | Teste de usabilidade; verificação proporcional | Retirar a funcionalidade para menores, não o controle |
| Mudança de região de armazenamento | Latência, custo, perda de dados na migração | Plano de migração testado (M15) | Retornar à região anterior com cópia validada e fluxo legalizado |
| Publicação de aviso de privacidade | Compromisso público incorreto | Revisão jurídica; histórico de versões | Reverter para a versão anterior e corrigir |

## 12. Exemplos seguros e anti-padrões

**Faça:** registrar uma operação de tratamento com campos mínimos (exemplo fictício).

```text
RoPA-007 | Finalidade: autenticação e suporte de conta | Base: execução de contrato (LGPD art. 7, V; GDPR art. 6(1)(b))
Dados: e-mail, nome | Titulares: usuários | Operadores: provedor de e-mail (UE) | Retenção: duração da conta + 90 dias
Transferência: sim (UE), mecanismo conforme análise jurídica | Dono: produto | Revisão: 2027-06-30
```

**Não faça:** "Finalidade: melhorar o serviço; base: legítimo interesse" para qualquer coleta, sem teste de balanceamento nem aviso.

**Faça:** registrar consentimento com prova.

```json
{"subject": "user-EXAMPLE", "purpose": "newsletter", "text_version": "v3", "granted": true, "ts": "2026-12-11T12:00:00Z", "channel": "web"}
```

**Não faça:** guardar apenas um *booleano* `aceitou_termos` sem versão, data nem finalidade, ou usar caixa pré-marcada.

**Faça:** mascarar identificadores em *logs* (ex.: `user=ab12…` com *hash* com sal gerenciado, M07). **Não faça:** `log.info("login ok for " + email + " cpf=" + cpf)`.

**Faça:** usar dados sintéticos em testes. **Não faça:** restaurar *dump* de produção em homologação "só para testar".

**Faça:** tratar o prazo de comunicação de incidente como obrigação legal e acionar o encarregado e o jurídico na primeira hora. **Não faça:** esperar a conclusão da investigação técnica para avaliar a obrigação de comunicar.

**Faça:** declarar "o alinhamento com a LGPD foi avaliado de forma indicativa; não é parecer jurídico". **Não faça:** "Nosso site está 100% em conformidade com a LGPD e o GDPR".

## 13. Exemplo de atuação do agente

**Usuário:** "Temos um aplicativo de reforço escolar para crianças de 8 a 14 anos, com analytics de terceiros e envio das respostas a um provedor de IA nos EUA. Quero lançar na próxima semana. Pode revisar a privacidade?"

**Agente:** "Vou trabalhar em `SB`, apenas com análise documental e de configuração (`ACT-1`); não executo testes em sistemas vivos sem T12. Premissa: perfil `P3` para privacidade (dados de crianças, uso de IA e transferência internacional elevam o perfil). A FORTRESS não é aconselhamento jurídico; as conclusões abaixo precisam do jurídico e do encarregado.

| Requisito | Estado | Evidência | Observação |
|---|---|---|---|
| PRV-017 Crianças e adolescentes | `FAIL` | E1 | Fluxo de cadastro não prevê consentimento de responsável |
| PRV-010 Cookies e rastreadores | `NOT_TESTED` | E0 | O *analytics* de terceiros é possível rastreador publicitário; preciso de autorização `ACT-2` (consulta a sistema vivo) em site próprio, com escopo e credencial conferidos |
| PRV-013 Transferências | `FAIL` | E1 | Envio ao provedor de IA nos EUA sem mecanismo registrado |
| PRV-021 IA | `PARTIAL` | E1 | Contrato não prova ausência de treinamento com dados dos alunos |
| PRV-006 RIPD | `FAIL` | E1 | Há três gatilhos (crianças, IA, transferência) e nenhum relatório |
| PRV-005 RoPA | `NOT_TESTED` | E0 | Não fornecido |

Artefatos produzidos: rascunho do RoPA, lista de gatilhos do RIPD e minuta de requisitos para o contrato do provedor de IA. Bloqueio de gate: `G1` `REPROVADO` para esta funcionalidade até haver base legal, RIPD e consentimento parental. O prazo de uma semana é decisão de negócio e não altera esses estados.

⛔ PARE — preciso de decisões humanas: (1) o jurídico precisa validar a base legal e o regime aplicável a crianças e adolescentes; (2) o encarregado precisa emitir parecer no RIPD; (3) autorização por escrito para eu verificar os rastreadores no site de homologação (`ACT-2`). Sugestão de mitigação: desativar o *analytics* de terceiros e mascarar os dados dos alunos antes do envio à IA, enquanto o RIPD é concluído."

## 14. Referências oficiais

IDs REF-NNN do registro central ([REFERENCIAS.md](../references/REFERENCIAS.md)); o estado de verificação consta apenas lá.

- LGPD, Lei 13.709/2018 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — registro: REF-072. Base legal de todo o módulo (arts. 6, 7, 11, 14, 18, 33, 37, 38, 41, 48); validar texto compilado.
- Resolução CD/ANPD nº 15/2024, Regulamento de Comunicação de Incidente de Segurança — ANPD — https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis — registro: REF-073. Prazo e conteúdo da comunicação (PRV-015, PRV-016).
- Resolução CD/ANPD nº 19/2024, Transferência Internacional de Dados — ANPD — https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024 — registro: REF-074. Cláusulas-padrão e mecanismos (PRV-013).
- Resolução CD/ANPD nº 2/2022, agentes de tratamento de pequeno porte — ANPD — https://www.gov.br/anpd/ — registro: REF-075. Regras diferenciadas dependem da qualificação legal do agente (validada pelo jurídico), e não do perfil `P1`; agente de pequeno porte com tratamento de alto risco pode não usufruir do regime (art. 3 — confirmar) (PRV-005, PRV-014); validar texto.
- Marco Civil da Internet, Lei 12.965/2014 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm — registro: REF-076. Guarda de registros e privacidade na internet (PRV-011).
- GDPR, Regulamento (UE) 2016/679 — União Europeia — https://eur-lex.europa.eu/eli/reg/2016/679/oj — registro: REF-078. Arts. 5, 6, 7, 9, 12 a 22, 25, 28, 30, 33 a 35, 37 a 39 e 44 a 49.
- NIST Privacy Framework 1.0 — NIST — https://www.nist.gov/privacy-framework — registro: REF-027. Estrutura de gestão de riscos de privacidade; a versão 1.1 está em rascunho.
- NIST AI RMF 1.0 e NIST AI 600-1 — NIST — https://www.nist.gov/itl/ai-risk-management-framework — registro: REF-024. Riscos de IA relacionados à privacidade (PRV-021).
- EU AI Act, Regulamento (UE) 2024/1689 — União Europeia — https://eur-lex.europa.eu/eli/reg/2024/1689/oj — registro: REF-081. Obrigações de IA com dado pessoal (PRV-021); validar aplicabilidade e marcos.
- NIST SP 800-61 Rev. 3 — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Apoio à resposta a incidentes (PRV-015).
- NIST SP 800-88 Rev. 2, Media Sanitization — NIST — https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf — registro: REF-015. Eliminação segura (PRV-011, PRV-020).
- OWASP Cheat Sheet Series — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Orientações de *logging* sem dados sensíveis (PRV-019).
- Directiva 2002/58/CE (e-Privacy) — União Europeia — https://eur-lex.europa.eu/ — registro: REF-129. Consentimento para cookies (PRV-010); validar transposição nacional.
- LINDDUN, metodologia de modelagem de ameaças de privacidade — KU Leuven DistriNet — https://linddun.org/ — registro: REF-092. Método de PRV-001 e PRV-C01.
- ISO/IEC 27701 (gestão de informações de privacidade) — ISO/IEC — https://www.iso.org/ — registro: REF-130. Apoio ao programa de privacidade (PRV-C06); verificar edição vigente.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 — Governança | Registro de obrigações regulatórias, papéis, inventário de ativos, revisão pela direção e VDP; M16 usa o RoPA e o inventário | PRV-005, PRV-014, PRV-C06 |
| M02 — Modelagem de ameaças | DFD e fronteiras de confiança usados na análise LINDDUN | PRV-001, PRV-C01 |
| M07 — Dados e criptografia | Técnicas de anonimização, pseudonimização, mascaramento, classificação e criptografia | PRV-012, PRV-018, PRV-019, PRV-020 |
| M08 — Bancos e armazenamento | Execução técnica de exclusão e retenção nos armazenamentos | PRV-008, PRV-011 |
| M14 — Logging, detecção e resposta | Resposta técnica a incidentes e conteúdo e proteção de *logs*; M16 define o prazo legal e o conteúdo da comunicação | PRV-015, PRV-016, PRV-019 |
| M15 — Backup e continuidade | Tratamento de dados eliminados em *backups* | PRV-008, PRV-011 |
| M17 — Terceiros e fornecedores | *Due diligence*, contratos e subprocessadores; M16 define as cláusulas de privacidade necessárias | PRV-013, PRV-014, PRV-021 |
| M18 — IA/LLM e agentes | Controles técnicos de IA; M16 define base legal, minimização e direitos | PRV-021, PRV-006 |
| M20 — Testes e auditoria | Dados de teste, auditoria independente e evidências | PRV-020, PRV-C04 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Privacy & Compliance | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-007, RC-008, RC-049 a RC-054, RC-079, RC-083) |
