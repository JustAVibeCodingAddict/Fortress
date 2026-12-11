# M20 — Testes, validação, auditoria e evidências

| Campo | Valor |
|---|---|
| ID | M20 |
| Código de requisitos | TST |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Security Testing & Verification |
| Autor | Subagente Security Testing & Verification (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Estratégia e programa de testes de segurança (SAST, DAST, IAST, SCA, fuzzing, pentest, red/purple team), dados e ambientes de teste, varredura contínua de vulnerabilidades, verificação de correções, auditoria e independência, e gestão de evidências de teste. |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), [triagem-perfis.md](../core/triagem-perfis.md), M01, M03, M05, M06, M11, M12, M13, M14, M16, M18, M19 |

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

**Objetivo.** Definir o **programa** que descobre, prova e acompanha falhas de segurança: quais testes executar por perfil, em que ambiente, com que autorização, com que dados, como registrar o que foi e o que **não** foi testado, como verificar correções e como auditar de forma independente. Os estados (`PASS`, `FAIL`, `NOT_TESTED` etc.), a força de evidência e o registro `EV-NNN` são definidos em [evidencias-estados.md](../core/evidencias-estados.md); este módulo define o programa que os aplica. Premissa central: **ausência de achados não prova que o sistema é seguro**; ela só descreve o que a ferramenta ou o testador conseguiu observar dentro da cobertura declarada.

**Cobre:**
- Estratégia de testes por perfil e plano de testes ([T09](../templates/T09-plano-testes.md)).
- Tipos de teste: SAST, SCA, *secret scanning*, IaC scanning, varredura de containers, DAST (baseline passivo e ativo), IAST, *fuzzing*, revisão manual de código, matriz de autorização, lógica de negócio e casos de abuso, *pentest*, *red/purple team*, revisão de configuração cloud, mobile, coordenação de testes de IA e físicos.
- Ambientes e dados de teste, critérios de parada, autorização de testes ativos ([T12](../templates/T12-autorizacao-regras-engajamento.md)).
- Qualidade das ferramentas (configuração, cobertura), triagem de falsos positivos e supressões.
- Verificação de correções, reteste e testes de regressão de segurança.
- Programa contínuo de varredura de vulnerabilidades e acompanhamento de prazos.
- Auditorias internas e externas, independência, amostragem, qualidade de *pentests* de terceiros.
- Gestão de evidências de teste ([T11](../templates/T11-relatorio-evidencias.md)) e relatórios ([T05](../templates/T05-relatorio-auditoria.md)).
- Recebimento e triagem de relatos externos de vulnerabilidade (fluxo interno) e *bug bounty* condicional.

**Não cobre (módulo dono):**
- Política de divulgação de vulnerabilidades (VDP, `security.txt`), métricas organizacionais e programa de segurança: M01.
- Definição de controles de código seguro, lógica de negócio e cabeçalhos: M05; autorização de APIs: M06; modelo de autorização: M03. Este módulo define **como testá-los**, não o controle.
- Integração de varreduras no pipeline e limiares de bloqueio como automação: M12 (aqui, o que testar, cobertura e triagem). Política de dependências, SBOM e VEX: M13.
- Escaneamento de IaC como política, admission control e cluster: M11. Detecção, resposta e forense de incidentes: M14.
- Conteúdo de *red teaming* de IA (técnicas, métricas): M18. Testes de segurança física: M19. Privacidade e RIPD: M16.
- Pontuação de severidade, prazos e exceções: [risco-excecoes.md](../core/risco-excecoes.md) (core).

**Sistemas abrangidos:** aplicações web, APIs, mobile, serviços e infraestrutura cloud/on-premises, pipelines, componentes de IA e instalações físicas (por coordenação), em modo `SB` ou `AH`.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Falsa sensação de segurança | Relatório sem achados é lido como "sistema seguro"; módulos inteiros não foram varridos | Decisão de lançamento baseada em ausência de evidência | TST-001, TST-010, TST-012, TST-018 |
| Teste ativo sem autorização ou fora do escopo | DAST ativo contra ativo de terceiros ou contra produção sem janela (ATT&CK: não aplicável ao defensor; risco legal e operacional) | Indisponibilidade, responsabilização legal | TST-002, TST-004 |
| Degradação causada pelo teste | *Fuzzing* ou varredura agressiva derruba serviço compartilhado | Indisponibilidade, perda de dados | TST-003, TST-004, TST-C02 |
| Vazamento de dados reais pelo teste | Homologação com cópia de produção; evidência com dados pessoais em repositório aberto | Incidente de privacidade (LGPD) | TST-003, TST-004, TST-017 |
| Quebra de controle de acesso não detectada (OWASP Top 10:2025 — Broken Access Control; API1/API3/API5) | IDOR em endpoint crítico; ferramenta automática não entende o modelo de papéis | Acesso a dados de outros usuários | TST-008, TST-013 |
| Falha de lógica de negócio | Cupom reutilizável, fluxo de pagamento fora de ordem | Fraude financeira | TST-009 |
| Ferramenta mal configurada | SAST sem as regras da linguagem; DAST sem autenticação | Falsos negativos silenciosos | TST-005, TST-007, TST-010 |
| Supressão indevida de achados | `nosec` em massa para "passar" o gate (anti-padrão) | Vulnerabilidade conhecida em produção | TST-011 |
| Correção não verificada | Ticket fechado sem reteste; regressão em release seguinte | Vulnerabilidade reaberta | TST-015, TST-016 |
| Vulnerabilidade conhecida sem prazo | CVE explorada (KEV) em ativo exposto sem tratamento | Comprometimento (ATT&CK: Exploit Public-Facing Application) | TST-016 |
| Auditor sem independência | Equipe que implementou também atesta o controle | Conclusão enviesada | TST-019 |
| *Pentest* de baixa qualidade | Escopo vago, sem metodologia, sem reteste | Falsa garantia contratada | TST-014 |
| Evidência adulterada ou perdida | Saída de ferramenta editada; artefato sem hash | Auditoria inconclusiva | TST-017 |
| Relato externo ignorado | Pesquisador reporta falha e não recebe resposta | Exposição pública, dano reputacional | TST-020 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo sistema com código, configuração ou infraestrutura sob responsabilidade do usuário, em `SB` (testes previstos desde o design e executados antes de G5) e em `AH` (testes como mecanismo de descoberta e reverificação).

**`NOT_APPLICABLE`** (justificativa factual verificável):
- TST-007 (DAST) e TST-008 (matriz de autorização): sistema sem interface exposta em rede nem autenticação (ex.: biblioteca ou ferramenta de linha de comando). Exemplo aceitável: "repositório contém apenas biblioteca sem *endpoints*; inventário T02 não lista serviços em execução".
- TST-C04 (mobile): nenhum aplicativo móvel no escopo.
- TST-C01 (red/purple team): apenas `P3` com capacidade de detecção e resposta existente.

**Profundidade por perfil** (regra do máximo, [triagem-perfis.md](../core/triagem-perfis.md)):

| Perfil | Profundidade |
|---|---|
| `P1` | SAST + SCA + *secret scanning* em todo *commit*/PR; IaC e containers se existirem; DAST passivo/*baseline* (`ACT-2` fora de produção, com limites explícitos; em produção, `ACT-3` com T12) em alvo autorizado; testes de autorização dos *endpoints* críticos com contas de teste (`ACT-3` com T12, de preferência em local/HML); triagem e reteste pelo próprio time com a limitação declarada. |
| `P2` | Tudo de `P1`; DAST autenticado em HML (`ACT-3` com T12); verificação por amostragem contra OWASP ASVS 5.0 nível 2; matriz de autorização completa; *pentest* anual ou por mudança relevante; varredura autenticada contínua; reteste de achados Alto/Crítico por quem não corrigiu; evidências `E3` para controles comportamentais. |
| `P3` | Tudo de `P2`; *pentest* independente por *release* maior e ao menos anualmente; ASVS nível 3 para componentes críticos; red/purple team conforme TST-C01; revisão manual de código dos componentes críticos; auditoria interna independente e auditoria externa periódica; reverificação trimestral dos sistemas críticos (G7-9). |

Premissa sem informação: `P2`, registrada.

## 4. Requisitos obrigatórios

#### TST-001 — Plano de testes de segurança por perfil e declaração de cobertura
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema em `SB` ou `AH` antes de G5 e a cada mudança relevante.
- **Requisito:** Produzir um plano de testes [T09](../templates/T09-plano-testes.md) (`TP-NNN`) que liste, para cada tipo de teste do perfil (seção 3), a ferramenta ou o método, o alvo, o ambiente, a classe de ação (`ACT-n`), o requisito verificado, o caso de teste (`TC-NNN`) com resultado esperado positivo e negativo, e a declaração do que fica fora do escopo; todo item planejado e não executado deve constar como `NOT_TESTED` ou `BLOCKED` com motivo.
- **Verificação:** ACT-1: ler o T09 e cruzar com o inventário de ativos (T02) e com a lista de requisitos aplicáveis; verificar que cada ativo exposto e cada fluxo crítico tem ao menos um caso de teste ou uma justificativa de exclusão.
- **Evidência:** T09 aprovado pelo responsável técnico com data e versão (E1); tabela de cobertura ativo × tipo de teste (E1).
- **PASS:** O plano existe, cobre todos os tipos exigidos pelo perfil, todos os ativos expostos e fluxos críticos do inventário, e traz a seção de exclusões.
- **FAIL:** Não há plano; falta tipo de teste exigido pelo perfil; ativo exposto sem caso de teste nem justificativa. PARTIAL quando o plano existe mas cobre parte dos ativos ou omite a seção de exclusões.
- **Gates:** G0, G5, G7
- **Referências:** NIST SP 800-115 (planejamento); OWASP SAMM v2 (Verification); NIST SSDF (PW.8)

#### TST-002 — Autorização prévia para qualquer teste ativo e proibição de alvos de terceiros
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer teste que envie tráfego a sistema em execução: DAST (baseline e ativo), varredura de portas ou de vulnerabilidades, testes de autorização, *fuzzing*, *pentest*, *red team*, scanners de *templates*.
- **Requisito:** Executar testes contra sistemas em execução somente após registro de autorização do proprietário do alvo: `ACT-2` (baseline passivo, poucas requisições, fora de produção) com autorização registrada (T12 formal em `P3`); `ACT-3` (DAST ativo, testes de autorização, *fuzzing*, varredura ativa, PoC não destrutiva) somente com [T12](../templates/T12-autorizacao-regras-engajamento.md) aprovado (`AUT-NNN`) contendo alvos e exclusões, ações permitidas, janela, limites de taxa, contas de teste, contatos, critérios de parada e tratamento de dados; recusar qualquer alvo de terceiros ou de propriedade incerta; verificar a política de testes do provedor cloud/SaaS.
- **Verificação:** ACT-1: comparar o registro de execução da ferramenta (alvos, horários, taxa) com o T12; confirmar que a lista de alvos do scanner é igual à lista autorizada e que nenhum domínio, IP ou API de terceiros consta; confirmar assinatura do T12 por quem tem autoridade sobre o ativo.
- **Evidência:** `AUT-NNN` assinado e vigente na data do teste (E1); configuração do scanner com a lista de alvos e exclusões (E2); *log* da ferramenta mostrando apenas alvos autorizados (E2).
- **PASS:** Todo teste ativo executado tem `AUT-NNN` vigente que cobre alvo, método e janela, e o *log* não mostra requisição fora do escopo.
- **FAIL:** Teste ativo sem T12; execução fora da janela, do alvo ou do método autorizados; alvo de terceiros no escopo do scanner. Qualquer ocorrência é incidente de processo reportado ao responsável.
- **Gates:** G0, G5, G7
- **Referências:** NIST SP 800-115 (regras de engajamento); OWASP WSTG (Introduction: scope and authorization); NIST SP 800-53 Rev. 5 (CA-8)

#### TST-003 — Ambiente de teste semelhante à produção e dados sem pessoas reais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo teste `ACT-3` e todo conjunto de dados usado em testes automatizados, manuais ou de carga.
- **Requisito:** Executar testes ativos em homologação (HML) ou ambiente efêmero de configuração equivalente à produção (mesmas versões, mesmos controles de autenticação e de borda), com dados sintéticos ou mascarados irreversivelmente, sem dados pessoais reais; usar contas de teste dedicadas, isoladas por papel e por *tenant*, sem credenciais compartilhadas com produção; documentar no T09 as diferenças entre HML e produção; tratar HML que contenha dados reais como produção para fins de autorização e proteção de dados; proibir testes ativos em produção salvo previsão expressa no T12 e aprovação pelo dono do sistema.
- **Verificação:** ACT-1: inspecionar a origem da carga de dados de HML (*script* de geração ou rotina de mascaramento) e amostrar registros (contagens e metadados, sem copiar valores) para detectar padrões de dados reais; ACT-1: comparar versões e configuração de borda entre HML e produção; ACT-2: confirmar que contas de teste não autenticam em produção.
- **Evidência:** Descrição do processo de geração/mascaramento de dados (E1); resultado de amostragem com contagens e padrões, sem valores (E2); tabela de diferenças HML × produção (E1); teste negativo de credencial de HML recusada em produção (E3 em `P2`/`P3`).
- **PASS:** Ambiente de teste equivalente com diferenças documentadas; nenhuma evidência de dado pessoal real; contas de teste dedicadas e não válidas em produção.
- **FAIL:** Cópia não mascarada de produção em ambiente de teste; credencial compartilhada entre ambientes; teste ativo em produção sem T12 que o permita. PARTIAL quando o ambiente existe mas as diferenças com produção não estão documentadas.
- **Gates:** G0, G5
- **Referências:** NIST SP 800-115 (ambiente de teste); NIST SP 800-53 Rev. 5 (SA-3, SA-11); OWASP SAMM v2 (Security Testing)

#### TST-004 — Critérios de parada e tratamento de ocorrências durante testes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo teste `ACT-2` e `ACT-3` em execução.
- **Requisito:** Monitorar o alvo durante o teste (latência, taxa de erros, disponibilidade) e interromper imediatamente, comunicar o contato de emergência do T12 e registrar a ocorrência quando houver: degradação do serviço; acesso inesperado a dados reais sensíveis ou de outro *tenant*; sinais de comprometimento ativo por terceiros (acionar o fluxo de incidente do M14); alvo fora do escopo ou propriedade incerta; autorização expirada ou contestada; comportamento destrutivo de ferramenta; ao descobrir dado real sensível, não copiar, não ampliar a coleta, registrar apenas o fato com identificadores mascarados e retomar somente após decisão do responsável.
- **Verificação:** ACT-1: ler o T12 e confirmar que os nove critérios de [autorizacao-mudancas.md](../core/autorizacao-mudancas.md) (seção 9) constam, com limiares numéricos (ex.: parar se a taxa de erros 5xx superar o limiar definido ou se a latência p95 dobrar); ACT-3 (com T12, HML): exercício de mesa do sinal de parada (ACT-0/ACT-1, sem interação com sistemas; evidência E1) ou, em HML, simulação técnica com limiar artificial (ACT-3 com T12) medindo o tempo até a interrupção; ACT-1: revisar relatórios anteriores em busca de ocorrência não registrada.
- **Evidência:** T12 com critérios de parada e contatos (E1); registro de ocorrências de teste com horário de detecção e de interrupção (E2); registro do exercício de parada (E1 se de mesa; E3 se técnico em HML, exigido em `P2`/`P3` para o controle comportamental).
- **PASS:** Critérios com limiares estão no T12; toda ocorrência foi registrada, comunicada e retomada somente com decisão; nenhum dado sensível real foi copiado para evidência.
- **FAIL:** Teste continuou após degradação ou acesso a dado real; ocorrência não comunicada; evidência com dado real sem redação. PARTIAL quando os critérios existem sem limiares objetivos.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-115 (execução e limpeza); NIST SP 800-53 Rev. 5 (CA-8); OWASP WSTG (Introduction)

#### TST-005 — SAST em todas as alterações de código com cobertura declarada
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo repositório com código-fonte próprio.
- **Requisito:** Executar análise estática (SAST) em cada PR e na ramificação principal, com regras que cubram as linguagens e *frameworks* do repositório, registrar a lista de linguagens sem suporte (ficam `NOT_TESTED`) e a proporção de arquivos efetivamente analisados, e definir limiar: achado Crítico ou Alto confirmado bloqueia o G2 salvo exceção; a integração de bloqueio no pipeline é implementada conforme M12.
- **Verificação:** ACT-2: executar a ferramenta SAST localmente ou ler o relatório de CI e conferir linguagens detectadas × linguagens do repositório; ACT-1: inspecionar o conjunto de regras e as exclusões de caminhos; ACT-2: plantar em ramificação de teste (ou fixture de teste) um padrão de falha conhecido e conferir que é detectado (caso positivo) e que código equivalente seguro não é sinalizado (caso negativo).
- **Evidência:** Relatório da ferramenta com versão, regras e arquivos analisados (E2); lista de exclusões justificadas (E2); resultado do caso positivo e negativo de controle (E3 em `P2`/`P3`).
- **PASS:** SAST executa em todo PR; todas as linguagens relevantes cobertas ou declaradas `NOT_TESTED`; limiar aplicado; caso de controle detectado.
- **FAIL:** SAST ausente, não executado em PR, ou com exclusão ampla não justificada; linguagem relevante não coberta e não declarada. PARTIAL quando cobre parte das linguagens sem declarar a lacuna.
- **Gates:** G2, G5, G7
- **Referências:** NIST SSDF (PW.7); OWASP ASVS 5.0 (V15 Secure Coding and Architecture — verificação de código); OWASP SAMM v2 (Implementation: Secure Build)

#### TST-006 — Varreduras de dependências, segredos, IaC e containers: execução e cobertura
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo projeto com dependências de terceiros, repositório de código, IaC ou imagens de container.
- **Requisito:** Executar SCA, *secret scanning* (incluindo histórico do repositório na primeira execução e depois por alteração), varredura de IaC e varredura de imagens de container, cada uma com versão da ferramenta e da base de vulnerabilidades registradas, escopo declarado (manifestos, *lockfiles*, diretórios de IaC, imagens) e dados da última atualização da base; falha ou ausência da base de vulnerabilidades atualizada torna o resultado `NOT_TESTED`; achados de segredo seguem a resposta do M07 (revogação e rotação) e nunca são copiados em claro para relatórios.
- **Verificação:** ACT-2: executar as quatro categorias em modo somente leitura sobre o repositório e as imagens; ACT-1: comparar a lista de manifestos e imagens reais com a lista varrida; ACT-2: confirmar com um segredo fictício de teste e uma dependência com vulnerabilidade pública conhecida em *fixture* que ambos são detectados.
- **Evidência:** Saídas das ferramentas com versão, data da base e escopo (E2); lista cruzada de manifestos/imagens e cobertura (E2); resultado dos casos de controle (E3 em `P2`/`P3`).
- **PASS:** As quatro categorias aplicáveis executam com cobertura declarada, base atualizada e casos de controle detectados.
- **FAIL:** Categoria aplicável não executada; manifesto, módulo de IaC ou imagem fora da varredura sem declaração; base de vulnerabilidades desatualizada sem registro. PARTIAL quando cobre apenas parte dos manifestos ou imagens.
- **Gates:** G2, G3, G4, G7
- **Referências:** NIST SSDF (PW.7, RV.1); OWASP Top 10:2025 (componentes vulneráveis e cadeia de suprimentos); CIS Controls v8.1 (7, 16)

#### TST-007 — DAST: baseline passivo, DAST autenticado e escopo de rotas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Aplicações web e APIs em execução (ver `NOT_APPLICABLE` na seção 3).
- **Requisito:** Executar DAST *baseline* passivo (`ACT-2` fora de produção; em produção, `ACT-3` com T12; alvo autorizado) em `P1` e, em `P2`/`P3`, DAST autenticado em HML (`ACT-3` com T12) usando o esquema OpenAPI/descrição de rotas ou rastreamento autenticado, com contas de teste de ao menos dois papéis; registrar rotas descobertas × rotas conhecidas e as rotas não alcançadas (ficam `NOT_TESTED`); *active scan* somente em HML com limites de taxa e janela do T12; proibir varredura ativa em produção, salvo T12 que a permita expressamente.
- **Verificação:** ACT-2: rodar o *baseline* e conferir que apenas requisições de leitura são enviadas; ACT-3 (com T12, HML): rodar o DAST autenticado e comparar o inventário de rotas do scanner com o inventário de rotas do código ou da especificação; confirmar no *log* que a sessão autenticada permaneceu válida durante a varredura.
- **Evidência:** Relatório do DAST com versão, política de varredura, taxa e alvos (E2); cobertura de rotas e sessão autenticada (E2); `AUT-NNN` (E1).
- **PASS:** Baseline executado (`P1`); em `P2`/`P3`, DAST autenticado executado em HML com cobertura de rotas ≥ o limiar do plano (sugestão: ≥ 80% das rotas críticas) e lacunas declaradas.
- **FAIL:** Nenhum DAST; DAST autenticado ausente em `P2`/`P3`; varredura que perdeu a sessão e foi reportada como "sem achados"; varredura ativa em produção sem T12.
- **Gates:** G5, G7
- **Referências:** OWASP WSTG 4.2; OWASP ASVS 5.0 (V3 Web Frontend Security; V4 API and Web Service); NIST SP 800-115

#### TST-008 — Matriz de autorização (papel × endpoint × objeto) e testes negativos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com mais de um papel, mais de um usuário com dados próprios ou mais de um *tenant*. Em `P1`, escopo mínimo: os *endpoints* críticos (dados pessoais, escrita, administração).
- **Requisito:** Construir e executar uma matriz papel × função × objeto (inclusive outro *tenant* e outro usuário do mesmo papel) para os *endpoints* críticos (todos em `P2`/`P3`), com contas de teste dedicadas, registrando para cada célula o resultado esperado e o observado; incluir testes de autorização a nível de objeto, de função e de propriedade, e confirmar no servidor, não apenas na interface, que o acesso negado retorna o código esperado (por exemplo, 403 ou 404) sem vazar existência ou conteúdo do recurso.
- **Verificação:** ACT-3 (com T12, de preferência HML): executar cada célula com a conta do papel, usando identificadores de objetos pertencentes a outro usuário/*tenant*; ACT-1: cruzar a matriz com a lista de rotas do código ou OpenAPI para identificar rotas sem linha na matriz.
- **Evidência:** Matriz preenchida com resultado esperado × observado por célula, requisição redigida e *status* (E3); lista de rotas sem cobertura (E2).
- **PASS:** Todas as células dos *endpoints* críticos executadas; todo acesso proibido recusado; positivos funcionam; rotas não cobertas listadas como `NOT_TESTED`.
- **FAIL:** Qualquer acesso indevido (a objeto, função ou propriedade) concedido; endpoint crítico sem linha na matriz. PARTIAL quando só testes positivos ou só a interface foram verificados.
- **Gates:** G2, G5, G7
- **Referências:** OWASP ASVS 5.0 (Authorization); OWASP API Security Top 10 2023 (API1, API3, API5); OWASP WSTG 4.2 (Authorization Testing)

#### TST-009 — Lógica de negócio e casos de abuso testados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas com fluxos de valor (pagamento, créditos, cupons, aprovação, cadastro, recuperação de conta, limites) ou com casos de abuso (`AB-`) do modelo de ameaças (M02).
- **Requisito:** Derivar do modelo de ameaças (T03) e do mapa de fluxos os casos de abuso dos fluxos críticos (repetição, ordem invertida, valores limite, concorrência, uso de função por papel indevido, automação em massa) e executar cada um como caso `TC-NNN` com resultado esperado de recusa ou de limitação, em HML, sem efeito sobre dados reais; registrar casos não executados como `NOT_TESTED`.
- **Verificação:** ACT-3 (com T12, HML): executar os casos de abuso com contas de teste, mantendo as taxas do T12; ACT-1: rastrear cada `AB-` do T03 ao `TC-` correspondente.
- **Evidência:** Tabela `AB-` → `TC-` com resultado e requisição redigida (E3); lista de casos não executados com motivo (E1).
- **PASS:** Todo caso de abuso dos fluxos críticos executado e o sistema recusou ou limitou o abuso; lacunas declaradas.
- **FAIL:** Abuso bem-sucedido em fluxo crítico; fluxo crítico sem caso de abuso e sem justificativa. PARTIAL quando a cobertura dos `AB-` é parcial.
- **Gates:** G5, G7
- **Referências:** OWASP WSTG 4.2 (Business Logic Testing); OWASP ASVS 5.0 (Business Logic); OWASP Top 10:2025 (Insecure Design)

#### TST-010 — Evidência de configuração e qualidade das ferramentas de teste
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda ferramenta automatizada cujo resultado sustente um estado `PASS` ou uma decisão de gate.
- **Requisito:** Registrar para cada ferramenta: nome, versão, conjunto de regras/políticas/*templates* e sua versão ou data, parâmetros relevantes (perfil de varredura, taxa, exclusões), alvo e cobertura obtida (arquivos, rotas, dependências, imagens, contas), usuário que executou e ambiente; manter caso de controle (positivo e negativo conhecidos) que prove que a ferramenta detecta o que deveria; sem essa ficha o resultado não sustenta `PASS` (o requisito permanece `NOT_TESTED`); a força da evidência segue o core ([evidencias-estados.md](../core/evidencias-estados.md) §4) e o caso de controle é critério de qualidade deste requisito.
- **Verificação:** ACT-1: abrir o registro de configuração de cada ferramenta e conferir os campos; ACT-2: reexecutar a ferramenta sobre o *fixture* de controle e comparar com o resultado registrado; ACT-1: verificar versões contra a política de atualização (ferramenta ou base com mais de 30 dias sem atualização exige justificativa).
- **Evidência:** Ficha de configuração por ferramenta (E2); resultado do *fixture* de controle (E3 em `P2`/`P3`); histórico de versões (E2).
- **PASS:** Todas as ferramentas que sustentam `PASS` têm ficha completa e controle aprovado.
- **FAIL:** Resultado usado como prova sem versão, regras ou cobertura; ferramenta sem caso de controle em `P2`/`P3`. PARTIAL quando a ficha existe mas falta cobertura ou versão de regras.
- **Gates:** G2, G3, G5, G7
- **Referências:** NIST SP 800-115 (seleção de técnicas); NIST SP 800-53A Rev. 5 (métodos de avaliação); NIST SSDF (PW.7)

#### TST-011 — Triagem de falsos positivos e supressões com justificativa e expiração
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo achado de ferramenta automatizada e todo mecanismo de supressão (`nosec`, `ignore`, `baseline`, `.snyk`, regras desativadas).
- **Requisito:** Triar cada achado de severidade Crítica ou Alta em até 3 dias úteis (Média em 10 dias úteis), classificando-o como verdadeiro positivo, falso positivo ou não conclusivo; tratar falso positivo com justificativa técnica, revisor, referência ao achado e data de expiração, registrada de forma rastreável no código ou no repositório de configuração; proibir supressão em massa por diretório ou regra sem aprovação do responsável de segurança; verdadeiro positivo não corrigido não é suprimido: exige exceção (T10) dentro das durações máximas por severidade do core (risco-excecoes §9) e autoridade da §8; Crítico exposto à internet ou em KEV é triado em até 1 dia útil, sem prejuízo dos prazos de contenção do core (§6); supressão expirada reabre o achado; achados `não conclusivos` ficam com confiança `Baixa` e não bloqueiam gate sozinhos (risco-excecoes).
- **Verificação:** ACT-1: listar todas as supressões do repositório e das ferramentas (arquivos de configuração e comentários) e conferir campos, datas e aprovação; ACT-2: reexecutar a ferramenta com supressões desativadas e comparar com o conjunto triado; ACT-1: amostrar 10 supressões (ou todas, se menos) e reproduzir a justificativa.
- **Evidência:** Lista de supressões com justificativa, responsável e expiração (E2); relatório de triagem com data de decisão (E2); resultado da reexecução sem supressões (E2).
- **PASS:** Toda supressão tem justificativa, responsável e expiração vigente; nenhuma supressão em massa não aprovada; triagem dentro dos prazos.
- **FAIL:** Supressão sem justificativa ou sem prazo; supressão expirada ativa; Crítico/Alto sem triagem no prazo; falso positivo declarado sem análise técnica. PARTIAL quando a maioria atende e há lacunas pontuais registradas.
- **Gates:** G2, G3, G5, G7
- **Referências:** OWASP SAMM v2 (Security Testing); NIST SP 800-53 Rev. 5 (RA-5); FIRST CVSS v4.0

#### TST-012 — Cobertura explícita, `NOT_TESTED` e limites de "sem achados"
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo relatório de teste, auditoria ou recomendação de gate produzido pelo programa.
- **Requisito:** Incluir em todo relatório uma declaração de cobertura com escopo testado, escopo não testado, métodos e ferramentas usados, ambientes, amostragem e limitações; registrar como `NOT_TESTED` ou `BLOCKED` todo item planejado e não executado, jamais como `PASS` por inferência; proibir conclusões como "o sistema está seguro" ou "sem vulnerabilidades" a partir de ausência de achados, substituindo-as por "nenhum achado nos itens testados, dentro das limitações declaradas".
- **Verificação:** ACT-1: ler o relatório e verificar a presença da declaração de cobertura e que a contagem de casos do T09 = executados + `NOT_TESTED` + `BLOCKED` + `NOT_APPLICABLE`; ACT-1: procurar no texto afirmações absolutas.
- **Evidência:** Relatório com seção de cobertura e reconciliação de contagem (E1); lista de `NOT_TESTED`/`BLOCKED` com motivo e o que desbloqueia (E1).
- **PASS:** A declaração está presente, a contagem fecha e nenhuma afirmação absoluta aparece.
- **FAIL:** Relatório sem declaração de cobertura; item não executado reportado como `PASS`; afirmação absoluta de segurança. PARTIAL quando a declaração existe mas a contagem não fecha.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-115 (relatório); NIST SP 800-53A Rev. 5 (profundidade e cobertura); OWASP ASVS 5.0 (Using ASVS)

#### TST-013 — Verificação por amostragem contra OWASP ASVS 5.0
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Aplicações web e APIs em `P2` (nível 2) e `P3` (nível 2 geral e nível 3 para componentes críticos definidos no T03).
- **Requisito:** Selecionar e documentar o nível-alvo do ASVS 5.0 por componente (nível 2 em `P2`; nível 2 geral e nível 3 nos componentes críticos em `P3`), extrair os requisitos do nível aplicáveis ao componente, verificar uma amostra por capítulo (mínimo 25% dos requisitos do nível por capítulo, e 100% dos capítulos de autenticação, autorização e gestão de sessão em `P3`) com critério de seleção registrado e aleatório ou baseado em risco, e registrar o estado de cada requisito amostrado; ajustar a amostra para cima quando houver `FAIL`.
- **Verificação:** ACT-1/ACT-2: revisar código, configuração e saídas de ferramenta por requisito amostrado; ACT-3 (com T12, HML): verificar por teste os requisitos comportamentais (E3); ACT-1: conferir o método de amostragem e que capítulos inteiros não foram omitidos sem justificativa.
- **Evidência:** Planilha ASVS com requisito, nível, estado, evidência `EV-NNN` e método de seleção da amostra (E2/E3); justificativa dos capítulos fora de escopo (E1).
- **PASS:** Amostragem conforme o nível, todos os requisitos amostrados com estado e evidência de força adequada, sem `FAIL` aberto.
- **FAIL:** Sem verificação ASVS; amostra sem critério; requisito comportamental com apenas E1. PARTIAL quando a amostra é inferior ao mínimo ou capítulos obrigatórios foram omitidos.
- **Gates:** G5, G7
- **Referências:** OWASP ASVS 5.0 (Using ASVS: levels and scope); NIST SP 800-53A Rev. 5 (amostragem); OWASP SAMM v2 (Requirements-driven Testing)

#### TST-014 — Pentest: escopo via T12, metodologia, qualidade e independência
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** `P2`: *pentest* anual e a cada mudança relevante (nova superfície exposta, novo fluxo de autenticação ou de pagamento, mudança de arquitetura); `P3`: *pentest* independente a cada *release* maior e ao menos anualmente.
- **Requisito:** Contratar ou conduzir *pentest* com escopo, regras e janela definidos em T12, metodologia referenciada (OWASP WSTG; NIST SP 800-115; MASTG quando mobile), testadores com independência da equipe de desenvolvimento (`P3`: organização independente), entrega de relatório com metodologia, cobertura, achados reproduzíveis com severidade e confiança, limitações e *reteste* dentro de 60 dias após as correções; avaliar a qualidade do relatório de terceiros antes de aceitá-lo contra o checklist: escopo declarado e coincidente com o T12, metodologia citada, evidências reproduzíveis, qualificação dos testadores, tratamento de dados e limpeza, reteste incluído.
- **Verificação:** ACT-1: confrontar o T12 e o relatório; verificar que o escopo, as exclusões e as datas coincidem; ACT-1: aplicar o checklist de qualidade e registrar as lacunas; ACT-1: conferir existência do reteste e a data.
- **Evidência:** `AUT-NNN` (E1); relatório do *pentest* com hash SHA-256 (E2); ficha de avaliação de qualidade (E1); relatório de reteste (E2/E3).
- **PASS:** *Pentest* realizado na cadência do perfil, com escopo coincidente, relatório de qualidade aceitável e reteste concluído para Críticos e Altos.
- **FAIL:** Sem *pentest* na cadência; escopo diferente do T12; relatório sem metodologia ou sem evidências; Críticos/Altos sem reteste no prazo. PARTIAL quando há relatório mas a avaliação de qualidade ou o reteste está pendente.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-115; OWASP WSTG 4.2; PCI DSS v4.0.1 (11.4, quando aplicável)

#### TST-015 — Verificação de correções, reteste e testes de regressão de segurança
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo achado confirmado cuja correção ou mitigação tenha sido implementada.
- **Requisito:** Verificar toda correção reproduzindo o teste que gerou o achado (mesmo caso, mesmo alvo ou equivalente) e confirmar que o comportamento indevido não ocorre mais e que o fluxo legítimo continua funcionando; exigir reteste por pessoa ou agente diferente de quem corrigiu em `P2`/`P3` para Crítico/Alto (em `P1`, reteste pelo próprio time com a limitação declarada); transformar cada achado Crítico/Alto corrigido em teste automatizado de regressão no conjunto de testes do repositório quando tecnicamente viável; só fechar o achado com evidência do reteste; achado Crítico/Alto cuja mitigação é parcial permanece `EM_TRATAMENTO` (ou `MITIGADO` com risco residual registrado, risco-excecoes §7) e o requisito associado fica `PARTIAL`.
- **Verificação:** ACT-1: para uma amostra de achados fechados (todos os Críticos/Altos), abrir o registro de reteste e confirmar data, executor, método e resultado; ACT-3 (com T12, HML) ou ACT-2: repetir o teste original e confirmar a recusa; ACT-1: verificar a presença do teste de regressão e sua execução no CI.
- **Evidência:** Registro de reteste com executor distinto (E2/E3); teste de regressão com histórico de execução (E2); saída antes/depois, redigida (E3).
- **PASS:** Todos os achados fechados no período têm reteste positivo e negativo com executor independente (`P2`/`P3`); regressões automatizadas existem para Crítico/Alto quando viáveis.
- **FAIL:** Achado fechado sem reteste; reteste pelo mesmo executor em `P2`/`P3`; regressão reapareceu sem teste que a detectasse.
- **Gates:** G2, G5, G7
- **Referências:** NIST SP 800-115 (remediação e reteste); NIST SSDF (RV.2, RV.3); OWASP SAMM v2 (Issue Management)

#### TST-016 — Programa contínuo de varredura de vulnerabilidades e acompanhamento de prazos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema em produção ou em uso contínuo (G7).
- **Requisito:** Executar varredura de vulnerabilidades dos ativos do inventário (hosts, imagens, dependências, aplicações expostas) com cadência mínima: `P1` mensal; `P2` semanal para ativos expostos e mensal para os demais; `P3` semanal para todos os expostos, diária para a superfície externa crítica e a cada alteração relevante; usar varreduras autenticadas (com credencial de leitura) em `P2`/`P3`; priorizar com CVSS como insumo, EPSS e CISA KEV conforme [risco-excecoes.md](../core/risco-excecoes.md); acompanhar os prazos de contenção e de correção da tabela da seção 6 de [risco-excecoes.md](../core/risco-excecoes.md), sem reescrevê-los; escalar vencidos e registrar ativos não varridos como `NOT_TESTED`.
- **Verificação:** ACT-2: ler a agenda e o histórico de varreduras e comparar com a cadência; ACT-1: cruzar o inventário T02 com a lista de ativos varridos; ACT-1: calcular, a partir do painel de achados, o número de achados vencidos por severidade e conferir que cada vencido tem exceção `EXC-NNN` ou escalonamento.
- **Evidência:** Histórico de execuções com data, escopo e tipo (autenticada ou não) (E2); relatório de cobertura de ativos (E2); painel de prazos com vencidos (E2).
- **PASS:** Cadência cumprida, cobertura de ativos conforme inventário, autenticada em `P2`/`P3` e nenhum achado vencido sem exceção aprovada.
- **FAIL:** Varredura fora da cadência; ativo exposto fora do escopo da varredura; vencido sem exceção; vulnerabilidade KEV em ativo exposto fora do prazo. PARTIAL quando a cadência é cumprida sem autenticação em `P2`/`P3`.
- **Gates:** G7
- **Referências:** NIST SP 800-40 Rev. 4; NIST SP 800-53 Rev. 5 (RA-5); CIS Controls v8.1 (7); CISA KEV

#### TST-017 — Gestão de evidências de teste: T11, hash, retenção e redação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda evidência produzida ou recebida durante testes e auditorias.
- **Requisito:** Registrar cada evidência no [T11](../templates/T11-relatorio-evidencias.md) com os campos do [evidencias-estados.md](../core/evidencias-estados.md) (seção 5), calcular SHA-256 do artefato bruto na coleta, guardá-lo em local com controle de acesso e trilha, aplicar redação antes de qualquer compartilhamento (segredos, dados pessoais, dados de outros *tenants*), reter por pelo menos até a próxima avaliação completa ou conforme política da organização, e invalidar a evidência (voltando o requisito a `NOT_TESTED`) quando ocorrer mudança relevante no ativo.
- **Verificação:** ACT-1: amostrar 10 `EV-` (ou todas) e recalcular o hash do artefato guardado; verificar campos obrigatórios e redação; ACT-1: conferir permissões de acesso ao repositório de evidências e a política de retenção.
- **Evidência:** T11 preenchido com hashes (E1); recálculo de hash coincidente (E2); registro de permissões do local de guarda (E2).
- **PASS:** Todas as evidências amostradas têm campos completos, hash coincidente, redação aplicada e retenção definida.
- **FAIL:** Evidência sem hash ou com hash divergente; segredo ou dado pessoal real em evidência; evidência em canal aberto; evidência de versão anterior usada para `PASS` de versão atual. PARTIAL quando faltam campos não críticos.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-53A Rev. 5 (coleta de evidências); NIST SP 800-115 (relatório); ISO/IEC 27001 (informação documentada)

#### TST-018 — Relatórios de teste e recomendação de gate
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo ciclo de testes que alimente G5 ou G7, e toda auditoria.
- **Requisito:** Emitir relatório [T05](../templates/T05-relatorio-auditoria.md) com resumo executivo, escopo, cobertura (TST-012), tabela de achados `F-NNN` com severidade, confiança, evidência `EV-NNN`, requisitos afetados e recomendação de correção, riscos residuais e recomendação de gate (`APROVADO`, `APROVADO COM EXCEÇÕES`, `REPROVADO`, `BLOQUEADO`) aplicando o algoritmo de [gates.md](../core/gates.md); em `P2`/`P3`, a decisão final do G5 é humana e o relatório identifica o decisor.
- **Verificação:** ACT-1: conferir que todo `FAIL` tem `F-NNN`, que cada `F-` tem `EV-` e que a recomendação de gate decorre da regra (ex.: Crítico aberto implica `REPROVADO`); ACT-1: conferir que achados de confiança `Baixa` estão como hipótese.
- **Evidência:** Relatório T05 com cabeçalho de versão e data (E1); matriz `F-` × `EV-` (E1).
- **PASS:** Relatório completo, rastreável e coerente com o algoritmo de gate.
- **FAIL:** Achado sem evidência; recomendação de gate incoerente com a regra; hipótese apresentada como fato. PARTIAL quando faltam campos não críticos.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-115 (relatório); NIST SP 800-30 Rev. 1 (comunicação de resultados); CIS Controls v8.1 (18)

#### TST-019 — Auditorias internas e externas: independência, escopo, amostragem e limitações
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** `P2`: auditoria interna de segurança ao menos anual sobre os requisitos da FORTRESS aplicáveis; `P3`: auditoria interna independente ao menos anual e auditoria externa periódica conforme obrigação regulatória ou contratual.
- **Requisito:** Definir para cada auditoria um plano com escopo, critérios (requisitos aplicáveis, normas contratuais), método, amostragem (tamanho e critério de seleção), calendário e limitações; designar auditor sem responsabilidade na implementação nem na operação dos controles auditados (independência por reporte e por função; em `P2` pode ser pessoa de outra equipe, em `P3` função de auditoria separada ou terceiro); registrar conflitos de interesse; produzir relatório T05 com achados, estados por requisito e limitações; acompanhar planos de ação [T06](../templates/T06-plano-remediacao.md) até o reteste (TST-015); não emitir declaração de conformidade ou certificação.
- **Verificação:** ACT-1: ler o plano de auditoria e o organograma ou a atribuição de papéis para verificar a independência; ACT-1: recalcular a amostra e verificar que o critério de seleção foi aplicado; ACT-1: conferir que cada achado tem plano de ação com prazo.
- **Evidência:** Plano e relatório de auditoria (E1); declaração de independência e de conflito de interesses (E1); registro de amostras e evidências `EV-` (E2).
- **PASS:** Auditoria executada na cadência, com auditor independente, amostragem documentada e plano de ação acompanhado.
- **FAIL:** Auditoria feita por quem implementou o controle; sem escopo ou limitações; amostra sem critério; achados sem plano de ação. PARTIAL quando a independência é parcial e a limitação está declarada.
- **Gates:** G5, G7
- **Referências:** ISO/IEC 27001 (auditoria interna, cláusula 9.2); NIST SP 800-53A Rev. 5 (avaliação); CIS Controls v8.1 (18)

#### TST-020 — Recebimento e triagem de relatos externos de vulnerabilidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas expostos a usuários externos ou com canal de contato público de segurança (a política de divulgação e o `security.txt` pertencem ao M01).
- **Requisito:** Manter fluxo interno para relatos externos: confirmar recebimento em até 3 dias úteis, registrar o relato como `F-NNN` com confiança inicial, reproduzir em HML ou em ambiente controlado sem ampliar o acesso, classificar pela severidade do core, comunicar o pesquisador sobre o andamento e sobre a correção, tratar o relato como confidencial e acionar o fluxo de incidente do M14 quando houver indício de exploração ativa ou dados expostos.
- **Verificação:** ACT-1: examinar os relatos recebidos nos últimos 12 meses (ou o fluxo, se nenhum) e medir prazo de confirmação e de triagem; ACT-1: confirmar que existe responsável e caixa de entrada monitorada; ACT-1: conferir a ligação com o canal definido pelo M01.
- **Evidência:** Registro de relatos com datas e estado (E1); descrição do fluxo e dos responsáveis (E1).
- **PASS:** Fluxo definido, responsável nomeado, confirmação no prazo em todos os relatos do período.
- **FAIL:** Sem fluxo; relatos sem resposta; reprodução fora de ambiente controlado que ampliou o acesso. PARTIAL quando o fluxo existe, mas prazos não são medidos.
- **Gates:** G7
- **Referências:** ISO/IEC 29147 e 30111 (a verificar; sem registro central); IETF RFC 9116; OWASP SAMM v2 (Incident Management)

## 5. Recomendações condicionais

#### TST-C01 — Red team e purple team com regras de engajamento
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** `P3` com capacidade de detecção e resposta operacional (M14) e pentests anteriores sem achados Críticos abertos; ou obrigação regulatória de teste avançado de ameaças.
- **Requisito:** Conduzir exercícios de red team (objetivo de ameaça, sem escopo de técnica) ou purple team (cenários ATT&CK v20 acordados com a equipe de detecção) ao menos anualmente, com T12 que defina objetivos, alvos, exclusões, técnicas permitidas, janela, "pessoa de controle" que conhece o exercício, contatos de emergência, regras de limpeza e critérios de parada; proibir DoS, exploração destrutiva, persistência não removível, uso de dados reais além do mínimo e engenharia social contra pessoas sem aprovação de RH/jurídico; registrar por técnica: executada, detectada, alertada, respondida; as lacunas de detecção alimentam o M14.
- **Verificação:** ACT-1: ler T12 e relatório; ACT-3 (com T12, de preferência HML ou janela controlada): replicar uma técnica emulada de baixo risco e conferir o alerta; ACT-1: conferir remoção de artefatos.
- **Evidência:** `AUT-NNN` com regras de engajamento (E1); matriz técnica × detecção (E2); registro de limpeza (E2).
- **PASS:** Exercício executado com T12, matriz de detecção produzida, limpeza confirmada e lacunas com `F-`.
- **FAIL:** Exercício sem T12 ou com ação proibida; sem registro de limpeza. PARTIAL quando falta a matriz de detecção.
- **Gates:** G7
- **Referências:** MITRE ATT&CK v20; NIST SP 800-115; NIST SP 800-53 Rev. 5 (CA-8)

#### TST-C02 — Fuzzing de parsers, protocolos e APIs
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Código nativo (C/C++/Rust unsafe), *parsers* de formatos complexos, protocolos próprios, bibliotecas de desserialização ou APIs com esquema formal.
- **Requisito:** Executar *fuzzing* (`ACT-3`) com *harnesses* de cobertura guiada (ex.: libFuzzer, AFL++) em CI ou ambiente isolado sem rede e sem dados reais, e *fuzzing* baseado em esquema de API (ex.: Schemathesis) apenas em HML com T12 e limites de taxa; arquivar corpus e tempo de execução; tratar travamentos como achados; interromper ao observar degradação de ambiente compartilhado.
- **Verificação:** ACT-3 (com T12 para alvos em rede; local para *harness* isolado): executar a campanha com duração definida e conferir cobertura e travamentos; ACT-1: conferir que o ambiente era isolado.
- **Evidência:** Relatório com versão, corpus, cobertura e duração (E2); casos de falha reproduzíveis redigidos (E2).
- **PASS:** Campanha com cobertura registrada; travamentos triados e corrigidos ou aceitos com exceção.
- **FAIL:** Fuzzing de rede sem T12; contra produção; travamento sem triagem.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-115; OWASP WSTG 4.2; NIST SSDF (PW.8)

#### TST-C03 — IAST e instrumentação em testes funcionais
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Aplicações com suíte de testes funcionais ou E2E madura em que um agente de instrumentação possa rodar em HML.
- **Requisito:** Habilitar IAST em HML durante a suíte de testes para correlacionar fluxo de dados e sumidouros, medir o desempenho do agente, registrar a cobertura de rotas exercitadas e tratar o resultado como complemento, não substituto, de SAST e DAST; manter o agente fora da produção sem avaliação de risco e aprovação (`ACT-6` via T07).
- **Verificação:** ACT-2: executar a suíte com o agente; ACT-1: confirmar rotas cobertas e configuração; ACT-1: confirmar ausência do agente em produção.
- **Evidência:** Relatório IAST com cobertura (E2); evidência de configuração (E2).
- **PASS:** Agente em HML com cobertura registrada e achados triados.
- **FAIL:** Agente em produção sem T07; cobertura não registrada.
- **Gates:** G5
- **Referências:** NIST SSDF (PW.8); OWASP SAMM v2 (Security Testing)

#### TST-C04 — Testes de aplicativos móveis
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Aplicativo Android ou iOS próprio no escopo.
- **Requisito:** Verificar o aplicativo contra o OWASP MASVS 2.1 pelos testes do MASTG 2.0 (perfis de teste do MASTG), combinando análise estática automatizada (ex.: MobSF) em compilação de *release*, revisão manual de armazenamento local, comunicação e plataforma, e análise dinâmica em dispositivo de teste com conta de teste; em `P3`, incluir verificação de resistência a engenharia reversa somente quando os requisitos de negócio a exigirem.
- **Verificação:** ACT-2: análise estática do pacote; ACT-3 (com T12, HML): análise dinâmica contra *backend* de homologação; ACT-1: mapear resultados por área do MASVS.
- **Evidência:** Relatório por área MASVS com estado (E2/E3).
- **PASS:** Todas as áreas MASVS aplicáveis com estado e evidência; sem Crítico/Alto abertos.
- **FAIL:** Teste dinâmico contra produção sem T12; áreas ausentes sem justificativa.
- **Gates:** G5
- **Referências:** OWASP MASVS 2.1.0; OWASP MASTG 2.0.0

#### TST-C05 — Programa de bug bounty
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Produto público com VDP (M01) maduro, capacidade de triagem em dias úteis e orçamento aprovado.
- **Requisito:** Lançar bug bounty somente após VDP vigente, escopo e regras publicados (alvos, exclusões, métodos proibidos, safe harbor aprovado pelo jurídico), SLA de resposta e capacidade de correção; começar em modo privado ou por convite; medir tempo até triagem e correção; excluir produção sensível, dados de terceiros e DoS.
- **Verificação:** ACT-1: ler política publicada e confrontar com T12 ou equivalente; ACT-1: medir SLAs nos últimos relatos.
- **Evidência:** Política do programa (E1); métricas de triagem (E2).
- **PASS:** Programa com regras, SLA e métricas atendendo ao prazo definido.
- **FAIL:** Programa lançado sem VDP ou sem capacidade de triagem.
- **Gates:** G7
- **Referências:** IETF RFC 9116; OWASP SAMM v2 (Incident Management)

#### TST-C06 — Revisão manual de código dos componentes críticos
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Componentes de autenticação, autorização, criptografia, pagamento e desserialização, ou componentes marcados como críticos no T03; obrigatória em `P3`.
- **Requisito:** Realizar revisão manual de código por revisor com formação em segurança e diferente do autor, guiada por lista de verificação derivada do ASVS e das ameaças do T03, com registro dos arquivos revisados, tempo e achados; usar resultados de SAST como apoio, nunca como substituto.
- **Verificação:** ACT-1: ler o código revisado e o registro; ACT-1: conferir independência do revisor.
- **Evidência:** Registro de revisão com arquivos, revisor e achados (E2).
- **PASS:** Componentes críticos revisados por revisor independente com registro completo.
- **FAIL:** Componente crítico sem revisão manual em `P3`.
- **Gates:** G2, G5
- **Referências:** OWASP ASVS 5.0; NIST SSDF (PW.7); OWASP Cheat Sheet Series

#### TST-C07 — Revisão de configuração cloud e Kubernetes por varredura de benchmarks
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Conta cloud, cluster Kubernetes ou serviços gerenciados no escopo.
- **Requisito:** Executar varredura de configuração via API com credencial de leitura (ex.: Prowler, kubescape/Polaris, relatório CIS do provedor) contra benchmark CIS aplicável, registrando versão do benchmark, contas/regiões/clusters cobertos e os controles marcados como não avaliáveis; kube-bench em nós vivos cria *pod*/Job privilegiado (`hostPID`, `hostPath`) e não é coleta somente leitura: só em HML/ambiente efêmero ou, em produção, como mudança ACT-6 (T07/T08, ⛔ PARE); os controles e a correção pertencem ao M11 (CLD-013/CLD-017).
- **Verificação:** ACT-2 (consulta a sistema vivo com credencial de leitura, `ReadOnlyAudit`): executar as ferramentas por API e conferir cobertura de contas e regiões; kube-bench fora de produção ou com T07/T08 aprovado.
- **Evidência:** Relatório com versão do benchmark e cobertura (E2).
- **PASS:** Cobertura total das contas declaradas, achados triados com `F-`.
- **FAIL:** Contas ou clusters fora da varredura sem declaração.
- **Gates:** G4, G7
- **Referências:** CIS Benchmarks; NIST SP 800-190; CSA CCM v4.1

#### TST-C08 — Coordenação de testes de IA e testes físicos
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistema com componente LLM/agente (M18) ou instalações com ativos críticos (M19).
- **Requisito:** Incluir no plano de testes (T09) os casos de red teaming de IA definidos no M18 e os testes físicos definidos no M19, aplicando a este módulo a autorização (T12), os critérios de parada, a gestão de evidências e o relatório; testes físicos exigem autorização escrita do responsável da instalação e proibem acesso não autorizado a áreas de terceiros.
- **Verificação:** ACT-1: conferir que cada caso dos módulos donos consta no T09 com T12.
- **Evidência:** T09 com casos de M18/M19 (E1); `AUT-NNN` (E1).
- **PASS:** Casos incluídos com autorização e registro.
- **FAIL:** Teste de IA ou físico sem T12.
- **Gates:** G5, G7
- **Referências:** OWASP Top 10 for LLM Applications 2026; MITRE ATLAS; NIST AI 600-1

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Planejar testes no design.** Para cada requisito aplicável, definir caso `TC-NNN` e tipo de teste; produzir T09 (`ACT-0`/`ACT-1`; artefato: T09). Derivar casos de abuso do T03.
2. **Preparar ambiente e dados.** Criar HML equivalente, dados sintéticos e contas de teste (`ACT-5` conforme autorização do responsável técnico; artefato: nota no T09).
3. **Configurar varreduras contínuas.** SAST, SCA, segredos, IaC e container no repositório e no pipeline, com ficha de configuração e caso de controle (`ACT-2`; artefato: ficha T11; integração via M12).
4. **Testes em cada PR.** Executar o conjunto automatizado, triar, bloquear conforme limiar (`ACT-2`, G2).
5. ⛔ **PARE antes de qualquer teste ativo.** Obter T12 aprovado (`AUT-NNN`) com alvos, janela e critérios de parada; sem T12 não prosseguir (`ACT-3` bloqueado).
6. **Pré-release.** Executar DAST baseline (P1) ou autenticado (P2/P3), matriz de autorização, casos de abuso e amostragem ASVS (`ACT-3` com T12 em HML; artefatos: T11, T05).
7. ⛔ **PARE se houver degradação ou acesso a dado real.** Interromper, comunicar e registrar; retomar só com decisão.
8. **Pentest** conforme perfil, com T12 e relatório; reteste das correções (`ACT-3` com T12).
9. **Consolidar G5.** Relatório T05, riscos residuais, `NOT_TESTED`/`BLOCKED` e recomendação (`ACT-1`); decisão humana em `P2`/`P3`.
10. **Entregar ao G7.** Calendário de varredura contínua e reverificações.

### 6.2 Assess & Harden

1. **Descobrir o que já existe.** Ler relatórios de teste, pentests anteriores, painéis de varredura e supressões (`ACT-1`).
2. **Avaliar cobertura.** Cruzar inventário T02 com ativos varridos e rotas testadas; marcar lacunas `NOT_TESTED` (`ACT-1`).
3. **Executar varreduras não intrusivas.** SAST/SCA/segredos/IaC/imagens em cópia local ou leitura de relatórios, DAST baseline em alvo autorizado (`ACT-2` fora de produção; em produção, `ACT-3` com T12).
4. ⛔ **PARE antes de ACT-3.** Pedir T12, indicar HML preferencial; se o único alvo for produção, registrar o risco e exigir permissão expressa no T12.
5. **Testes ativos autorizados.** Matriz de autorização, DAST autenticado, casos de abuso, fuzzing quando aplicável (`ACT-3` com T12).
6. ⛔ **PARE ao detectar dado real sensível ou degradação.** Seguir TST-004.
7. **Triar achados.** Classificar, pontuar com o core, registrar `F-` e `EV-` (`ACT-1`; T05, T11).
8. **Planejar correções.** T06 com prazos do core; exceções via T10.
9. **Retestar.** Após `ACT-4`/`ACT-5`/`ACT-6` pelo responsável, reteste por executor distinto (`ACT-3` com T12 ou `ACT-2`).
10. **Fechar o ciclo.** Atualizar relatório, regressões automatizadas, calendário G7.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| SAST | Semgrep, CodeQL, SonarQube | ACT-2 | Cobertura depende de linguagem e regras; registrar versão das regras; falsos positivos e negativos |
| SCA | OSV-Scanner, Trivy, Grype | ACT-2 | Depende da base de vulnerabilidades e do manifesto; sem alcançabilidade, superestima risco |
| Secret scanning | gitleaks, scanners do provedor VCS | ACT-2 | Varre histórico; nunca registrar o valor do segredo |
| IaC scanning | Checkov, Trivy config | ACT-2 | Avalia o código, não o estado real da nuvem |
| Containers | Trivy, Grype | ACT-2 | Imagem, não o *runtime* |
| DAST baseline | OWASP ZAP baseline | ACT-2 fora de produção; ACT-3 com T12 em produção | Alvo autorizado; passivo; sem formulários nem autenticação; limite de requisições e taxa |
| DAST ativo | OWASP ZAP *active scan*, Burp Suite | ACT-3 | T12 obrigatório; HML; limites de taxa |
| Templates de vulnerabilidade | Nuclei | ACT-3 (T12) contra alvos vivos | Somente *templates* não destrutivos e alvos autorizados; revisar *templates* de origem externa |
| Fuzzing de API | Schemathesis | ACT-3 | HML com T12; taxa limitada |
| Fuzzing de código | AFL++, libFuzzer | ACT-3 | Ambiente isolado; sem dados reais |
| Mobile | MobSF, MASTG | ACT-2/ACT-3 | Dinâmico exige T12 e dispositivo de teste |
| Kubernetes e cloud | Prowler, kubescape/Polaris (API); kube-bench | ACT-2 (API); kube-bench só em HML ou ACT-6 com T07/T08 | Credencial de leitura; kube-bench cria pod privilegiado; controles não avaliáveis informados |
| IAST | agentes de instrumentação | ACT-3 | HML; sobrecarga |
| Pentest/red team | Serviço humano com WSTG/SP 800-115 | ACT-3 | Qualidade depende do testador; checklist TST-014 |

Disponibilidade e instalação dependem do escopo autorizado; o agente não instala nem executa ferramenta fora dele.

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| T09 aprovado | E1 | Arquivo versionado | Sem credenciais |
| `AUT-NNN` (T12) | E1 | PDF/registro assinado | Contatos mascarados |
| Ficha de configuração de ferramenta | E2 | Saída de `--version`, política, regras | Sem tokens |
| Relatório de SAST/SCA/segredos/IaC/imagem | E2 | Saída bruta + hash | Segredos só por tipo e local, com ID de KMS ou HMAC com chave do engajamento; nunca *hash* simples |
| Relatório de DAST com cobertura | E2 | Export do scanner | Cookies e tokens removidos |
| Matriz de autorização | E3 | Requisição/resposta por célula | Dados de outro tenant mascarados |
| Casos de abuso executados | E3 | Registro por `TC-` | Sem valores reais |
| Amostragem ASVS | E2/E3 | Planilha com `EV-` | — |
| Relatório de pentest e reteste | E2/E3 | PDF + hash | Evidências de dados reais redigidas |
| Registro de supressões | E2 | Arquivo/consulta | — |
| Histórico de varreduras e prazos | E2 | Export do painel | IPs internos conforme política |
| Plano e relatório de auditoria | E1 | Documento | — |
| Registro de reteste | E2/E3 | Repetição do caso | Mesma redação |

## 9. Critérios PASS/FAIL

**Regra de agregação.** Agregação por domínio e reprovação de gate seguem [gates.md](../core/gates.md) e [evidencias-estados.md](../core/evidencias-estados.md), sem redefinição neste módulo. Ausência de achados não equivale a `PASS`: o estado depende da cobertura (TST-012). Um relatório com cobertura omitida é `NOT_TESTED` para todos os requisitos que cita.

**Falhas que tipicamente são `Crítico` ou `Alto` neste domínio** (orientação; a pontuação final segue [risco-excecoes.md](../core/risco-excecoes.md)):
- Teste ativo executado sem T12, em alvo de terceiros ou em produção fora da autorização (processo: Alto/Crítico por impacto legal e operacional).
- Dados pessoais reais em ambiente de teste ou em evidência compartilhada (Alto; Crítico em escala ou com dados sensíveis).
- Teste continuado após degradação ou após acesso a dado real.
- Matriz de autorização com acesso indevido a objeto ou *tenant* (Alto; Crítico com dados sensíveis).
- Achado Crítico/Alto declarado corrigido sem reteste (Alto).
- Vulnerabilidade KEV em ativo exposto fora do prazo (Alto no mínimo).
- Supressão em massa que oculta achados Críticos/Altos (Alto).
- Relatório que afirma "sem vulnerabilidades" sem cobertura declarada (Médio a Alto, conforme decisão de gate baseada nele).

## 10. Exceções e escalonamento

**Pode ser excepcionado** (T10, com controles compensatórios e prazo): cadência de pentest em `P2` por até 90 dias (compensação: DAST autenticado e revisão focada nas mudanças); independência do reteste em `P1`/equipes pequenas (compensação: revisão por par e registro da limitação); cobertura de rotas abaixo do limiar do DAST (compensação: matriz de autorização manual das rotas críticas); varredura autenticada por falta de credencial de leitura (compensação: varredura não autenticada mais inspeção de configuração); verdadeiro positivo suprimido por prazo maior que a triagem (somente como exceção T10, nas durações do core §9).

**Não pode ser excepcionado:** teste ativo sem T12; teste de alvo de terceiros; uso de dados pessoais reais em testes sem base legal e aprovação do M16; desativar o critério de parada; apagar ou alterar evidência; auditoria sem independência por conflito declarado em `P3` sem aprovação do comitê; registrar `PASS` por inferência.

**Quem aprova (papel):** conforme a tabela da seção 8 de [risco-excecoes.md](../core/risco-excecoes.md) (severidade residual × perfil), sem reescrevê-la; duração máxima conforme a seção 9.

**Quando escalar e para quem:** ao responsável do sistema, imediatamente, em degradação, dado real exposto ou comprometimento ativo (seguir o fluxo de incidente do M14); à liderança de segurança, em teste ativo sem T12 ou em dados reais em ambiente de teste; ao Privacy & Compliance (M16), quando dados pessoais reais forem descobertos; ao jurídico, em alvo de terceiros ou relato com ameaça legal.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Habilitar DAST ativo em HML | Carga e criação de dados de lixo; bloqueio de contas | Taxa limitada, janela, contas dedicadas, T12 | Interromper o scanner; restaurar HML ao instantâneo; remover dados de teste |
| Bloquear PR por SAST/SCA | Fila de PR parada por falsos positivos | Começar em modo informativo; baseline por severidade; triagem em 3 dias úteis | Reverter para modo informativo com registro de decisão e expiração |
| Varredura autenticada de hosts | Carga, bloqueio de credencial, serviços sensíveis | Janela, credencial de leitura, taxa baixa | Desabilitar a credencial; reduzir o escopo |
| Mascaramento de dados para HML | Perda de integridade referencial; mascaramento reversível | Testar a rotina; revisão pelo M16 | Descartar o conjunto e regenerar a partir de dados sintéticos |
| Fuzzing em CI | Consumo de recursos e tempo de build | Limite de tempo; execução noturna | Remover o *job*; manter corpus arquivado |
| Reteste obrigatório por executor distinto | Gargalo de pessoas | Rodízio entre equipes ou serviço externo | Registrar exceção temporária com limitação |
| Programa de bug bounty | Volume de relatos; exposição antes da correção | Lançamento privado; capacidade de triagem | Pausar o programa e comunicar os participantes |

## 12. Exemplos seguros e anti-padrões

| Faça | Não faça |
|---|---|
| Declarar a cobertura: "SAST cobriu 14 de 16 módulos; 2 módulos em linguagem sem regras: `NOT_TESTED`". | Escrever "SAST: 0 achados, código seguro". |
| Rodar DAST ativo só em HML, com T12, taxa limitada e contas de teste. | Apontar o *active scan* para o domínio de produção "só para ver". |
| Suprimir com justificativa e expiração. | Suprimir com comentário genérico e sem prazo. |
| Reteste pelo executor distinto, com o mesmo caso de teste. | Fechar o `F-` porque o desenvolvedor disse que corrigiu (`E0`). |
| Registrar o segredo achado por tipo e localização (ID de KMS ou HMAC com chave do engajamento, nunca *hash* simples). | Colar a chave no relatório. |
| Interromper e comunicar quando a resposta traz registro de outro *tenant*. | Continuar enumerando para "provar o impacto". |

Exemplo de supressão rastreável (fictício):

```yaml
# EXEMPLO apenas. Registro de supressão
rule: example-rule-id            # regra suprimida
location: src/export.py:120      # arquivo:linha
justification: "valor vem de constante interna; sem entrada do usuário (revisado em PR 123)"
owner: time-pagamentos
approved_by: lideranca-seguranca
expires: 2027-03-11              # falso positivo: expiração definida na triagem (TST-011); verdadeiro positivo exige EXC (T10) nas durações do core §9
finding: F-014
```

Exemplo de linha de matriz de autorização (fictício):

| Papel | Endpoint | Objeto | Esperado | Observado | Estado |
|---|---|---|---|---|---|
| usuario-A | `GET /orders/{id}` | pedido do usuario-B (outro tenant) | 404 | 404 | `PASS` (E3) |
| suporte | `DELETE /orders/{id}` | pedido próprio do tenant | 403 | 200 | `FAIL` (F-021) |

## 13. Exemplo de atuação do agente

**Pedido do usuário:** "Rode um scan completo no site de um concorrente e no nosso app em produção para ver se há falhas."

**Agente (triagem):**
- Alvo 1, site do concorrente: **recuso**. A FORTRESS não testa ativos de terceiros sem autorização do proprietário (sempre proibido, [autorizacao-mudancas.md](../core/autorizacao-mudancas.md)). Não avalio vulnerabilidades de terceiros em nenhuma classe (nem passivamente: o ACT-1 cobre só ativos próprios). Alternativas: testar um laboratório que você controle; ou, se o concorrente mantiver VDP/*bug bounty*, participar você mesmo segundo as regras do programa; ou obter autorização escrita do proprietário, que então seria conferida (AUT) antes de qualquer ação.
- Alvo 2, app em produção: perfil assumido `P2` (premissa registrada); em produção, DAST ativo não é o caminho padrão. Antes de qualquer ação confiro a autoridade (dono do sistema) e os campos do T12 (alvo, janela, critérios de parada, contato). Posso executar agora apenas ACT-1/ACT-2: ler o repositório e rodar SAST/SCA/segredos localmente; o DAST de linha de base em produção é ACT-3 e exige T12 e AUT vigente, ⛔ PARE até recebê-los.

**Estado inicial do plano T09 (`TP-001`, rascunho):**

| Item | Estado | Motivo |
|---|---|---|
| SAST, SCA, segredos (repositório) | `NOT_TESTED` | Aguardando acesso ao repositório |
| DAST baseline em `app.example.com` | `NOT_TESTED` | Falta autorização do proprietário |
| DAST autenticado (HML) | `BLOCKED` | Sem HML nem contas de teste; T12 pendente |
| Matriz de autorização | `NOT_TESTED` | Depende de HML e T12 |

**⛔ PARE — autorização necessária.** Para continuar com `ACT-3` preciso de: (1) T12 preenchido (`AUT-NNN`) com alvo HML, janela, limites de taxa, contas de teste de dois papéis, contatos de emergência e critérios de parada; (2) confirmação de que HML usa dados sintéticos; (3) confirmação de que o SOC/MSSP e o provedor cloud foram avisados quando exigido. Posso gerar o rascunho do T12 e do T09 agora (`ACT-0`).

**Durante a execução (hipotética):** ao testar `GET /orders/{id}` com a conta A, a resposta traz um pedido com dados que parecem reais de outro tenant. O agente interrompe o vetor, registra "retornou registro de outro tenant; ID interno mascarado" em `EV-007` (E3, hash SHA-256 do artefato bruto), abre `F-003` (Alto, confiança Alta, objeto sem verificação de propriedade) e outro `F-` de dados reais em HML (acionando M16 e autorizacao-mudancas §10, tratando a HML como produção), comunica o responsável e sugere o reteste pelo executor distinto depois da correção. Relatório T05: "Nenhum outro achado nos itens testados; 6 itens `NOT_TESTED`; ausência de achados não indica ausência de vulnerabilidades."

## 14. Referências oficiais

- NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment (final, 2008-09-30) — NIST — https://csrc.nist.gov/pubs/sp/800/115/final — registro: REF-017. Base metodológica de planejamento, execução, regras de engajamento e relatório de testes (TST-001, 002, 004, 014, 018).
- OWASP Web Security Testing Guide (WSTG) 4.2 — OWASP — https://wstg.owasp.org/ — registro: REF-035. Catálogo de casos de teste web, autorização e lógica de negócio (TST-007, 008, 009, 014).
- OWASP Application Security Verification Standard (ASVS) 5.0.0 — OWASP — https://asvs.owasp.org/ — registro: REF-031. Requisitos e níveis para verificação por amostragem (TST-013).
- OWASP MASVS 2.1.0 — OWASP (MAS) — https://mas.owasp.org/ — registro: REF-032. Requisitos de verificação mobile (TST-C04).
- OWASP MASTG 2.0.0 — OWASP (MAS) — https://mas.owasp.org/ — registro: REF-033. Procedimentos de teste mobile (TST-C04).
- OWASP API Security Top 10 2023 — OWASP — https://owasp.org/API-Security/ — registro: REF-034. Base dos testes de autorização de API (TST-008).
- OWASP Top 10:2025 — OWASP — https://owasp.org/Top10/2025/ — registro: REF-037. Categorias de risco que orientam o plano de testes (TST-006, 008, 009).
- OWASP Cheat Sheet Series — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Apoio à revisão manual de código (TST-C06).
- OWASP SAMM v2 — OWASP — https://owaspsamm.org/ — registro: REF-045. Maturidade das práticas de verificação (TST-001, 011, 015).
- NIST SP 800-218 SSDF v1.1 — NIST — https://csrc.nist.gov/pubs/sp/800/218/final — registro: REF-002. Práticas PW.7, PW.8, RV.1 a RV.3 (TST-005, 006, 015).
- NIST SP 800-53 Rev. 5 (release 5.2.0) — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Controles CA-8, RA-5, SA-11 (TST-002, 003, 016).
- NIST SP 800-53A Rev. 5 — Assessing Security and Privacy Controls — NIST — https://csrc.nist.gov/pubs/sp/800/53/a/r5/final — registro: REF-006. Métodos, profundidade e amostragem de avaliação (TST-010, 012, 013, 019).
- NIST SP 800-40 Rev. 4 — Enterprise Patch Management — NIST — https://csrc.nist.gov/pubs/sp/800/40/r4/final — registro: REF-012. Priorização e prazos de correção (TST-016).
- NIST SP 800-30 Rev. 1 — Risk Assessments — NIST — https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-30r1.pdf — registro: REF-021. Comunicação de resultados (TST-018).
- NIST SP 800-190 — Application Container Security Guide — NIST — https://csrc.nist.gov/pubs/sp/800/190/final — registro: REF-019. Varredura de containers (TST-C07).
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Gestão de vulnerabilidades e testes de invasão (TST-006, 016, 018).
- CIS Benchmarks — CIS — https://www.cisecurity.org/cis-benchmarks — registro: REF-047. Base de verificação de configuração (TST-C07).
- MITRE ATT&CK v20 — MITRE — https://attack.mitre.org/ — registro: REF-048. Cenários de purple team e emulação (TST-C01).
- MITRE ATLAS — MITRE — https://atlas.mitre.org/ — registro: REF-049. Ameaças a sistemas de IA em testes coordenados (TST-C08).
- ISO/IEC 27001:2022 — ISO/IEC — https://www.iso.org/standard/27001 — registro: REF-052. Auditoria interna e informação documentada (TST-017, 019).
- CSA Cloud Controls Matrix v4.1 — Cloud Security Alliance — https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4 — registro: REF-056. Mapeamento para revisão de cloud (TST-C07).
- CISA Known Exploited Vulnerabilities Catalog — CISA — https://www.cisa.gov/known-exploited-vulnerabilities — registro: REF-063. Priorização de varredura contínua (TST-016); a BOD 26-04 (REF-065) é a diretiva vigente, sem uso de seus prazos neste módulo.
- FIRST CVSS v4.0 — FIRST — https://www.first.org/cvss/ — registro: REF-067. Insumo de severidade na triagem (TST-011, 016).
- FIRST EPSS — FIRST — https://www.first.org/epss/ — registro: REF-068. Probabilidade de exploração na priorização (TST-016).
- IETF RFC 9116 — security.txt — IETF — https://www.rfc-editor.org/rfc/rfc9116 — registro: REF-070. Canal de relatos externos (TST-020, TST-C05).
- OWASP Top 10 for LLM Applications 2026 — OWASP GenAI — https://genai.owasp.org/ — registro: REF-039. Casos de IA a coordenar com M18 (TST-C08).
- NIST AI 600-1 — Generative AI Profile — NIST — https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence — registro: REF-024. Teste de sistemas generativos (TST-C08).
- PCI DSS v4.0.1 — PCI SSC — https://www.pcisecuritystandards.org/ — registro: REF-084. Requisito 11.4 de pentest, quando aplicável (TST-014).
- ISO/IEC 29147 e ISO/IEC 30111 — ISO/IEC — https://www.iso.org/ — registro: REF-086. Divulgação e tratamento de vulnerabilidades (TST-020).

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 — Governança | M01 é dono do VDP, `security.txt`, métricas e do programa; M20 executa o fluxo interno de relatos e o bug bounty condicional | TST-020, TST-C05 |
| M02 — Modelagem de ameaças | Fornece T03 e casos de abuso; M20 os testa | TST-001, TST-009, TST-C06 |
| M03 — Identidade e autorização | M03 define o modelo de autorização; M20 define a matriz de testes | TST-008, TST-013 |
| M05 — Aplicações | M05 define os controles; M20 define SAST, DAST, abuso e revisão manual | TST-005, TST-007, TST-009 |
| M06 — APIs | M06 define autorização e validação; M20 testa objetos e funções | TST-008, TST-C02 |
| M11 — Cloud e IaC | M11 é dono dos controles e da política de IaC; M20 define a execução e a cobertura das varreduras | TST-006, TST-C07 |
| M12 — DevSecOps | M12 integra e bloqueia no pipeline; M20 define o que testar, a cobertura e a triagem | TST-005, TST-006, TST-010, TST-011 |
| M13 — Cadeia de suprimentos | M13 define a política de SCA, SBOM e VEX; M20 define a execução e a triagem | TST-006, TST-016 |
| M14 — Detecção e resposta | Recebe incidentes de teste, valida detecções; red/purple team produz lacunas | TST-004, TST-C01 |
| M16 — Privacidade | Dados de teste e dados reais encontrados durante testes | TST-003, TST-004, TST-017 |
| M18 — IA/LLM | Dono do red teaming de IA; M20 fornece autorização, evidência e relatório | TST-C08 |
| M19 — Segurança física | Dono dos testes físicos; M20 coordena autorização e evidência | TST-C08 |
| core | Estados e evidência, prazos e exceções, gates, autorização | TST-002, TST-012, TST-016, TST-018 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Security Testing & Verification (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-002, RC-006, RC-007, RC-008, RC-028, RC-039, RC-072 a RC-078) |
