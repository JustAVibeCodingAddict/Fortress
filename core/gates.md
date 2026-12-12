# Gates de Segurança por Fase

| Campo | Valor |
|---|---|
| ID | CORE-GAT |
| Versão | 1.0.0-rc.1 |
| Proprietário lógico | Chief Security Architect |
| Última atualização | 2026-12-05 |
| Escopo | Definição dos gates G0–G7: critérios de processo, método, ferramentas, evidência, aprovação, exceções, responsável e ação em caso de falha; algoritmo de decisão |
| Dependências | [evidencias-estados.md](evidencias-estados.md), [risco-excecoes.md](risco-excecoes.md), [autorizacao-mudancas.md](autorizacao-mudancas.md), checklists gerados em [../checklists/](../checklists/README.md) |

## Sumário
1. [Como os gates funcionam](#1-como-os-gates-funcionam)
2. [Algoritmo de decisão](#2-algoritmo-de-decisão)
3. [Visão geral](#3-visão-geral)
4. [G0 — Intake, escopo e autorização](#4-g0--intake-escopo-e-autorização)
5. [G1 — Descoberta e arquitetura](#5-g1--descoberta-e-arquitetura)
6. [G2 — Pull request / alteração de código](#6-g2--pull-request--alteração-de-código)
7. [G3 — Build e dependências](#7-g3--build-e-dependências)
8. [G4 — Infraestrutura como código](#8-g4--infraestrutura-como-código)
9. [G5 — Testes pré-release](#9-g5--testes-pré-release)
10. [G6 — Deploy e mudança em produção](#10-g6--deploy-e-mudança-em-produção)
11. [G7 — Operação contínua](#11-g7--operação-contínua)
12. [Registro de decisão de gate](#12-registro-de-decisão-de-gate)
13. [Histórico de alterações](#13-histórico-de-alterações)

---

## 1. Como os gates funcionam

- Um gate é um **ponto de decisão** entre fases. Ele combina dois conjuntos de critérios:
  1. **critérios de processo** do próprio gate (seções 4–11 deste documento, IDs `Gn-k`);
  2. **requisitos de domínio** dos módulos mapeados ao gate (campo `Gates` dos requisitos), listados nos checklists gerados `checklists/gate-Gn.md`, filtrados pelos módulos aplicáveis e pelo perfil.
- **Quem decide:** sempre uma **pessoa** — o responsável indicado em cada gate (em `P1`, normalmente o dono do sistema). O agente prepara o pacote de evidências e **recomenda**; nunca registra a decisão final. Bloqueios automáticos de CI (*fail-closed*) são permitidos; aprovações automáticas não.
- **Significado honesto:** `APROVADO` quer dizer "as evidências disponíveis satisfazem os critérios do gate no escopo declarado". Não quer dizer "seguro" nem "sem vulnerabilidades".
- Gates são cumulativos por fase, mas podem ser executados de forma contínua (ex.: `G2`/`G3` a cada *pull request*).
- **O estado no checklist de um gate refere-se ao critério verificável naquela fase.** Em `G0` e `G1`, um requisito de domínio é avaliado pela sua **incorporação** ao escopo, ao desenho ou ao plano (selecionado, com dono, refletido na arquitetura e no plano de testes; força `E1`/`E2`); a **efetividade** é verificada (`E2`/`E3`) nos gates seguintes em que o requisito aparece. Requisito mapeado apenas a `G0`/`G1` é avaliado integralmente nessa fase.

## 2. Algoritmo de decisão

Definições usadas abaixo:
- **Item em aberto:** critério de processo ou requisito `OBRIGATÓRIO` aplicável em `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED`; recomendação `CONDICIONAL` com gatilho presente que não foi adotada nem tem decisão registrada.
- **Achado confirmado:** confiança Alta ou Média ([risco-excecoes.md](risco-excecoes.md#5-confiança-do-achado)). **Hipótese:** confiança Baixa.
- **Exceção vigente:** aprovada pela autoridade exigida, dentro do prazo e com controles compensatórios já verificados. Achados **Médio** e **Baixo** que estejam no plano de correção aprovado (T06), com responsável e prazo dentro do SLA, contam como exceção temporária quando registrados no T10 com referência ao item `REM-` ([risco-excecoes.md](risco-excecoes.md#9-exceções)).

Aplicar na ordem; a **primeira** regra cuja condição for verdadeira define a decisão:

1. Algum achado **Crítico** confirmado e aberto no escopo do gate → **`REPROVADO`**. Se a organização decidir prosseguir mesmo assim, o registro mostra "REPROVADO — prosseguimento por decisão de risco `EXC-NNN`"; a FORTRESS nunca converte essa situação em aprovação.
2. Algum achado **Alto** confirmado e aberto sem exceção vigente → **`REPROVADO`** em `G5` e `G6` (em todos os perfis; em `P1` a exceção pode ser aprovada pelo dono do sistema) e nos demais gates em que o achado estiver no escopo.
3. Algum item em aberto em `FAIL`/`PARTIAL` sem exceção vigente → **`REPROVADO`**.
4. Algum item em aberto em `NOT_TESTED`/`BLOCKED` sem exceção vigente, ou alguma **hipótese** de severidade Crítico ou Alto no escopo ainda não verificada → **`BLOQUEADO`** (evidência insuficiente para decidir).
5. Existe **ao menos um** item em aberto e **todos** estão cobertos por exceção vigente → **`APROVADO COM EXCEÇÕES`**.
6. **Não há** item em aberto: todos os critérios de processo e requisitos obrigatórios aplicáveis estão em `PASS` ou `NOT_APPLICABLE` justificado, e nenhum achado Crítico/Alto está aberto → **`APROVADO`**.
7. Qualquer outra combinação → **`BLOQUEADO`** (falha segura).

Salvaguardas adicionais:
- O risco residual de item `NOT_TESTED`/`BLOCKED` coberto por exceção é pontuado como se estivesse em `FAIL` (pior caso plausível).
- Em `G5`/`G6` de `P2`/`P3`, se mais de 10% dos requisitos obrigatórios aplicáveis estiverem sob exceção, a decisão exige a autoridade do nível acima ([risco-excecoes.md](risco-excecoes.md#8-opções-de-tratamento-de-risco)) e o bloco de gate declara essa proporção.
- `PASS` por amostragem, `PASS` com evidência fornecida pelo usuário e `PASS` com revisão não independente são contados **separadamente** no registro do gate.

Casos de teste do algoritmo (devem ser preservados em qualquer revisão deste texto):

| Situação | Decisão esperada |
|---|---|
| Todos os itens em `PASS`/`NOT_APPLICABLE`, nenhum achado aberto | `APROVADO` (regra 6) |
| Um obrigatório em `FAIL` coberto por exceção vigente; nada mais em aberto | `APROVADO COM EXCEÇÕES` (regra 5) |
| Um obrigatório em `NOT_TESTED` sem exceção | `BLOQUEADO` (regra 4) |
| Hipótese de RCE (Crítico, confiança Baixa) em ativo exposto | `BLOQUEADO` (regra 4) até verificar |
| Achado Alto confirmado sem exceção em `P1`, em `G5` | `REPROVADO` (regra 2) |
| Achado Crítico confirmado coberto por exceção | `REPROVADO` (regra 1), com "prosseguimento por decisão de risco" se a organização decidir |
| Achado Médio no T06 aprovado, no prazo, registrado no T10 | `APROVADO COM EXCEÇÕES` (regra 5) |

## 3. Visão geral

| Gate | Quando | Responsável pela decisão | Entradas principais | Saídas |
|---|---|---|---|---|
| G0 | Antes de qualquer atividade sobre sistemas | Solicitante/dono do sistema | Pedido, contexto | T01, autorizações (`AUT-`), módulos selecionados |
| G1 | Antes de construir (SB) ou de avaliar a fundo (AH) | Arquiteto/líder técnico + revisor de segurança | T01 | T02, T03, T04 inicial, requisitos selecionados |
| G2 | A cada alteração de código | Revisores do PR | *Diff*, testes | Revisão registrada, resultados SAST/segredos |
| G3 | A cada *build* promovível | Plataforma/DevOps | Código aprovado | Artefato, SCA, SBOM, assinatura/proveniência |
| G4 | A cada mudança de IaC | Plataforma/infra | IaC, *plan* | Varredura, *plan* aprovado |
| G5 | Antes de lançamento/*release* | Liderança de segurança + dono do produto | Artefato candidato | T09 executado, T11, riscos residuais, recomendação |
| G6 | A cada mudança em produção | Gestão de mudanças/dono do sistema | T07, T08 | Mudança executada e verificada |
| G7 | Continuamente | Dono do sistema + operações de segurança | Telemetria, calendário | Métricas, reverificações, escalonamentos |

## 4. G0 — Intake, escopo e autorização

| ID | Critério | Método | Ferramentas possíveis | Evidência | Aprovação |
|---|---|---|---|---|---|
| G0-1 | Intake registrado: sistema, objetivo, responsável, modo (`SB`/`AH`), perfil com justificativa, nível de esforço | ACT-0/ACT-1: entrevista e leitura | [T01](../templates/T01-intake-projeto.md) | T01 preenchido (E1) | Campos preenchidos ou premissas conservadoras registradas |
| G0-2 | Autorização para cada classe de ação prevista (`ACT-2` por escrito; `ACT-3` com T12) | ACT-1: conferir registro | [T12](../templates/T12-autorizacao-regras-engajamento.md) | `AUT-` registrado (E1) | Toda ação planejada `ACT-2+` tem autorização válida |
| G0-3 | Módulos aplicáveis selecionados; exclusões justificadas | ACT-1 | [triagem-perfis.md](triagem-perfis.md), [aplicabilidade](../matrices/aplicabilidade.md) | Lista de módulos com justificativas (E1) | Nenhuma exclusão sem justificativa |
| G0-4 | Tipos de dados tratados e exposição (internet, interna, híbrida) registrados para definir o perfil | ACT-0/ACT-1 | [T01](../templates/T01-intake-projeto.md), [M07](../modules/M07-dados-criptografia-chaves-segredos.md) | Seção de dados e exposição do T01 (E1) | Dados e exposição declarados; questões legais ficam fora do escopo da skill |
| G0-5 | Contatos técnico e de emergência definidos para atividades em sistemas em execução | ACT-1 | T12 | Contatos registrados (E1) | Presentes quando houver `ACT-2+` em sistemas vivos |
| G0-6 | Premissas e limitações iniciais registradas | ACT-0 | T01 | Seção de premissas (E1) | Presente |

- **Exceções:** nenhuma para autorização: sem `AUT-`, não há teste em sistema vivo. Informações faltantes viram premissas conservadoras.
- **Responsável:** solicitante/dono do sistema; o agente prepara.
- **Em caso de falha:** permanecer em `ACT-0`/`ACT-1` (orientação e análise de material fornecido) até a pendência ser resolvida.

## 5. G1 — Descoberta e arquitetura

| ID | Critério | Método | Ferramentas possíveis | Evidência | Aprovação |
|---|---|---|---|---|---|
| G1-1 | Inventário de ativos, dados e identidades com donos | ACT-1/ACT-2 | [T02](../templates/T02-inventario-ativos.md), CSPM, inventários de cloud | T02 (E1/E2) | Ativos do escopo com dono e classificação |
| G1-2 | Diagrama de fluxo de dados com fronteiras de confiança | ACT-1 | Threat Dragon, diagramas como código | DFD versionado (E1) | Fronteiras e fluxos de dados sensíveis representados |
| G1-3 | Modelo de ameaças com ameaças priorizadas e mitigação mapeada a requisitos | ACT-1 | [T03](../templates/T03-modelo-ameacas.md), [M02](../modules/M02-modelagem-ameacas-arquitetura.md) | T03 (E1) | Toda ameaça Alto/Crítico tem mitigação ou risco registrado |
| G1-4 | Requisitos de segurança e privacidade selecionados por módulo e perfil | ACT-1 | Checklists de gate, [rastreabilidade](../matrices/rastreabilidade.md) | Lista de requisitos aplicáveis (E1) | Cobre todos os módulos aplicáveis |
| G1-5 | Decisões arquiteturais de segurança registradas e revisadas por papel independente (`P2`/`P3`) | ACT-1 | ADRs | ADR + registro de revisão (E1) | Revisor diferente do autor |
| G1-6 | Riscos iniciais registrados | ACT-1 | [T04](../templates/T04-registro-riscos.md) | T04 (E1) | Riscos com dono e tratamento proposto |

- **Exceções:** profundidade proporcional ao perfil (ver [M02](../modules/M02-modelagem-ameacas-arquitetura.md)); ausência total de modelo de ameaças não é excepcionável em `P2`/`P3`.
- **Responsável:** arquiteto/líder técnico, com revisor de segurança.
- **Em caso de falha:** `SB` não inicia a construção dos componentes afetados; `AH` não passa à priorização sem mapa mínimo do estado atual.

## 6. G2 — Pull request / alteração de código

| ID | Critério | Método | Ferramentas possíveis | Evidência | Aprovação |
|---|---|---|---|---|---|
| G2-1 | Revisão por alguém diferente do autor. Código gerado por IA: ≥ 1 revisor **humano** em todos os perfis (M18); código escrito por pessoa em `P1`: agente revisor distinto com checklist é aceitável, registrando a limitação; `P2`: ≥ 1 humano; `P3`: ≥ 2 ou CODEOWNERS em caminhos sensíveis. Agente revisor nunca substitui o humano exigido | ACT-1 | Plataforma de PR | Registro da revisão (E2) | Revisão concluída sem pendências de segurança |
| G2-2 | SAST no *diff* sem achados novos Crítico/Alto não tratados | ACT-2 | Semgrep, CodeQL, SonarQube | Saída com versão e regras (E2) | Zero Crítico/Alto novos abertos |
| G2-3 | *Secret scanning* sem segredos | ACT-2 | gitleaks, trufflehog **com verificação ativa desligada** (ex.: `--no-verification`), *push protection*; a validade de um segredo é confirmada pelo dono dele, nunca pelo agente (PRH-10) | Saída (E2) | Nenhum segredo; vazamento → playbook de [M07](../modules/M07-dados-criptografia-chaves-segredos.md) |
| G2-4 | Dependências novas/alteradas avaliadas | ACT-2 | OSV-Scanner, Dependabot, Renovate | Saída SCA (E2) | Conforme [M13](../modules/M13-cadeia-suprimentos-dependencias.md) |
| G2-5 | Testes automatizados, incluindo testes de segurança relevantes (ex.: autorização dos *endpoints* alterados) | ACT-2 | Framework de testes | Resultado do CI (E2/E3) | Testes passam |
| G2-6 | Modelo de ameaças atualizado se a mudança altera fronteiras, fluxos ou dados | ACT-1 | T03 | T03 atualizado (E1) | Atualizado ou declarado "sem impacto" com justificativa |
| G2-7 | Código gerado por IA identificado e revisado com o mesmo rigor | ACT-1 | Plataforma de PR | Registro (E1/E2) | Conforme [M18](../modules/M18-ia-llm-agentes.md) |

- **Exceções:** achado de ferramenta classificado como falso positivo exige justificativa registrada e revisão.
- **Responsável:** revisores do PR/líder técnico.
- **Em caso de falha:** *merge* bloqueado.

## 7. G3 — Build e dependências

| ID | Critério | Método | Ferramentas possíveis | Evidência | Aprovação |
|---|---|---|---|---|---|
| G3-1 | *Build* em ambiente controlado e isolado | ACT-1/ACT-2 | CI com *runners* efêmeros | Configuração do pipeline (E2) | Conforme [M12](../modules/M12-devsecops-cicd-repositorios.md) |
| G3-2 | Dependências fixadas com integridade verificada e de fontes confiáveis | ACT-2 | *Lockfiles*, *registry* privado | *Lockfile*/config (E2) | Conforme [M13](../modules/M13-cadeia-suprimentos-dependencias.md) |
| G3-3 | Sem vulnerabilidade Crítico/Alto explorável sem tratamento; nenhuma do CISA KEV | ACT-2 | Grype, Trivy, OSV-Scanner | Saída SCA (E2) | Zero não tratadas |
| G3-4 | SBOM gerado e armazenado (`P2`/`P3`) | ACT-2 | Syft, CycloneDX/SPDX *tooling* | SBOM (E2) | SBOM do artefato disponível |
| G3-5 | Assinatura e proveniência do artefato conforme perfil | ACT-2 | cosign, slsa-verifier | Atestação (E2) | Conforme [M13](../modules/M13-cadeia-suprimentos-dependencias.md) |
| G3-6 | Imagens de container varridas | ACT-2 | Trivy, Grype | Saída (E2) | Conforme [M11](../modules/M11-cloud-containers-kubernetes-iac.md) |

- **Exceções:** vulnerabilidade sem correção disponível pode seguir com mitigação verificada e exceção.
- **Responsável:** plataforma/DevOps.
- **Em caso de falha:** artefato não é promovido.

## 8. G4 — Infraestrutura como código

| ID | Critério | Método | Ferramentas possíveis | Evidência | Aprovação |
|---|---|---|---|---|---|
| G4-1 | Varredura de IaC com *policy as code* sem violações Crítico/Alto | ACT-2 | Checkov, KICS, Trivy, Conftest | Saída (E2) | Zero não tratadas |
| G4-2 | *Plan* revisado e aprovado por pessoa diferente do autor (`P2`/`P3`) | ACT-1 | Terraform/OpenTofu, Pulumi, Bicep | Registro de aprovação (E2) | Aprovado antes do *apply* |
| G4-3 | Sem segredos em IaC; *state* protegido | ACT-2 | gitleaks, configuração do *backend* | Saída e configuração (E2) | Conforme [M11](../modules/M11-cloud-containers-kubernetes-iac.md) |
| G4-4 | Menor privilégio, sem exposição pública não intencional, criptografia habilitada | ACT-2 | Varredores IaC, analisadores de acesso | Saída (E2) | Conforme módulos aplicáveis |

- **Exceções:** regras de varredura suprimidas exigem justificativa versionada e expiração.
- **Responsável:** plataforma/infraestrutura.
- **Em caso de falha:** sem *apply*.

## 9. G5 — Testes pré-release

| ID | Critério | Método | Ferramentas possíveis | Evidência | Aprovação |
|---|---|---|---|---|---|
| G5-1 | Plano de testes executado conforme perfil | ACT-2/ACT-3 | [T09](../templates/T09-plano-testes.md), [M20](../modules/M20-testes-validacao-auditoria.md) | Resultados (E2/E3) | Todos os testes planejados com estado registrado |
| G5-2 | Testes de autorização e de abuso das funcionalidades críticas | ACT-3 com T12 | Contas de teste, ZAP/Burp | Registro (E3) | Sem falhas abertas |
| G5-3 | DAST/*pentest* conforme perfil | ACT-3 com T12 | ZAP, Burp, terceiros | Relatório (E2/E3) | Achados triados |
| G5-4 | *Logs* e alertas dos eventos de segurança principais validados | ACT-3 com T12 em HML | SIEM | Evento de teste → alerta (E3) | Conforme [M14](../modules/M14-logging-deteccao-resposta.md) |
| G5-5 | *Backup* e restauração validados para dados novos ou alterados (`P2`/`P3`) | ACT-3 com T12 em HML | Ferramentas de *backup* | Restauração (E3) | Conforme [M15](../modules/M15-backup-continuidade-resiliencia.md) |
| G5-6 | Requisitos de privacidade verificados (RIPD quando exigida) | ACT-1/ACT-2 | [M16](../modules/M16-privacidade-protecao-dados.md) | Registro (E1/E2) | Conforme M16 |
| G5-7 | Achados classificados; nenhum Crítico aberto; Alto somente com exceção vigente (todos os perfis) | ACT-1 | T04, T05 | Registro (E1) | Algoritmo da seção 2 |
| G5-8 | Relatório de evidências e riscos residuais; recomendação de lançamento | ACT-0/ACT-1 | [T11](../templates/T11-relatorio-evidencias.md), [T05](../templates/T05-relatorio-auditoria.md) | Relatório (E1) | Inclui `NOT_TESTED`/`BLOCKED` relevantes |

- **Exceções:** apenas formais (T10), com controles compensatórios.
- **Responsável:** liderança de segurança/QA e dono do produto.
- **Em caso de falha:** lançamento não recomendado; o agente explica o bloqueio e o caminho para resolvê-lo.

## 10. G6 — Deploy e mudança em produção

| ID | Critério | Método | Ferramentas possíveis | Evidência | Aprovação |
|---|---|---|---|---|---|
| G6-1 | Mudança aprovada por pessoa autorizada (≠ implementador em `P2`/`P3`) e janela definida; para lançamento, T07 cita a decisão do G5 e, se ela não for `APROVADO`/`APROVADO COM EXCEÇÕES`, a decisão de risco (`EXC-`) e seu aprovador | ACT-1 | [T07](../templates/T07-aprovacao-mudanca.md) | T07 aprovado (E1) | Aprovação válida e dentro da janela |
| G6-2 | Plano de *rollback* com gatilhos objetivos, ensaiado quando viável | ACT-1/ACT-3 | [T08](../templates/T08-plano-rollback.md) | T08 (E1) e ensaio (E3) | Presente; ensaio registrado ou justificativa |
| G6-3 | *Backup* verificado quando dados/configuração forem afetados | ACT-2 | Ferramentas de *backup* | Registro (E2) | Verificado antes da janela |
| G6-4 | Monitoramento ativo e critérios de parada definidos | ACT-1 | Observabilidade | Painel/alertas (E2) | Definidos |
| G6-5 | Artefato implantado é o artefato verificado (*digest*/assinatura) | ACT-2 | cosign, *admission control* | Verificação (E2) | Correspondência confirmada |
| G6-6 | Verificação pós-mudança (funcional e de segurança) | ACT-2 | *Smoke tests*, checagens de configuração | Resultado (E2/E3) | Sem regressão de segurança |
| G6-7 | Comunicação às partes afetadas | ACT-0 | Canal definido | Registro (E1) | Realizada |

- **Exceções:** mudança emergencial segue [autorizacao-mudancas.md](autorizacao-mudancas.md#8-mudança-emergencial-e-incidente-ativo), com registro retroativo.
- **Responsável:** gestão de mudanças/dono do sistema.
- **Em caso de falha:** não implantar; se já implantado e um gatilho de *rollback* disparar, executar T08.

## 11. G7 — Operação contínua

| ID | Critério | Método | Ferramentas possíveis | Evidência | Aprovação |
|---|---|---|---|---|---|
| G7-1 | Varredura contínua de vulnerabilidades e prazos de correção cumpridos | ACT-2 | Varredores, painel de SLAs | Relatório periódico (E2) | Sem vencidos sem exceção |
| G7-2 | *Patching* de SO, *runtime*, imagens e dependências dentro dos prazos | ACT-2 | Gestão de *patches* | Relatório (E2) | Conforme [M09](../modules/M09-sistemas-operacionais-endpoints.md), [M13](../modules/M13-cadeia-suprimentos-dependencias.md) |
| G7-3 | Revisões de acesso (gerais e privilegiadas) realizadas | ACT-1/ACT-2 | IdP, PAM | Registro (E2) | Conforme [M03](../modules/M03-identidade-autenticacao-autorizacao.md), [M04](../modules/M04-pam-sod-insider-risk.md) |
| G7-4 | Monitoramento e triagem de alertas funcionando, incluindo saúde das fontes de *log* | ACT-2/ACT-3 | SIEM | Métricas e teste de detecção (E2/E3) | Conforme [M14](../modules/M14-logging-deteccao-resposta.md) |
| G7-5 | Prontidão de resposta a incidentes (plano atualizado, exercícios conforme perfil) | ACT-1 | Plano de IR | Registro de exercício (E1) | Conforme M14 |
| G7-6 | Testes de restauração conforme calendário | ACT-3 com T12 | Ferramentas de *backup* | Restauração (E3) | Conforme [M15](../modules/M15-backup-continuidade-resiliencia.md) |
| G7-7 | Rotação de chaves e segredos conforme política | ACT-2 | KMS, cofre | Registro (E2) | Conforme [M07](../modules/M07-dados-criptografia-chaves-segredos.md) |
| G7-8 | Exceções revisadas; vencidas escaladas | ACT-1 | [T10](../templates/T10-registro-excecoes.md) | Registro (E1) | Nenhuma vencida sem escalonamento |
| G7-9 | Reavaliação disparada por gatilhos (mudança relevante, incidente, ameaça crítica nova) e periodicamente | ACT-1 | Calendário de reavaliação | Registro (E1) | `P1` anual; `P2` semestral; `P3` trimestral para sistemas críticos |
| G7-10 | Métricas reportadas à governança | ACT-0/ACT-1 | Painel | Relatório (E1) | Conforme [M01](../modules/M01-governanca-risco-politicas.md) |

- **Exceções:** prazos vencidos exigem exceção formal ou escalonamento.
- **Responsável:** dono do sistema e operações de segurança.
- **Em caso de falha:** abrir achados com prazo; escalar conforme [risco-excecoes.md](risco-excecoes.md).

## 12. Registro de decisão de gate

O agente produz, para cada decisão de gate, um bloco neste formato (pode compor o T05 ou o T11):

```text
GATE: G5 — Testes pré-release        DATA: 2026-12-05      ESCOPO: app-web v2.3 (HML)
PERFIL: P2      MODO: SB             DECISOR: <nome/papel>  PREPARADO POR: <agente/papel>
CRITÉRIOS DE PROCESSO: G5-1 PASS | G5-2 FAIL (F-007) | G5-3 PASS | G5-4 NOT_TESTED | ...
REQUISITOS DE DOMÍNIO: 41 PASS | 2 FAIL | 1 PARTIAL | 3 NOT_TESTED | 0 BLOCKED | 6 NOT_APPLICABLE
ACHADOS ABERTOS: Crítico 0 | Alto 1 (F-007) | Médio 3 | Baixo 2
EXCEÇÕES VIGENTES: nenhuma
DECISÃO RECOMENDADA: REPROVADO (regra 2: F-007, achado Alto confirmado sem exceção; regra 3: G5-2 em FAIL sem exceção)
DECISÃO DE RISCO: nenhuma (se a organização prosseguir apesar de REPROVADO: EXC-NNN, aprovador, itens cobertos e itens NÃO cobertos)
PARA DESBLOQUEAR: corrigir F-007 e retestar (EV-), ou exceção aprovada por autoridade da seção 8 de risco-excecoes.md
LIMITAÇÕES: sem acesso à produção; G5-4 BLOCKED — SIEM de HML indisponível; destrava: time de plataforma provisiona o conector
```

## 13. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-05 | Chief Security Architect | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Chief Security Architect | Algoritmo de decisão reescrito com falha segura e casos de teste; hipóteses Crítico/Alto bloqueiam; Alto bloqueia G5/G6 em todos os perfis; G0/G1 avaliam incorporação; G2-1 exige humano para código gerado por IA; G2-3 sem verificação ativa de segredos; G6-1 cita G5 (revisões REV-A e exemplos) |
