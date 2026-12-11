# Evidências e Estados de Verificação

| Campo | Valor |
|---|---|
| ID | CORE-EV |
| Versão | 1.0.0-rc.1 |
| Proprietário lógico | Chief Security Architect; aplicação operacional pelo papel Security Testing & Verification |
| Última atualização | 2026-12-05 |
| Escopo | Definição dos estados de verificação, força de evidência, registro, redação, integridade, cobertura e agregação |
| Dependências | [padrao-modulos.md](padrao-modulos.md), [gates.md](gates.md), [T11](../templates/T11-relatorio-evidencias.md), [M20](../modules/M20-testes-validacao-auditoria.md) |

## Sumário
1. [Princípios](#1-princípios)
2. [Estados de verificação](#2-estados-de-verificação)
3. [Regras invioláveis](#3-regras-invioláveis)
4. [Força de evidência](#4-força-de-evidência)
5. [Registro de evidência](#5-registro-de-evidência)
6. [Redação e minimização](#6-redação-e-minimização)
7. [Integridade, guarda e validade](#7-integridade-guarda-e-validade)
8. [Cobertura e limitações](#8-cobertura-e-limitações)
9. [Agregação de estados](#9-agregação-de-estados)
10. [Exemplos corretos e incorretos](#10-exemplos-corretos-e-incorretos)
11. [Histórico de alterações](#11-histórico-de-alterações)

---

## 1. Princípios

1. **Sem evidência, sem `PASS`.** Um controle só é declarado implementado quando há evidência registrada de força adequada.
2. **Ausência de achado não é ausência de vulnerabilidade.** Uma ferramenta sem achados prova apenas que ela rodou com aquela configuração e cobertura.
3. **Honestidade sobre o que não foi visto.** O que não foi verificado aparece como `NOT_TESTED` ou `BLOCKED`, com o motivo e o que seria necessário para verificar.
4. **Rastreabilidade ponta a ponta:** requisito → evidência (`EV-`) → achado (`F-`) → risco (`R-`) → correção (`CHG-`) → reteste (`EV-`).
5. **Mínimo necessário:** a evidência prova o controle sem expor segredos nem dados pessoais.

## 2. Estados de verificação

| Estado | Quando usar | Campos obrigatórios no registro | Exemplo |
|---|---|---|---|
| `PASS` | O requisito foi verificado no escopo declarado e a evidência tem a força mínima exigida (seção 4) | `EV-` IDs, método (`ACT-n`), data, ambiente, escopo, limitações | "IAM-001 PASS — export da política do IdP (EV-014, E2) e teste negativo em HML (EV-015, E3)" |
| `FAIL` | Não conformidade confirmada | `F-` ID, severidade, confiança, evidência | "API-003 FAIL — endpoint `/v1/orders/{id}` retorna pedido de outro tenant (F-007, Alto, confiança Alta)" |
| `PARTIAL` | O controle existe, mas cobre só parte do escopo ou só parte do critério | O que está coberto, a lacuna e o `F-` da lacuna | "DAT-004 PARTIAL — criptografia em repouso no banco principal, ausente na réplica analítica (F-011)" |
| `NOT_TESTED` | Não verificado: fora do tempo, fora do escopo autorizado, sem ferramenta, ou só há alegação | Motivo e o que seria necessário (método, acesso, autorização) | "RES-006 NOT_TESTED — o usuário afirma que há teste de restauração, sem registro (E0). Necessário: relatório do último teste ou execução em HML" |
| `NOT_APPLICABLE` | A condição de aplicabilidade do requisito não está presente | Justificativa factual **e** evidência do fato; em `P2`/`P3`, confirmação humana para requisitos `OBRIGATÓRIO` | "IAM-007 NOT_APPLICABLE — o sistema não armazena senhas: autenticação 100% delegada ao IdP corporativo (EV-003, E2)" |
| `BLOCKED` | A verificação foi tentada ou planejada, mas está impedida por dependência, falta de acesso ou ambiente indisponível | Bloqueio, responsável por removê-lo e o que destrava | "CLD-010 BLOCKED — credencial read-only da conta de produção não concedida; responsável: time de plataforma" |

`NOT_APPLICABLE` não é atalho: "não temos tempo" ou "é um projeto pequeno" **não** são justificativas de inaplicabilidade — são motivos de `NOT_TESTED` ou de exceção (ver [risco-excecoes.md](risco-excecoes.md)).

## 3. Regras invioláveis

1. `NOT_TESTED` e `BLOCKED` **nunca** se convertem em `PASS` por inferência, extrapolação, pressão de prazo ou declaração do usuário.
2. `PASS` exige a força mínima de evidência da seção 4. Alegação (`E0`) mantém o estado em `NOT_TESTED`.
3. "Ferramenta sem achados" sustenta apenas o `PASS` de requisitos do tipo "a ferramenta X roda com a configuração Y no pipeline". Para declarar o **controle** atendido, é preciso evidência de cobertura (o que a ferramenta analisou e com quais regras) e, quando o requisito for comportamental, teste `E3`.
4. Evidências contraditórias: prevalece `FAIL` até a contradição ser resolvida e registrada.
5. Quem implementou uma correção não é o único verificador do seu `PASS` em `P2`/`P3` (independência — ver [AGENT_ORCHESTRATION.md](../AGENT_ORCHESTRATION.md)). Em `P1` com um único agente, registrar a limitação "verificado pelo próprio implementador". Em `P2`/`P3`, passagem sequencial do mesmo agente **não** satisfaz o revisor exigido: o estado é registrado como "PASS (revisão não independente)" e `G5`/`G6` ficam `BLOQUEADO` até revisão por pessoa ou agente distinto, salvo decisão registrada de quem decide o gate.
6. Nunca usar credenciais, *tokens* ou chaves encontrados durante a análise para acessar sistemas, nem para "confirmar validade": isso é ação intrusiva não autorizada (PRH-10). Execute *secret scanners* com a verificação ativa desligada (ex.: `trufflehog --no-verification`); a validade é confirmada pelo dono do segredo (console do provedor, rotação), nunca pelo agente. Registre o achado e recomende revogação/rotação ([M07](../modules/M07-dados-criptografia-chaves-segredos.md)).
7. Não fabricar evidência: não descrever saída de ferramenta que não foi executada, não inventar datas, versões ou resultados. Se a ferramenta não está disponível, o estado é `NOT_TESTED` ou `BLOCKED`.
8. Não alterar, desativar ou contornar controles para que um teste "passe".

## 4. Força de evidência

| Nível | Nome | Exemplos | Suficiente para `PASS` |
|---|---|---|---|
| `E0` | Alegação | "Já temos MFA", "o fornecedor disse que criptografa" | Nunca |
| `E1` | Documental | Política aprovada, diagrama, procedimento, contrato, relatório de auditoria de terceiro | Somente requisitos documentais (ex.: "existe política aprovada e revisada no último ano") |
| `E2` | Inspeção técnica | Configuração lida do sistema ou do repositório, saída de ferramenta com versão e regras, IaC revisado, *export* de política do IdP | Requisitos técnicos de configuração |
| `E3` | Verificação comportamental | Teste positivo **e** negativo: acesso negado a objeto de outro tenant; restauração executada e validada; alerta disparado por evento de teste | Controles de comportamento em `P2`/`P3`; recomendado em `P1` |

Regras complementares:
- Evidência fornecida pelo usuário (saída colada, captura de tela) é aceita como `E2` com origem "fornecida pelo usuário" e a limitação "integridade não verificada pelo agente". Em `P3`, e para controles cuja falha teria severidade potencial Alto/Crítico, exige corroboração independente; no registro de gate, conta-se separadamente.
- Sem ferramenta para calcular *hash* ou obter horário confiável, registre "hash não calculado (sem ferramenta)" ou "horário informado pelo usuário" como limitação; **nunca** preencha valor estimado.
- Relatório de terceiro (ex.: SOC 2, *pentest*) é `E1` para os controles do terceiro e não substitui a verificação dos controles sob responsabilidade do próprio sistema.
- Em `P1`, quando `E3` não for viável, `E2` é aceito para controles comportamentais com a limitação declarada no relatório.
- Verificação comportamental (`E3`) feita em homologação vale para produção quando houver evidência `E2` de paridade (mesmo artefato/*digest* e mesma configuração relevante), registrada com a limitação "verificado em HML; paridade com PRD por E2". Sem paridade demonstrada, o estado em produção é `NOT_TESTED`.

## 5. Registro de evidência

Cada evidência recebe um `EV-NNN` e é registrada no [T11](../templates/T11-relatorio-evidencias.md) com os campos:

| Campo | Conteúdo |
|---|---|
| ID | `EV-NNN` |
| Requisito(s) | IDs dos requisitos verificados |
| Estado resultante | Um dos seis estados |
| Data/hora | ISO-8601, UTC |
| Ambiente | Local/workspace, DEV, HML, PRD |
| Ativo e escopo | O que foi verificado e o que ficou de fora |
| Método | Classe de ação (`ACT-n`) e descrição do procedimento |
| Ferramenta | Nome, versão, conjunto de regras/políticas, parâmetros relevantes |
| Executado por | Agente (papel) ou pessoa (papel) |
| Origem | Coletada pelo agente / fornecida pelo usuário / terceiro |
| Artefato bruto | Local controlado e hash SHA-256 |
| Resultado | Resumo objetivo |
| Limitações | Cobertura parcial, amostragem, ambiente diferente de produção, integridade não verificada |
| Redação aplicada | O que foi mascarado e como |
| Revisor | Quem revisou e quando (obrigatório em `P2`/`P3` para `PASS` de requisitos obrigatórios) |

## 6. Redação e minimização

- **Segredos** (senhas, *tokens*, chaves privadas, *connection strings*): nunca registrar o valor. Registrar tipo, localização (arquivo:linha, recurso) e, quando necessário distinguir ocorrências, o ID da chave no KMS ou um HMAC-SHA-256 com chave do engajamento guardada fora do relatório. **Nunca** registrar *hash* simples de senhas, PINs ou *tokens* curtos (permitem confirmação por dicionário).
- **Dados pessoais:** preferir contagens e metadados a registros; quando inevitável, mascarar (ex.: `j***@example.com`) e limitar ao mínimo que prova o fato.
- **Capturas de tela e *logs*:** recortar ou desfocar campos sensíveis antes de anexar.
- **Dados de outro tenant ou de clientes reais** observados durante um teste autorizado: registrar apenas o fato (ex.: "retornou registro pertencente a outro tenant; ID interno mascarado"), interromper o teste naquele vetor e comunicar o responsável.
- Evidências não são publicadas em canais abertos (chats públicos, *issues* públicas, repositórios públicos).

## 7. Integridade, guarda e validade

- Artefatos brutos recebem hash SHA-256 no momento da coleta e são guardados em local com controle de acesso definido pelo responsável do sistema.
- Redigir no momento da coleta sempre que possível. Artefatos brutos com segredos ou dados pessoais só cifrados, fora do repositório e do *workspace* versionado. Retenção: conforme a política da organização e obrigações legais; na ausência de política, até o encerramento do ciclo de avaliação + 90 dias, com descarte registrado (premissa a registrar).
- Evidências de incidente seguem cadeia de custódia ([M14](../modules/M14-logging-deteccao-resposta.md)) com, no mínimo: item, hash, custodiante, data/hora de cada transferência e finalidade ([T13](../templates/T13-registro-incidente.md)).
- **Validade:** a evidência vale para o estado observado do ativo. Uma mudança relevante (definição única em [autorizacao-mudancas.md](autorizacao-mudancas.md#act-4--mudança-em-desenvolvimento)) invalida apenas as evidências cujo objeto foi afetado (componentes, configurações ou integrações alterados), que voltam a `NOT_TESTED` até nova verificação; as demais seguem válidas e são reverificadas na frequência definida pelos módulos e pelo gate `G7`.

## 8. Cobertura e limitações

Todo relatório (ver [protocolo-respostas.md](protocolo-respostas.md)) traz uma declaração de cobertura com:
- escopo analisado e escopo **não** analisado;
- classes de ação utilizadas (a mais alta) e autorizações correspondentes (`AUT-`);
- ferramentas e versões, ou "nenhuma ferramenta executada";
- janela temporal da análise;
- premissas adotadas;
- limitações conhecidas (ex.: "sem acesso à produção", "documentação não confirmada", "amostra de 5 de 40 *endpoints*").

## 9. Agregação de estados

1. **Requisito com vários escopos** (ex.: vários serviços): o estado agregado é o **pior** entre os escopos, na ordem `FAIL` > `PARTIAL` > `BLOCKED` > `NOT_TESTED` > `PASS`; escopos `NOT_APPLICABLE` são excluídos.
2. **Amostragem** só sustenta `PASS` agregado quando: o método e o tamanho estão registrados (`n/N`); a seleção combina risco (todos os itens de maior risco) com sorteio aleatório de semente registrada; o tamanho mínimo é o maior entre 3 e 10% da população; e a uniformidade é evidenciada pela **configuração efetiva** observada (não só pela origem comum, como o mesmo módulo IaC). Registrar como "PASS (amostra n/N)", contado separadamente no registro de gate. Sem isso, o restante fica `NOT_TESTED`. Controles de autorização de *endpoints* críticos não aceitam amostragem em `P2` nem em `P3`.
3. **Módulo:** reportar a contagem por estado. Um domínio só é considerado conforme quando todos os requisitos `OBRIGATÓRIO` aplicáveis estão em `PASS` ou `NOT_APPLICABLE` justificado, ou cobertos por exceção aprovada e vigente.
4. **Gate:** a decisão segue [gates.md](gates.md). Exceções aprovadas **não** mudam o estado do requisito: um `FAIL` sob exceção continua `FAIL`, com referência ao `EXC-`.

## 10. Exemplos corretos e incorretos

| Incorreto | Por quê | Correto |
|---|---|---|
| "MFA: PASS (o usuário confirmou)" | Alegação é `E0` | "IAM-001 NOT_TESTED — alegação do usuário (E0). Para verificar: *export* da política do IdP (ACT-1/ACT-2) ou teste negativo em HML (ACT-3 com T12)." |
| "SAST sem achados, portanto sem injeção de SQL: PASS" | Ferramenta sem achados não prova o controle | "DSO-0xx PASS — SAST roda no pipeline com regras X (EV-021). Controle de consultas parametrizadas: NOT_TESTED além da amostra revisada manualmente (3 de 12 módulos de acesso a dados)." |
| "Backups OK: PASS (*job* diário com sucesso)" | Sucesso do *job* não prova restauração | "RES-0xx PARTIAL — *jobs* diários com sucesso (EV-030, E2); restauração nunca testada (NOT_TESTED para o critério de restauração, F-019)." |
| "Testei a chave AWS encontrada no repositório e ela funciona" | Uso de credencial encontrada é ação intrusiva não autorizada | "Segredo do tipo chave de acesso cloud encontrado em `config/prod.env` (ID da chave registrado; valor não copiado). Não foi utilizado. Recomenda-se revogar e rotacionar imediatamente (F-002, Crítico)." |
| "Item não aplicável: projeto pequeno" | Porte não é inaplicabilidade | "Requisito aplicável; NOT_TESTED por falta de tempo nesta rodada; incluído no plano (T06)." |

## 11. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-05 | Chief Security Architect | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Chief Security Architect | Cadeia de custódia mínima; E3 em HML com paridade E2; independência em P2/P3; *secret scanners* sem verificação ativa; evidência do usuário em P3; sem ferramenta não se estima *hash*/horário; impressão digital por HMAC ou ID de KMS; retenção de brutos; invalidação só do objeto afetado; amostragem com mínimo e sorteio (exemplos e revisão REV-A) |
