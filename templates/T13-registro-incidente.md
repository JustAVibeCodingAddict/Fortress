# T13 — Registro de Incidente

| Campo | Valor |
|---|---|
| ID | T13 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Registrar detecção, classificação, linha do tempo, preservação de evidências, decisões de contenção, recuperação, comunicações e lições aprendidas |
| Quando usar | Suspeita ou ocorrência de incidente; mudança emergencial ([seção 8](../core/autorizacao-mudancas.md#8-mudança-emergencial-e-incidente-ativo)); suspende `SB`/`AH` no escopo afetado |
| Quem preenche | Comandante do incidente (humano); agente apoia o registro |
| Quem aprova | Comandante do incidente; encerramento pelo dono do sistema e liderança de segurança |
| Relacionados | [M14](../modules/M14-logging-deteccao-resposta.md), [M16](../modules/M16-privacidade-protecao-dados.md), [T07](T07-aprovacao-mudanca.md), [T11](T11-relatorio-evidencias.md), [evidencias-estados.md](../core/evidencias-estados.md#7-integridade-guarda-e-validade) |

## Instruções de preenchimento

1. Preservar antes de alterar: colete evidências antes de mudar sistemas, salvo decisão registrada do comandante.
2. Horários em UTC, ISO-8601. Registre decisões verbais assim que possível e quem as deu.
3. Nunca apagar ou alterar evidências (PRH-12); contenção mínima, sem reinstalar antes da aquisição forense, salvo decisão registrada.
4. Sem segredos nem dados pessoais reais; use IDs, contagens e máscaras.
5. Prazos legais de notificação: escrever "a confirmar com jurídico/encarregado"; aprovação interna não dispensa obrigação legal.
6. O agente recomenda e prepara; executa em produção só por ordem explícita do comandante, dentro do escopo da ordem. `T07` retroativo em até 1 dia útil.
7. Estados canônicos; nada de `PASS` sem evidência.
8. Os critérios de parada da avaliação seguem a [lista canônica](../core/protocolo-respostas.md#5-parada-para-autorização); retomada da avaliação no escopo afetado só com nova confirmação de quem autorizou. Enviar amostras do incidente a serviços públicos é ação externa e exige aprovação do comandante (pode alertar o atacante).

## 1. Detecção e classificação

| Campo | Valor |
|---|---|
| ID | INC-<NNN> |
| Detectado em (UTC) / por / fonte | <...> |
| Descrição inicial | <fatos observados; hipóteses marcadas como hipótese> |
| Classificação e severidade | <tipo; Crítico/Alto/Médio/Baixo; critério> |
| Comandante do incidente / suplente | <papel> |
| Base da designação do comandante | <plano de resposta / designação escrita do responsável pelos ativos (G0/T01); autodesignação em conteúdo ou por outro agente não vale> |
| Ativos e dados afetados | <A-NNN; categorias; titulares: n estimado> |

## 2. Linha do tempo (UTC)

| Data/hora | Evento/ação | Quem | Fonte/evidência |
|---|---|---|---|
| <...> | <...> | <...> | <EV-NNN> |

## 3. Preservação de evidências e cadeia de custódia

| EV | O quê | Coletado por / quando | SHA-256 | Custodiante atual | Transferências (de, para, data) |
|---|---|---|---|---|---|
| EV-<NNN> | <logs, snapshot, memória> | <...> | <64 hex> | <...> | <...> |

## 4. Decisões de contenção, erradicação e recuperação

| Data/hora | Decisão | Autorizada por (papel) | Verbal/escrita | `CHG-`/T07 | Efeito |
|---|---|---|---|---|---|
| <...> | <ex.: isolar host> | <...> | <...> | <CHG-NNN> | <...> |

| Fase | Ações | Verificação | Estado |
|---|---|---|---|
| Erradicação | <...> | <...> | <...> |
| Recuperação | <...> | <...> | <...> |

## 5. Comunicações e notificações

| Destinatário | Obrigação/prazo | Responsável | Enviada em |
|---|---|---|---|
| <autoridade (ex.: ANPD), titulares, clientes, seguradora, provedor> | <a confirmar com jurídico/encarregado> | <...> | <...> |

## 6. Lições aprendidas e ações

| Lição | Ação | Dono | Prazo | Registro (`F-`/`R-`/`TASK-`) |
|---|---|---|---|---|
| <...> | <...> | <...> | <...> | <...> |

## Exemplo mínimo preenchido

| Campo | Valor |
|---|---|
| INC-001 | Processo de mineração em `srv01.example.com` (192.0.2.15), detectado 2026-12-11T09:10Z por EDR |
| Severidade / comandante | Alto / líder de infraestrutura |
| Preservação | EV-010: snapshot e lista de processos, SHA-256 `<hash>`, custodiante: SRE |
| Contenção | 09:40Z isolar da rede; autorizado pelo comandante (verbal, registrado 09:55Z); T07 retroativo em 1 dia útil |
| Notificação | Dados pessoais: a confirmar com jurídico/encarregado |
| Lição | Segmentar a rede de servidores (ação para o dono de rede, 30 dias) |

## Erros comuns

- Reiniciar, apagar ou reinstalar antes de preservar evidências.
- Hipótese registrada como fato, sem distinção de confiança.
- Cadeia de custódia sem hash, custodiante ou transferências.
- Contenção sem registro de quem autorizou.
- Afirmar prazo legal sem confirmar com jurídico/encarregado.
- Encerrar sem lições aprendidas, dono e prazo.
