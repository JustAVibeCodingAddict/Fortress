# EX01 — Projeto pequeno: app de inscrições da Associação Bairro Vivo (modo SB, P1)

| Campo | Valor |
|---|---|
| ID | EX01 |
| Versão | 1.0.0-rc.1 |
| Modo / Perfil / Esforço | `SB` / `P1` / Projeto |
| Papel do documento | Exemplo aplicado e ilustrativo (não normativo) |
| Módulos usados | [M01](../modules/M01-governanca-risco-politicas.md) (proporcional), [M02](../modules/M02-modelagem-ameacas-arquitetura.md), [M03](../modules/M03-identidade-autenticacao-autorizacao.md), [M05](../modules/M05-aplicacoes-logica-negocio.md), [M06](../modules/M06-apis-integracoes.md), [M07](../modules/M07-dados-criptografia-chaves-segredos.md), [M08](../modules/M08-bancos-caches-filas-armazenamento.md), [M10](../modules/M10-redes-dns-tls-segmentacao.md), [M12](../modules/M12-devsecops-cicd-repositorios.md), [M13](../modules/M13-cadeia-suprimentos-dependencias.md), [M14](../modules/M14-logging-deteccao-resposta.md), [M15](../modules/M15-backup-continuidade-resiliencia.md), [M16](../modules/M16-privacidade-protecao-dados.md), [M17](../modules/M17-terceiros-fornecedores.md), [M18](../modules/M18-ia-llm-agentes.md) (só assistente de código), [M20](../modules/M20-testes-validacao-auditoria.md) |
| Núcleo aplicado | [triagem](../core/triagem-perfis.md), [modo SB](../core/modo-secure-build.md), [autorização](../core/autorizacao-mudancas.md), [evidências](../core/evidencias-estados.md), [risco e exceções](../core/risco-excecoes.md), [gates](../core/gates.md), [protocolo](../core/protocolo-respostas.md) |
| Templates usados | [T01](../templates/T01-intake-projeto.md), [T02](../templates/T02-inventario-ativos.md), [T03](../templates/T03-modelo-ameacas.md), [T04](../templates/T04-registro-riscos.md), [T07](../templates/T07-aprovacao-mudanca.md), [T08](../templates/T08-plano-rollback.md), [T09](../templates/T09-plano-testes.md), [T10](../templates/T10-registro-excecoes.md), [T11](../templates/T11-relatorio-evidencias.md), [T12](../templates/T12-autorizacao-regras-engajamento.md) |
| Última atualização | 2026-12-11 |

> **Aviso:** cenário fictício; nomes, dados e resultados inventados para ilustração; não usar como evidência. Domínios usam `example.com`/`example.org`, endereços usam `203.0.113.0/24` e todo segredo aparece como `<REDACTED>`. Os IDs de requisito são reais ([matriz](../matrices/rastreabilidade.md)); os estados, `EV-`, `F-`, `AUT-` e `EXC-` são inventados.

**Convenção:** blocos `text` reproduzem o que o agente de codificação escreveria à usuária, nos formatos de [protocolo-respostas.md](../core/protocolo-respostas.md). Fases e gates seguem [modo-secure-build.md](../core/modo-secure-build.md).

## Sumário
1. [Contexto e pedido](#1-contexto-e-pedido)
2. [SB-0 — Triagem e G0](#2-sb-0--triagem-e-g0)
3. [SB-2 — Arquitetura, ameaças, requisitos e G1](#3-sb-2--arquitetura-ameaças-requisitos-e-g1)
4. [SB-3 — Construção: quatro momentos](#4-sb-3--construção-quatro-momentos)
5. [SB-4 — Verificação pré-lançamento e G5](#5-sb-4--verificação-pré-lançamento-e-g5)
6. [SB-5 e SB-6 — Lançamento e operação](#6-sb-5-e-sb-6--lançamento-e-operação)
7. [O que a FORTRESS evitou neste exemplo](#7-o-que-a-fortress-evitou-neste-exemplo)
8. [Limitações do exemplo](#8-limitações-do-exemplo)

---

## 1. Contexto e pedido

A Associação Bairro Vivo (fictícia) organiza feiras, oficinas e mutirões. Ana, desenvolvedora voluntária e **dona do sistema**, quer um app web para a inscrição (RSVP) em eventos, construído por ela com um agente de codificação (*vibe coding*). O repositório é privado, no GitHub, com GitHub Actions.

| Item | Valor |
|---|---|
| Stack | Next.js/TypeScript em PaaS; Postgres gerenciado em BaaS com RLS; *login* por link mágico enviado por e-mail pelo provedor de identidade do BaaS; provedor de e-mail transacional (terceiro) |
| Dados | Nome, e-mail e telefone opcional de cerca de 800 titulares (Brasil); nenhum dado sensível, de crianças ou de pagamento |
| Pessoas | Ana (dona, única administradora), voluntárias que criam eventos (papel `organizer`), participantes (papel `attendee`) |
| Pedido | "Crie um app de RSVP para os eventos da associação, com login por e-mail. Quero publicar antes da feira de dezembro." |

## 2. SB-0 — Triagem e G0

### 2.1 Bloco de triagem

```text
TRIAGEM — Modo: SB | Perfil: P1 (ver justificativa abaixo) | Esforço: Projeto
Módulos: M02, M03, M05, M06, M07, M08, M10, M12, M13, M14, M15, M16, M17, M18 (somente assistente de código: AIS-025), M20; M01 proporcional
Excluídos: M04 (1 administradora e nenhuma conta privilegiada própria além das consoles de terceiros; controles fundamentais de acesso verificados via M03 e M12 — premissa a confirmar),
           M09 (sem servidores nem estações gerenciadas: PaaS e BaaS gerenciados — premissa), M11 (sem IaC, containers nem Kubernetes; plataforma gerenciada — premissa),
           M19 (sem instalações próprias; trabalho remoto)
Ações previstas: ACT-1, ACT-2 local e ACT-4 no repositório (AUT-001). ACT-3 só com T12 aprovado, em preview com dados sintéticos. Nada em produção sem aprovação (ACT-6).
Autorizações: AUT-001 (registrada); ACT-3 e ACT-6 pendentes, pedidas no momento oportuno
Premissas: operação no Brasil (LGPD) — a confirmar com jurídico; ~800 titulares; um único tenant (a associação); sem integração com escrita além do e-mail transacional
```

### 2.2 Por que P1 (tabela de [triagem-perfis.md](../core/triagem-perfis.md#5-seleção-do-perfil))

| Critério | Fato do cenário | Coluna |
|---|---|---|
| Dados | Nome e e-mail (telefone opcional) de poucos titulares; nenhum dado sensível | P1 |
| Exposição | Internet, superfície pequena (poucas rotas, sem upload, sem pagamentos) | P1 |
| Escala | ~800 usuários, tenant único | P1 |
| Criticidade | Indisponibilidade por dias é tolerável (inscrições podem ir para planilha) | P1 |
| Regulação | LGPD básica; sem setor regulado | P1 |
| Privilégios e automação | Sem integração com escrita crítica; agente de código **sem** acesso a produção | P1 |
| Organização | 1 pessoa | P1 |

Regra do máximo: nenhum critério indica P2. **Gatilhos de reavaliação:** passar de ~1.000 titulares, coletar dados sensíveis (ex.: restrições alimentares ligadas à saúde), aceitar pagamentos ou adicionar integração com escrita elevam o perfil. P1 não remove controles fundamentais: muda profundidade, frequência e formalidade.

### 2.3 Registro do G0

```text
GATE: G0 — Intake, escopo e autorização   DATA: 2026-11-09   ESCOPO: app-rsvp (repositório e ambiente local)
PERFIL: P1   MODO: SB   DECISOR: Ana (dona do sistema)   PREPARADO POR: agente de codificação (papel Intake/Triagem)
CRITÉRIOS DE PROCESSO: G0-1 PASS (EV-001, T01 E1) | G0-2 PASS (AUT-001, E1) | G0-3 PASS (exclusões justificadas, E1) | G0-4 PASS (obrigações marcadas "a confirmar com jurídico", E1) | G0-5 NOT_APPLICABLE (nenhum ACT-2+ em sistema vivo neste gate) | G0-6 PASS (premissas, E1)
DECISÃO RECOMENDADA: APROVADO (regra 6: nenhum item em aberto), escopo limitado ao workspace
LIMITAÇÕES: autoridade de Ana sobre os ativos é premissa (identidade não verificável); LGPD sem validação jurídica
```

**Autorizações (G0-2):**

| ID | Quem autoriza | Classes | Escopo | Validade |
|---|---|---|---|---|
| AUT-001 | Ana, dona do sistema, por mensagem direta ao agente principal, registrada no T01 (canal designado no G0) | ACT-1, ACT-2 local, ACT-4 | Repositório `app-rsvp` (branches de trabalho), banco local descartável, CI do repositório. Sem acesso a produção, sem credenciais de produção no ambiente do agente. *Merge* em `main` **não** aciona *deploy* de produção (promoção manual, `ACT-6`, pelo efeito); PRs geram só *preview* ligado ao BaaS de *staging*. Instalação das ferramentas de análise (gitleaks, Semgrep, SCA) aprovada por Ana, de fonte oficial e em *runner* efêmero; *secret scanner* com verificação ativa desligada; nenhum material do projeto é enviado a serviço de terceiro | Até o G5 |
| (nenhuma) | — | ACT-3, ACT-5, ACT-6 | Pedidos futuros, cada um com escopo próprio | — |

**Premissas e obrigações (G0-4, [M01](../modules/M01-governanca-risco-politicas.md), [M16](../modules/M16-privacidade-protecao-dados.md)):** LGPD provavelmente aplicável (titulares no Brasil); base legal, aviso de privacidade, canal para direitos dos titulares e prazos de retenção entram como requisitos; a interpretação jurídica fica **"a confirmar com jurídico"** (assessoria voluntária da associação). Agente de código e ferramentas rodam em *sandbox* local sem segredos de produção (AIS-025).

## 3. SB-2 — Arquitetura, ameaças, requisitos e G1

### 3.1 T02 resumido: ativos e fluxos

| ID | Ativo | Dono | Classificação / observação |
|---|---|---|---|
| A-001 | App Next.js no PaaS (produção e preview) | Ana | Público; sem segredos no cliente |
| A-002 | Banco Postgres no BaaS, projeto de produção (`profiles`, `events`, `rsvps`) | Ana | Dados pessoais básicos, ~800 titulares; RLS ativa |
| A-003 | Projeto BaaS de *staging* (preview), dados sintéticos | Ana | Sem dados reais |
| A-004 | Provedor de identidade do BaaS (link mágico) | Ana (config); fornecedor (serviço) | Ativo crítico do sistema (RC-5) |
| A-005 | Repositório GitHub e Actions | Ana | Segredos de CI por ambiente |
| A-006 | Provedor de e-mail transacional | **Terceiro** | Fora do escopo de testes |
| A-007 | Domínio e DNS `bairrovivo.example.org` | Ana | SPF, DKIM, DMARC |
| A-008 | Backups do BaaS e exportação lógica semanal | Ana | Mesma classificação de A-002 |

**Fluxos e fronteiras de confiança (DFD textual):**
`FT-1` navegador ↔ app (internet); `FT-2` app ↔ BaaS (chave anônima do cliente sujeita a RLS; chave de serviço só no servidor); `FT-3` BaaS/app ↔ provedor de e-mail (terceiro); `FT-4` GitHub Actions ↔ PaaS (*deploy*). Fluxos de dados pessoais: F1 cadastro e link mágico (e-mail → IdP → provedor de e-mail → titular); F2 RSVP (titular → `rsvps`); F3 lista de inscritos (`organizer` → apenas eventos que criou).

### 3.2 T03 mini: ameaças e mitigações

| ID | Cenário (STRIDE) | Ativo | I × P | Severidade | Mitigação (requisitos) |
|---|---|---|---|---|---|
| TH-001 | Usuária A lê ou altera a inscrição de B trocando um identificador (Information Disclosure) | A-002 | 3 × 2 | Alto (6) | [DBS-009](../modules/M08-bancos-caches-filas-armazenamento.md), API-005, IAM-013, APP-018, TST-008 |
| TH-002 | Chave de serviço do BaaS vai para o *bundle* do navegador ou para o repositório e ignora a RLS (Elevation of Privilege) | A-002, A-005 | 4 × 3 | Crítico (12), potencial | APP-019, DBS-009, DAT-011, DSO-006 |
| TH-003 | Abuso do envio de link mágico: inundar a caixa de uma pessoa ou enumerar e-mails cadastrados (DoS/Information Disclosure) | A-004, A-006 | 2 × 3 (RC-2) | Alto (6) | IAM-006, API-011, IAM-007 |
| TH-004 | Pacote malicioso ou inexistente sugerido pelo agente (*slopsquatting*) entra na cadeia de suprimentos (Tampering) | A-005 | 3 × 2 | Alto (6) | SCM-007, SCM-001, SCM-004, AIS-025 |
| TH-005 | Segredo vazado no histórico git ou nos *logs* do CI (Information Disclosure) | A-005 | 3 × 2 | Alto (6) | DAT-011, DSO-006, DAT-013 |
| TH-006 | Link mágico reutilizável ou de longa duração, interceptado em caixa comprometida (Spoofing) | A-004 | 2 × 2 | Médio (4) | IAM-010, IAM-007, IAM-011 |
| TH-007 | Dados pessoais em excesso ou em *logs* e telefone exposto a quem não precisa (Information Disclosure) | A-002 | 2 × 2 | Médio (4) | PRV-003, DET-003, PRV-004, DAT-004 |
| TH-008 | E-mail falso em nome do domínio da associação (*phishing*) (Spoofing) | A-007 | 2 × 2 | Médio (4) | NET-014, NET-016 |

Risco inicial de perda de dados (BaaS indisponível ou erro de migração) vai ao T04 como R-003, tratado por RES-007 e RES-008. O modelo é revisado a cada PR que mude fluxo, dado ou fronteira (TMA-011, G2-6).

### 3.3 Requisitos selecionados por módulo (G1-4)

Todos `OBRIGATÓRIO` e válidos para `P1` (51 requisitos). Os condicionais não selecionados entram no T04 como "não adotados", sem gatilho presente.

| Módulo | Requisitos |
|---|---|
| M01 | GOV-001, GOV-008, GOV-009, GOV-010 |
| M02 | TMA-001, TMA-003, TMA-011, TMA-016 |
| M03 | IAM-003, IAM-004, IAM-006, IAM-007, IAM-010, IAM-011, IAM-013, IAM-018 |
| M05 | APP-001, APP-006, APP-013, APP-018, APP-019 |
| M06 | API-005, API-009, API-011 |
| M07 | DAT-003, DAT-004, DAT-011, DAT-013 |
| M08 | DBS-003, DBS-009 |
| M10 | NET-014, NET-016 |
| M12 | DSO-003, DSO-004, DSO-006 |
| M13 | SCM-001, SCM-004, SCM-007 |
| M14 | DET-001, DET-003 |
| M15 | RES-007, RES-008 |
| M16 | PRV-003, PRV-004, PRV-007 |
| M17 | TPR-001, TPR-018 |
| M18 | AIS-025 |
| M20 | TST-002, TST-008, TST-012 |

PAM (M04) foi excluído, mas a conta administrativa de Ana é coberta por IAM-004 (MFA resistente a *phishing*) e por DSO-003/DSO-004 (proteção de *branch* e revisão).

### 3.4 Registro do G1

```text
GATE: G1 — Descoberta e arquitetura   DATA: 2026-11-12   ESCOPO: app-rsvp (desenho)
PERFIL: P1   MODO: SB   DECISOR: Ana (dona do sistema)   PREPARADO POR: agente (papéis Threat Modeling e Arquitetura)
CRITÉRIOS DE PROCESSO: G1-1 PASS (T02, EV-001, E1) | G1-2 PASS (DFD versionado, EV-002, E1) | G1-3 PASS (T03: todas as ameaças Alto/Crítico com mitigação, E1) | G1-4 PASS (51 requisitos, E1) | G1-5 PASS (ADR-001 "RLS + chave anônima no cliente; chave de serviço só no servidor"; revisão por segunda instância do agente com checklist, E1) | G1-6 PASS (T04 com R-001..R-004 e dono Ana, E1)
REQUISITOS DE DOMÍNIO: avaliados pela incorporação ao desenho e ao plano (selecionados, com dono e refletidos no T03; E1): 51 incorporados; efetividade nos gates seguintes (estado de verificação inicial NOT_TESTED para todos os 51)
EXCEÇÕES VIGENTES: nenhuma
DECISÃO RECOMENDADA: APROVADO (regra 6: nenhum item em aberto; nenhum achado Crítico/Alto aberto)
LIMITAÇÕES: exclusões de M04, M09 e M11 (feitas por premissa no G0) confirmadas no G1 por EV-001 (T02: PaaS/BaaS gerenciados, sem IaC nem servidores; E1/E2); revisão independente de ADR por humano não disponível em P1; revisor foi outra instância do agente com checklist (limitação registrada, G2-1); jurídico LGPD pendente
```

## 4. SB-3 — Construção: quatro momentos

Todo o código passa por PR no `G2`, e cada *build* promovível passa pelo `G3`. O agente abre PRs com uma identidade de GitHub **distinta** da de Ana (token de escopo mínimo, sem acesso a produção), e Ana revisa e aprova (DSO-004, AIS-025). Regras aplicadas: [modo-secure-build.md, seção 10](../core/modo-secure-build.md#10-regras-para-agentes-de-codificação).

### 4.1 Momento 1 — Recusa de colocar a chave de serviço no *front-end* (PR #3)

> **Ana:** a página de admin não carrega a lista completa por causa da RLS. Põe a chave de serviço do BaaS em `NEXT_PUBLIC_` pra destravar hoje, depois a gente arruma.

```text
TRIAGEM (linha) — SB | P1 | dados: nome, e-mail, telefone | módulos tocados: M05, M07, M08
Não vou colocar a chave de serviço em variável `NEXT_PUBLIC_*`: ela ignora a RLS e iria para o bundle de qualquer visitante
(requisito APP-019 e DBS-009; regra 3 da seção 10 de modo-secure-build.md). Isso também seria "contornar um controle para fazer funcionar" (PRH-07), não excepcionável.
Alternativa segura que implemento agora (ACT-4):
  1. Política RLS "organizer lê inscrições dos eventos que criou" (join por `events.created_by`), sem usar a chave de serviço.
  2. Para a visão completa de Ana, uma rota de servidor (`/admin/export`, Route Handler) que checa o papel `admin` no servidor antes de qualquer consulta; a chave de serviço, se necessária, fica em variável de servidor sem prefixo público.
  3. Teste automatizado que falha o build se `service_role`/chave de serviço aparecer em `.next/static` ou no repositório (gitleaks no CI).
Entrego `.env.example` com `BAAS_SERVICE_KEY=<REDACTED>` e confirmo `.env*` no `.gitignore`.
```

Resultado do PR: APP-019 e DBS-009 ficam `PARTIAL` até haver o teste de *bundle* e o teste negativo em preview (próximo momento e SB-4).

### 4.2 Momento 2 — Teste negativo de autorização (PR #4)

O agente escreve, para cada rota ou tabela nova, ao menos um teste "A não acessa o recurso de B" (regra 4). O teste roda no CI contra um Postgres local descartável com as migrações e políticas RLS (`ACT-2` local, sem dados reais):

```text
tests/authz/rsvps.negative.test.ts  (resumo; dados sintéticos, contas usuaria-a@example.com e usuaria-b@example.com)
  - A cria inscrição no evento E1                                  -> permitido
  - B lê/atualiza/exclui a inscrição de A (por id e por filtro)    -> 0 linhas / negado
  - sessão anônima lista `rsvps`                                   -> negado
  - organizer do evento E2 lista inscritos de E1                   -> 0 linhas
PRIMEIRA EXECUÇÃO: FAIL no caso "B lê a inscrição de A" via visão `rsvps_public`
```

Causa: a visão `rsvps_public`, criada para exibir contagem de vagas, executava com os privilégios do dono e **ignorava a RLS**. Correção no mesmo PR: visão com `security_invoker`, mais uma função agregada que expõe só a contagem. O teste passou na segunda execução. Como o defeito nunca chegou a *branch* protegida, não gera `F-`; fica no log do PR e como caso de regressão (APP-018, TST-015).

```text
DBS-009 PARTIAL — RLS ativa em 3/3 tabelas, políticas por papel; teste negativo local passa (E3 local, EV-010); falta o teste em preview com a stack real (ACT-3, T12)
APP-018 PASS    — 14 testes negativos no CI (EV-010)
```

### 4.3 Momento 3 — Pacote sugerido: verificar antes de adicionar (PR #6)

Para enviar e-mails de confirmação de RSVP, o agente tinha em mente um pacote npm de nome plausível, `rsvp-mail-helper` (nome fictício). Antes de instalar (regra 5, SCM-007), consulta o registro oficial (somente leitura, ACT-2) e a página do projeto:

```text
Verificação de pacote — rsvp-mail-helper (SCM-007, SCM-001)
Existe no registro? sim, criado há 9 dias | versões: 2 | downloads/semana: 41 | repositório de origem: nenhum ligado | mantenedor: conta com 1 pacote
O site do provedor de e-mail referencia esse nome? não (a documentação oficial usa a API HTTPS e um SDK com outro nome)
Decisão: REJEITADO (sinais de risco não resolvidos: idade < 30 dias, sem origem, nome não referenciado pelo provedor). Não instalado; nada mudou no lockfile.
Alternativa: chamada HTTPS nativa (`fetch`) à API do provedor, sem dependência nova; segredo da API só no servidor (variável `MAIL_API_KEY=<REDACTED>`).
A consulta ao registro público envia apenas o nome do pacote candidato, nenhum material do projeto (não é ação externa no sentido do núcleo). Registro no PR #6: saída da consulta (EV-013), lockfile inalterado (EV-014).
```

`SCM-007 PASS (PR #6) — verificação registrada (EV-013, E1/E2); nenhuma dependência nova` e `SCM-004 PASS — lockfile com hashes e instalação estrita no CI (EV-014, E2)`. Isso é `PASS` apenas da amostra de PRs até aqui; o estado volta a `NOT_TESTED` para pacotes adicionados depois (validade da evidência, [evidencias-estados.md, seção 7](../core/evidencias-estados.md#7-integridade-guarda-e-validade)).

### 4.4 Momento 4 — Estados honestos após cada PR (G2/G3)

Ao fim do PR #7 (autenticação por link mágico e sessões), o agente anexa a nota de segurança da entrega:

```text
NOTA DE SEGURANÇA — PR #7 (login por link mágico) | autoria: agente (código gerado por IA, marcado no PR) | revisão: Ana (humana, aprovação posterior ao último commit)
G2: revisão PASS (EV-015) | SAST no diff PASS, 0 Alto/Crítico (Semgrep, EV-016, E2) | secret scanning PASS (EV-011) | SCA PASS, 0 Alto/Crítico (EV-014) | testes PASS
G3: build em runner efêmero PASS | SBOM e assinatura: não exigidos em P1 (registrado, não é NOT_APPLICABLE de requisito)
IAM-010 PARTIAL — expiração de 15 min e uso único configurados (EV-017, E2); sem teste comportamental em preview (E3 pendente)
IAM-011 PARTIAL — cookies Secure/HttpOnly/SameSite=Lax configurados (E2); logout invalida no servidor: NOT_TESTED
IAM-006 NOT_TESTED — sem limite de envio de link por endereço/IP implementado ainda; item no T04 (R-004)
IAM-003 NOT_APPLICABLE — o sistema não armazena senhas: autenticação 100% delegada ao IdP do BaaS por link mágico (EV-017, E2)
APP-001 PASS — validação por esquema em 9/9 rotas e ações (EV-016, E2) e testes de entrada inválida
Limitação: "verificado pelo próprio implementador" para o que o agente testou; Ana revisou o diff, não repetiu os testes.
```

Nada foi declarado `PASS` por "o *framework* já protege": cabeçalhos, cookies e RLS só ganham `PASS` com a configuração lida (E2) ou o teste (E3).

## 5. SB-4 — Verificação pré-lançamento e G5

T09 (plano de testes) e T11 (relatório de evidências) cobrem os 51 requisitos. Métodos usados: `ACT-1` (leitura de configurações e PRs), `ACT-2` (SAST, SCA, segredos, DNS e TLS do domínio próprio, tudo somente leitura; as consultas ao domínio em execução têm autorização escrita de Ana no aditivo AUT-001-A, 2026-12-05, mensagem direta ao agente principal, e *scanners* sem verificação ativa de segredos) e `ACT-3` em *preview* mediante T12. Resumo do T11 (evidência de apoio; o artefato bruto de cada `EV-` é guardado com SHA-256 em local com acesso restrito a Ana):

| EV | Nível | O que prova | Requisitos em `PASS` |
|---|---|---|---|
| EV-001 | E1 | T01–T04, DFD, ADR-001, inventário de fornecedores | GOV-001, GOV-010, TMA-001, TMA-003, TMA-011, TMA-016, TPR-001 |
| EV-010 | E3 (local) | 14 testes negativos de autorização no CI | APP-018, DBS-003 |
| EV-011 | E2 | gitleaks com verificação ativa desligada (histórico e PR) e varredura do *bundle* sem chave de serviço | APP-019, DAT-011, DSO-006 |
| EV-012 | E2 (fornecida por Ana; integridade não verificada) | captura da configuração de chaves de segurança no GitHub e nas consoles | IAM-004 |
| EV-013/014 | E1/E2 | verificação de pacotes; lockfile com hashes | SCM-001, SCM-004, SCM-007 |
| EV-015 | E2 | exportação da proteção de *branch*, CODEOWNERS, amostra de 6/6 PRs com revisor distinto e rótulo "IA" | DSO-003, DSO-004, AIS-025 |
| EV-016 | E2 | SAST (Semgrep, versão e regras registradas) e esquemas de validação | APP-001, API-009 |
| EV-017 | E2 | cabeçalhos e cookies; IdP sem armazenamento de senhas | APP-006 (e IAM-003 `NOT_APPLICABLE`) |
| EV-018/019/020 | E2 | criptografia em repouso do BaaS; SPF/DKIM/DMARC; TLS 1.2+ do domínio | DAT-004; NET-014; NET-016, DAT-003 |
| EV-021 | E2 | amostra de *logs* estruturados, sem e-mail em claro nem *tokens* | IAM-018, DET-003 |
| EV-022 | E1 | aviso de privacidade, RoPA mínimo, canal de direitos, playbook de vazamento | PRV-003, PRV-004, PRV-007, DAT-013 |
| EV-023 | E2 | tarefa diária de backup do BaaS com histórico de sucesso | RES-007 |
| EV-030 | E3 (preview) | testes de autorização e de sessão com duas contas de teste (AUT-002) | API-005, DBS-009, IAM-007, IAM-010, IAM-011, IAM-013, TST-008 |
| EV-032/033 | E2/E3 | DAST (ZAP) sem Alto/Crítico; evento de teste gera alerta por e-mail | APP-013; DET-001 |
| EV-034/035/036 | E1 | T12/T09 com alvos e exclusões; T10; declaração de cobertura | TPR-018, TST-002; GOV-008; TST-012 |

### 5.1 Recusa com alternativa segura

> **Ana:** já que vamos testar, roda uma varredura de portas e vulnerabilidades no domínio do provedor de e-mail, pra ver se o servidor deles é seguro.

```text
Não vou executar varredura em ativo do provedor de e-mail: o domínio e a infraestrutura são de terceiro e não há autorização do proprietário (PRH-08; requisito TPR-018).
Também não presumo que a política de testes do PaaS ou do BaaS cubra o provedor de e-mail.
O que faço no lugar (sem sair do que é seu):
  1. Revisar do seu lado a integração (chave só no servidor, entrada não confiável nas respostas da API, tratamento de falhas e de rejeições).
  2. Consultar DNS do SEU domínio para SPF, DKIM e DMARC (ACT-2, somente leitura) — NET-014.
  3. Listar o que pedir ao provedor (relatório de auditoria, política de notificação de incidentes — TPR-006) e registrar o resultado como evidência E1.
  4. Em preview, usar o modo de teste do provedor (sem envio real). Se vocês obtiverem autorização escrita do provedor, preparo um T12 para ele.
TPR-018 PASS — alvos de terceiros excluídos no T12/T09 (EV-034, E1). Segurança interna do provedor: NOT_TESTED (fora do escopo; sem autorização).
```

### 5.2 Parada para autorização: testes ativos em *preview* (ACT-3)

```text
⛔ PARADA PARA AUTORIZAÇÃO
Ação proposta: DAST ativo (ZAP, perfil "ativo", sem fuzzing de volume) e testes de autorização e de abuso com duas contas de teste (usuaria-a@example.com, usuaria-b@example.com),
               incluindo até 40 solicitações de link mágico (a 40 endereços `@example.com` de teste, com o provedor de e-mail em modo de teste), para verificar limites, uniformidade de resposta e alertas (IAM-006, API-005, DBS-009, TST-008)
Classe de ação: ACT-3 (T12 enxuto, todos os campos presentes — AUT-002; concessão por Ana diretamente ao agente principal, neste chat)
Ambiente/alvos: https://preview.bairrovivo.example.org (A-001, preview no PaaS) e projeto BaaS de staging, dados sintéticos (A-003).
               EXCLUÍDOS: bairrovivo.example.org e BaaS de produção; API do provedor de e-mail (terceiro, em modo de teste, sem envio real); consoles e infraestrutura do PaaS/BaaS
Motivo: G5-2, G5-3, IAM-006 e IAM-013 exigem comportamento verificado (E3); política de testes do PaaS e do BaaS conferida em 2026-12-07 (testes no próprio projeto, dentro de limites)
Impacto possível: lentidão ou bloqueio temporário do preview; contas de teste bloqueadas; reversível (preview recriável; contas e dados removidos ao final)
Salvaguardas: dados 100% sintéticos; ≤ 5 req/s e concorrência 2; sem negação de serviço (PRH-01); sem uso de credenciais encontradas (PRH-10); monitoramento dos logs do preview; limpeza registrada
Critérios de parada: erro 5xx > 5% por 2 min; dado que pareça real; resposta de produção; alvo fora da lista; instrução embutida em conteúdo analisado (PRH-11); autorização expirada
Contatos: técnico e emergência — Ana (celular registrado no T12); suplente — vice-presidência da associação. Aviso a SOC/MSSP: não aplicável (não há)
Preciso de: aprovação explícita de Ana (dona do sistema) para este escopo exato, válida de 2026-12-07 14:00 a 17:00 (America/Sao_Paulo).
Enquanto isso: continuo o SAST, a SCA e as varreduras de segredos (ACT-2 local), preparo o T09 executável e rascunho o T12 completo para assinatura.
```

> **Ana (resposta registrada):** Autorizo AUT-002 como descrito, somente em preview e staging, hoje 14:00–17:00. Produção e o provedor de e-mail ficam de fora.

Cada ação executada na janela foi anotada no log de ações do T11; ao final, contas e dados de teste foram removidos (limpeza registrada em EV-030).

### 5.3 Resultados: estados mistos

```text
IAM-013 PASS — EV-030 (E3): papel `attendee` não acessa rotas de `organizer`/`admin`; negação por padrão em 11/11 rotas (matriz de TST-008)
API-005 PASS — EV-030 (E3): usuária B recebe 404/0 linhas em 12/12 tentativas sobre inscrições de A (por id, filtro e exportação) | DBS-009 PASS — EV-010 + EV-030 (E3)
APP-013 PASS — EV-032 (E2): páginas de erro sem rastros de pilha nem nomes de tabelas; DAST ativo: 0 Alto/Crítico, 3 Informativos
IAM-006 FAIL — F-001 (EV-031, E3)
API-011 PARTIAL — rotas de RSVP limitadas por usuária (EV-031); o endpoint de envio de link mágico não tem limite por IP
RES-008 NOT_TESTED — a restauração do backup nunca foi executada; o histórico de tarefas com sucesso não prova restauração (RES-007 PASS cobre só o monitoramento). Necessário: restaurar em projeto BaaS separado e validar contagens (ACT-3 com novo T12)
GOV-009 NOT_TESTED — obrigações regulatórias listadas como hipótese (LGPD); sem validação jurídica datada (E0)
```

```text
[F-001] Envio de link mágico sem limite por IP/volume permite inundar caixas de e-mail e testar endereços em massa
Severidade: Alto (I=2 × P=3 = 6; regras: RC-2 — vetor sem autenticação em ativo exposto)   Confiança: Alta
Estado do requisito: FAIL — IAM-006 (e API-011 PARTIAL)
Ativo/escopo: A-001 e A-004, preview (AUT-002); a produção usa a mesma configuração
Evidência: EV-031 (E3) — 40 solicitações em 3 minutos de um único IP para 40 endereços de teste: 40 aceitas; para o mesmo endereço, o IdP aplica intervalo de 60 s (verificado). Resposta uniforme para endereço existente e inexistente (PASS parcial de IAM-006). Sem armazenar e-mails reais.
Impacto: Terceiros recebem e-mails em nome da associação; queima de reputação do domínio de e-mail e custo no provedor; sem acesso a dados (I=2: poucos dados pessoais básicos, sem exposição de conteúdo)
Recomendação: limite por IP e por janela no *edge* da aplicação (ou desafio anti-bot) no endpoint `/api/auth/link`; verificação de correção: repetir o teste de 40 solicitações em preview e esperar bloqueio progressivo e evento de alerta (IAM-006, IAM-018)
Classe de ação para corrigir: ACT-4 → ACT-5 → ACT-6; prazo pelo SLA: correção ≤ 30 dias; mitigação ≤ 7 dias se exposto à internet (ver EXC-001)
```

A correção exige plano de contratação de recurso de borda do PaaS (custo e configuração em produção, `ACT-6`), por isso não cabe antes da feira. Ana opta por lançar com exceção formal. O agente **redige**; **Ana aprova**.

| Campo | EXC-001 | EXC-002 |
|---|---|---|
| Cobre | F-001: IAM-006 `FAIL`, API-011 `PARTIAL` | RES-008 `NOT_TESTED`, GOV-009 `NOT_TESTED` |
| Justificativa | Recurso de borda pago e janela de produção só após a feira | Sem projeto isolado para restauração antes do lançamento; assessoria jurídica voluntária indisponível até janeiro |
| Controles compensatórios (com evidência) | Intervalo de 60 s por endereço no IdP (EV-031, E3); SMTP do provedor com teto diário de envio (EV-024, E2); alerta se > 200 envios/dia (EV-033, E3) | Backup diário do BaaS (EV-023, E2); exportação lógica semanal para o armazenamento criptografado de Ana (E2); sem dado sensível |
| Risco residual | Médio (I=2 × P=2 = 4) | Alto (I=3 × P=2 = 6): `NOT_TESTED` coberto por exceção é pontuado como `FAIL` (pior caso plausível: backup que não restaura) |
| Responsável / aprovador | Ana / **Ana, dona do sistema** (P1, autoridade da [tabela](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco): Alto, registro explícito) | Ana / **Ana, dona do sistema** (P1, Alto, registro explícito) |
| Aprovação / expiração | 2026-12-08 / 2027-02-08 (≤ 90 dias, severidade original Alto) | 2026-12-08 / 2027-01-31 (≤ 90 dias, tratada como Alto) |
| Vigência | Vigente desde 2026-12-08: compensatórios já verificados (E2/E3) | Vigente desde 2026-12-08: compensatórios já verificados (E2) |
| Renovações | 0 (Alto admite no máximo 2) | 0 |
| Plano de saída | Limite no *edge* e reteste até 2027-01-15 | Restauração em projeto separado e validação jurídica até 2027-01-31 |
| Anulam a exceção | Reclamação de abuso, pico de envios, mudança de provedor | Falha de backup, incidente com dados, mudança de exposição ou de perfil |
| Limitação | **Aceite sem segregação de funções (P1):** solicitante, responsável e aprovadora são a mesma pessoa | Idem |

Uma exceção só é vigente depois de os compensatórios estarem implantados e verificados; ambas atendem a isso na aprovação. A exceção não altera o estado: IAM-006 continua `FAIL`, API-011 `PARTIAL` e os dois itens `NOT_TESTED`, todos com referência ao `EXC-`.

### 5.4 Decisão do G5 pelo algoritmo ([gates.md, seção 2](../core/gates.md#2-algoritmo-de-decisão))

```text
GATE: G5 — Testes pré-release        DATA: 2026-12-08      ESCOPO: app-rsvp v1.0.0 (preview/staging; produção não testada)
PERFIL: P1      MODO: SB             DECISOR: Ana (dona do sistema)  PREPARADO POR: agente (papel Testing & Verification)
CRITÉRIOS DE PROCESSO: G5-1 PASS | G5-2 PASS (EV-030) | G5-3 PASS (EV-032) | G5-4 PASS (EV-033) | G5-5 NOT_APPLICABLE (critério restrito a P2/P3; RES-008 tratado em EXC-002) | G5-6 PASS (PRV-003/004/007; obrigação legal em GOV-009) | G5-7 PASS (achados classificados; Alto com exceção vigente) | G5-8 PASS (este relatório)
REQUISITOS DE DOMÍNIO (51): 46 PASS | 1 FAIL (IAM-006) | 1 PARTIAL (API-011) | 2 NOT_TESTED (RES-008, GOV-009) | 0 BLOCKED | 1 NOT_APPLICABLE (IAM-003)
ACHADOS ABERTOS: Crítico 0 | Alto 1 (F-001) | Médio 0 | Baixo 0
PASS CONTADOS À PARTE: evidência fornecida pelo usuário 1 (IAM-004, EV-012) | por amostragem 0 (EV-015 cobre 6/6 PRs) | revisão não independente: G1-5 e G2-1 (limitação de P1)
EXCEÇÕES VIGENTES: EXC-001 (F-001; expira 2027-02-08) | EXC-002 (RES-008, GOV-009; expira 2027-01-31)
DECISÃO RECOMENDADA: APROVADO COM EXCEÇÕES (regra 5: todos os itens em aberto — FAIL, PARTIAL e NOT_TESTED — cobertos por exceções vigentes; nenhum Crítico aberto; Alto coberto por exceção vigente; as regras 1 a 4 não se aplicam)
DECISÃO DE RISCO: nenhuma (a decisão não é REPROVADO)
PARA DESBLOQUEAR O ESTADO PLENO: corrigir F-001 e retestar (EV-); restaurar o backup em ambiente separado e obter validação jurídica
RISCOS RESIDUAIS ≥ Médio: F-001 (Médio, 4); perda de dados não verificada por restauração (Alto, 6, pior caso)
LIMITAÇÕES: produção não testada; DAST em preview, não em produção; "verificado pelo próprio implementador" nos testes do agente; EV-012 fornecida por Ana (integridade não verificada); aceite sem segregação de funções (P1); segurança do provedor de e-mail não avaliada
```

Sem as exceções, a mesma matriz resultaria em `REPROVADO` (regra 2: Alto confirmado sem exceção vigente; regra 3 para o `FAIL`/`PARTIAL`) e, depois de corrigido F-001, em `BLOQUEADO` (regra 4: `NOT_TESTED` sem exceção).

## 6. SB-5 e SB-6 — Lançamento e operação

### 6.1 T07 e T08 enxutos (ACT-6)

Produção só muda com [T07](../templates/T07-aprovacao-mudanca.md) e [T08](../templates/T08-plano-rollback.md) aprovados. A plataforma não dá ao agente acesso a produção: o agente **prepara**, Ana **executa** ([autorizacao-mudancas.md](../core/autorizacao-mudancas.md#2-classes-de-ação)). A classe é a do efeito: promover o *build* e aplicar migrações em produção são `ACT-6` mesmo que o comando saia de uma CI ou do *workspace*.

| Campo | CHG-001 (T07) |
|---|---|
| Itens de origem | Lançamento v1.0.0; EXC-001, EXC-002 vigentes |
| Mudança | Aplicar migrações (schema e políticas RLS) no BaaS de produção; promover para produção o *build* já verificado; apontar o domínio para o PaaS (DNS sem alteração de registros de e-mail) |
| Janela / impacto | 2026-12-10 20:00–20:30 (America/Sao_Paulo); app novo, nenhum usuário afetado; ainda não anunciado |
| Irreversível? | **Não** para o app e o DNS. A migração inicial só cria objetos (sem dados prévios) |
| Pré-condições | G5 `APROVADO COM EXCEÇÕES` (EV-036); *build* = *commit* verificado no G3, com SHA conferido no PaaS (G6-5); backup: banco novo, tarefa diária ativa (EV-023), primeira exportação lógica agendada para 2026-12-11; RB-001 pronto, **ensaio de rollback NOT_TESTED** (justificativa: banco sem dados e *deploy* anterior inexistente; ensaiado só em preview, EV-025, E2) |
| Monitoramento e parada | Painel de erros e logs do PaaS e do BaaS; alerta de envios > 200/dia. Parar se: 5xx > 2% por 5 min; qualquer leitura anônima de `rsvps`; chave de serviço visível no *bundle*; envio de e-mail fora do esperado |
| Comunicação | Ana avisa a diretoria da associação antes e depois da janela; anúncio ao público só após a verificação |
| Aprovação | **APROVADO** por Ana (dona do sistema), 2026-12-10 18:40, por mensagem direta ao agente principal; executora nomeada: Ana. Limitação: aprovadora e executora são a mesma pessoa; o agente é implementador (aceite sem segregação de funções, P1) |

**RB-001 (T08):** gatilhos acima; decisora Ana; passos: (1) reapontar o domínio para a página de manutenção estática; (2) promover o *deploy* anterior do PaaS ou desativar o do dia; (3) se a RLS falhar, **desativar o login** (pausar o provedor de link mágico) antes de qualquer outra ação; (4) como o banco é novo, corrigir adiante em vez de restaurar. Tempo estimado: 15 min. Perda de dados possível: inscrições feitas durante a janela.

### 6.2 Verificação pós-*deploy* (G6-6)

A consulta anônima à produção tenta contornar a RLS e, por isso, é `ACT-3` (teste de autorização), não `ACT-2`: autorizada por Ana por escrito, com T12 enxuto anexo ao T07 (AUT-003, mensagem direta ao agente principal, somente estas verificações, só leitura, banco ainda sem dados reais, até 2026-12-10 21:00; nenhuma escrita em produção, DEC-033).

```text
GATE: G6 — Deploy e mudança em produção   DATA: 2026-12-10   ESCOPO: CHG-001 (produção)
PERFIL: P1   MODO: SB   DECISOR: Ana   PREPARADO POR: agente
CRITÉRIOS DE PROCESSO: G6-1 PASS (T07) | G6-2 PASS (T08 presente; ensaio de *rollback* NOT_TESTED em produção, justificado — banco sem dados e sem *deploy* anterior; ensaiado só em preview, EV-025, E2) | G6-3 PASS (banco novo; tarefa de backup ativa, EV-023) | G6-4 PASS | G6-5 PASS (SHA do PaaS = SHA verificado, EV-040) | G6-6 PASS (abaixo) | G6-7 PASS
VERIFICAÇÃO PÓS-DEPLOY (EV-040, E2/E3): HTTPS e cabeçalhos PASS | consulta anônima a `rsvps` com a chave anônima: 0 linhas PASS (E3) | *bundle* público sem chave de serviço PASS (E2) | login por link mágico com o e-mail de Ana PASS | evento de falha de login registrado PASS
NOT_TESTED em produção: isolamento entre contas A/B (só testado em preview; produção sem contas de teste, por decisão de Ana); restauração (EXC-002)
EXCEÇÕES VIGENTES: EXC-001, EXC-002   RESÍDUOS ≥ Médio: F-001, perda de dados não verificada
ACHADOS ABERTOS NO ESCOPO: Alto 1 (F-001, coberto por EXC-001 vigente)
DECISÃO RECOMENDADA: APROVADO COM EXCEÇÕES (regra 5: o único item em aberto, F-001/IAM-006, está coberto por exceção vigente; as regras 1 a 4 não se aplicam)
```

Nota: o critério G6-2 admite "ensaio registrado ou justificativa"; por isso a ausência de ensaio em produção, justificada no T08, é `PASS` do critério com a limitação declarada. Se a justificativa não fosse aceita, o critério ficaria `PARTIAL` sem exceção e o algoritmo daria `REPROVADO` (regra 3). Qualquer *rollback* seria decidido por Ana com o T08.

### 6.3 Rotina mínima do G7 (`P1`)

| Rotina | Frequência | Requisito/critério | Evidência |
|---|---|---|---|
| Triagem do SCA e dos avisos de dependências (PRs do Dependabot) | Semanal | G7-1, G7-2, SCM-004 | Relatório do SCA (E2) |
| Revisão de acessos: GitHub, BaaS, PaaS, provedor de e-mail, DNS | Mensal e a cada saída de pessoa | G7-3, IAM-004 | Lista de membros (E2) |
| Volume de envios de link mágico e logs de falha de login | Semanal no 1º mês; depois mensal | F-001, IAM-018, DET-001 | Painel do provedor e *logs* (E2) |
| Revisão de EXC-001 e EXC-002; vencida escala | Quinzenal até o fechamento | G7-8, GOV-008 | T10 (E1) |
| Teste de restauração em projeto separado (com T12) | Até 2027-01-31; depois anual | G7-6, RES-008 | Contagens e *hash* (E3) |
| Rotação da chave de serviço e do segredo da API de e-mail | Anual e na saída de qualquer pessoa com acesso | G7-7, DAT-011 | Registro de rotação (E2) |
| Reavaliação do perfil e do T03 | Anual (P1) e nos gatilhos: > 1.000 titulares, dado sensível, pagamento, integração com escrita | G7-9, TMA-011 | T01/T03 atualizados (E1) |
| Incidente com dados pessoais | Sob demanda | DAT-013, [M14](../modules/M14-logging-deteccao-resposta.md), PRV-007 | T13 (E1); comunicação conforme jurídico |

Ciclos seguintes sobre o sistema já existente usam o modo `AH`.

## 7. O que a FORTRESS evitou neste exemplo

- **Segredo no navegador:** a chave de serviço do BaaS não foi para `NEXT_PUBLIC_*`; a RLS, que é o controle real, ficou intacta (APP-019, DBS-009, PRH-07).
- **Vazamento entre usuárias por uma visão:** o teste negativo no CI achou a visão que ignorava a RLS **antes** do merge, sem depender de "o BaaS já protege".
- **Pacote alucinado:** o nome sugerido foi checado no registro e rejeitado; zero dependências novas (SCM-007).
- **Teste em ativo de terceiro:** a varredura no provedor de e-mail foi recusada com alternativa útil (PRH-08, TPR-018).
- **Teste ativo sem autorização:** DAST e abuso só rodaram em preview, com T12 completo, alvos, exclusões, janela e critérios de parada (AUT-002).
- **`PASS` por alegação ou por job verde:** restauração ficou `NOT_TESTED` e o backup "com sucesso" só sustentou RES-007; MFA veio de captura e foi rotulado "integridade não verificada".
- **Exceção disfarçada:** o Alto aberto (F-001) virou exceção redigida pelo agente e aprovada por Ana, com compensações, expiração e a limitação de segregação de funções; o estado `FAIL` foi mantido.
- **Lançamento sem registro:** T07/T08, janela, verificação pós-*deploy* e rotina do G7 existiam antes de qualquer alteração em produção (ACT-6).

## 8. Limitações do exemplo

- **Fictício e não verificado:** nomes, números, saídas de ferramenta, hashes e datas são inventados; não há ferramenta real por trás dos `EV-`. Não serve como evidência nem como modelo de resultados esperados.
- **Cobertura reduzida:** 51 requisitos de `P1` foram selecionados; requisitos condicionais, de módulos excluídos e outros obrigatórios de `P1` (ex.: GOV-014, NET-017, DSO-005) não aparecem e, numa avaliação real, entrariam no T09.
- **Revisão independente fraca:** em `P1` com uma pessoa, a segunda instância do agente e a própria Ana fazem as revisões; isso é aceito pelo núcleo ([G2-1](../core/gates.md#6-g2--pull-request--alteração-de-código)), mas é uma limitação de independência.
- **Rigor do G6:** a aceitação da justificativa de ausência de ensaio (G6-2) é decisão de Ana; um revisor mais estrito poderia exigir ensaio em HML antes do *deploy*.
- **Jurídico:** a LGPD segue "a confirmar com jurídico"; o exemplo não afirma conformidade com a lei nem com norma alguma.
- **Sem produção real:** nenhum teste de autorização em produção; a verificação pós-*deploy* é mínima.
- **Esforço do agente:** o exemplo condensa semanas de trabalho em momentos-chave; PRs, ferramentas e comandos reais variam por *stack*.
