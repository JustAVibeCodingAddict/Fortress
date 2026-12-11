# REV-D — Revisão de documentação e consistência (TASK-030)

| Campo | Valor |
|---|---|
| Revisor | Documentation & Consistency Reviewer (não autor dos arquivos revisados) |
| Classe de ação | ACT-1 (documental; nenhum teste, nenhum acesso a sistemas) |
| Escopo editável | `examples/EX01–EX03`, `templates/*` (T01–T14 e README), `GLOSSARIO.md`, `checklists/{README,preflight-agente,secure-build,assess-harden,mudanca-producao}.md`, `matrices/{aplicabilidade,cobertura-ameacas}.md` (só IDs e links) |
| Somente relatado | `core/`, `SKILL.md`, `AGENT_ORCHESTRATION.md`, `modules/`, `references/`, `tools/`, `README.md`, arquivos gerados |
| Referência | `core/gates.md` §2 (7 regras), `core/risco-excecoes.md` §4–§9, `core/autorizacao-mudancas.md`, `core/protocolo-respostas.md` §5, `core/evidencias-estados.md`, DEC-023 a DEC-037 |
| Estado | CONCLUÍDO; validador `python3 -I tools/validate_fortress.py`: 0 erro(s), 0 aviso(s) |

## Resumo

Os exemplos foram escritos antes das correções e divergiam do núcleo atual em quatro pontos recorrentes: (1) **numeração das regras do algoritmo de gate** (regras 4 e 5 trocadas, regra 1 usada para qualquer `FAIL`); (2) **exceções tratadas como vigentes antes de os compensatórios serem verificados**, com duração/residual fora do núcleo (pior caso de `NOT_TESTED`, severidade original); (3) **autorização sem origem/canal** e classe de ação pelo rótulo do ambiente (consulta anônima à produção como `ACT-2`; *merge* sem declarar que não aciona *deploy*); (4) **independência** (passagem sequencial aceita como revisor em `P2`/`P3`). Todos foram corrigidos nos três exemplos, mantendo os cenários fictícios. Os templates já refletiam boa parte do núcleo; foram acrescentados canal de concessão (T07, T12), exceção vigente/temporária e renovações (T10, T06), decisão de risco e contagens à parte (T05), classe pelo efeito, ação externa/instalação, DAST de linha de base em PRD e lista canônica de parada. O glossário recebeu 26 termos e 2 ajustes. Nos módulos (amostra de §9, §10 e §13 dos 20) restam contradições com o núcleo, todas **relatadas** (DC-044 a DC-054); as de maior efeito são a duração de exceção pela "severidade residual" (M17, M18, M19), o DAST de linha de base como `ACT-2` sem exceção para produção (M20) e a numeração de regras de gate citada em M11, M12, M13 e no próprio núcleo (§12 de `gates.md`, §4 de `risco-excecoes.md`).

Contagem: **Crítico 0 · Alto 10 · Médio 30 · Baixo 14 = 54 itens (43 corrigidos, 11 relatados)**. Severidade pelo efeito sobre um agente que copia o texto: Alto = leva a decisão de gate, classe ou autorização incorretas; Médio = inconsistência que induz erro de leitura; Baixo = termo, formato ou completude.

Limites: a revisão dos módulos é amostral (§9, §10, §13) e documental; o reteste dos números (contagens de estados nos exemplos) não foi feito, pois são fictícios; a correção técnica de requisitos não foi revisada.

## Achados

| ID | Severidade | Arquivo:linha | Problema | Ação |
|---|---|---|---|---|
| DC-001 | Médio | examples/EX01-projeto-pequeno.md:76,155 | Gates G0 e G1 sem item em aberto citavam "regra 5"; o algoritmo manda regra 6 (`APROVADO`) | CORRIGIDO |
| DC-002 | Baixo | examples/EX01-projeto-pequeno.md:153 | G1 declarava requisitos "não avaliados"; `gates.md` §1 manda avaliar a incorporação em G0/G1 | CORRIGIDO |
| DC-003 | Médio | examples/EX01-projeto-pequeno.md:340 | G5 `APROVADO COM EXCEÇÕES` citava "regra 4"; é regra 5 (e as regras 1 a 4 não se aplicam) | CORRIGIDO |
| DC-004 | Médio | examples/EX01-projeto-pequeno.md:346 | Contrafactual "sem exceções" citava regra 1 e regra 3 incorretas (Alto sem exceção = regra 2; `NOT_TESTED` = regra 4) | CORRIGIDO |
| DC-005 | Médio | examples/EX01-projeto-pequeno.md:322-324 | EXC-002 cobria `NOT_TESTED` com residual Médio 3; o núcleo pontua como `FAIL` (pior caso); duração e autoridade ajustadas (Alto, ≤ 90 dias, registro explícito do dono em `P1`) | CORRIGIDO |
| DC-006 | Baixo | examples/EX01-projeto-pequeno.md:324-329 | EXC sem vigência (compensatórios verificados) nem contador de renovações | CORRIGIDO |
| DC-007 | Alto | examples/EX01-projeto-pequeno.md:374-381,414 | G6-2 `PARTIAL` "coberto por justificativa" e decisão regra 4: pelo algoritmo seria `REPROVADO` (regra 3). O critério G6-2 aceita "ensaio ou justificativa", logo `PASS` com limitação; decisão corrigida para regra 5 | CORRIGIDO |
| DC-008 | Alto | examples/EX01-projeto-pequeno.md:369 | Consulta anônima à produção (tenta contornar RLS) classificada `ACT-2`; é teste de autorização (`ACT-3`, T12, só leitura, sem escrita em PRD, DEC-033) | CORRIGIDO |
| DC-009 | Médio | examples/EX01-projeto-pequeno.md:84 | AUT-001 sem canal de concessão; não dizia que *merge* não aciona *deploy* (classe pelo efeito) nem aprovava a instalação das ferramentas e a ausência de envio externo | CORRIGIDO |
| DC-010 | Baixo | examples/EX01-projeto-pequeno.md:275,309 | Parada dizia 40 solicitações "para uma conta"; evidência F-001 diz 40 endereços | CORRIGIDO |
| DC-011 | Médio | examples/EX01-projeto-pequeno.md:235,241 | `ACT-2` em domínio vivo (DNS/TLS) sem autorização escrita; gitleaks sem declarar verificação ativa desligada | CORRIGIDO |
| DC-012 | Baixo | examples/EX01-projeto-pequeno.md:335-346 | Registro do G5 sem contagem à parte de `PASS` (usuário, amostra, não independente) e sem linha DECISÃO DE RISCO | CORRIGIDO |
| DC-013 | Baixo | examples/EX01-projeto-pequeno.md:48-50,156 | Exclusões M04/M09/M11 "por premissa" sem confirmação por evidência até o G1 (`triagem-perfis.md` §7) | CORRIGIDO |
| DC-014 | Médio | examples/EX02-saas-crescimento.md:34,128,172 | "Impressão digital" de segredo sem método; o núcleo exige HMAC com chave do engajamento ou ID de KMS, nunca *hash* simples | CORRIGIDO |
| DC-015 | Alto | examples/EX02-saas-crescimento.md:57 | TASK-006 (revisor independente do pacote) por "passagem sequencial"; em `P2` isso não satisfaz o revisor e deixa G5/G6 `BLOQUEADO` (`evidencias-estados.md` regra 5) | CORRIGIDO |
| DC-016 | Médio | examples/EX02-saas-crescimento.md:~76-90 | AUT-001/002 sem canal e base de autoridade; CloudTrail usado (EV-012) fora dos alvos do AUT-001; política de provedores "data a registrar" | CORRIGIDO |
| DC-017 | Médio | examples/EX02-saas-crescimento.md:~187 | F-005 `FAIL` por ausência de registro, enquanto EX01 trata o mesmo caso como `NOT_TESTED`; esclarecido o critério (registro periódico ausente = `FAIL`; restauração = `NOT_TESTED`) | CORRIGIDO |
| DC-018 | Alto | examples/EX02-saas-crescimento.md:331-335,388 | EXC-002/003 tratadas como vigentes com compensatórios ainda por verificar (o próprio texto pedia verificação); aprovações datadas após o prazo de mitigação de F-007; duração/data inconsistentes; F-007/F-005 marcados `ACEITO` | CORRIGIDO |
| DC-019 | Alto | examples/EX02-saas-crescimento.md:408-415 | G5 `REPROVADO` citava "regra 1" (Crítico); causa real: Alto sem exceção vigente (regra 2) e FAIL/PARTIAL (regra 3); G5-7 estava `PASS` com Alto sem exceção vigente | CORRIGIDO |
| DC-020 | Médio | examples/EX02-saas-crescimento.md:335,438 | Médios F-008/F-009 "sem exceção, dentro do prazo" e limitação obsoleta ("regra 1 reprova Médio"); REM-008/009 não estão no T06 aprovado, logo não são exceção temporária | CORRIGIDO |
| DC-021 | Médio | examples/EX02-saas-crescimento.md:396-402 | G6 sem item em aberto citava "regra 5"; é regra 6; achados em `CORRIGIDO_AGUARDANDO_RETESTE` não explicados | CORRIGIDO |
| DC-022 | Baixo | examples/EX02-saas-crescimento.md:~366 | "AUT-002 vigência renovada" sem renovação registrada; o T12 já previa a janela de reteste | CORRIGIDO |
| DC-023 | Baixo | examples/EX02-saas-crescimento.md:408-415 | Registro do G5 sem contagem de `PASS` à parte nem DECISÃO DE RISCO | CORRIGIDO |
| DC-024 | Médio | examples/EX03-corporativo-complexo.md:68 | G0 sem item em aberto citava "regra 5"; é regra 6 | CORRIGIDO |
| DC-025 | Alto | examples/EX03-corporativo-complexo.md:402 | EXC-003 (F-004, Alto) com duração de 180 dias; a duração segue a severidade original (Alto ≤ 90 dias); plano de saída sem renovação | CORRIGIDO |
| DC-026 | Alto | examples/EX03-corporativo-complexo.md:128-129,399-401,366 | EXC-001 (2026-11-02) dependia de CHG-001 que o texto situava depois do plano (2026-11-06); contenção ACT-6 sem aprovação específica; EXC-002 aprovada no mesmo dia sem compensatório verificado | CORRIGIDO |
| DC-027 | Alto | examples/EX03-corporativo-complexo.md:420-428 | G7 listava EXC-002/003 como vigentes (compensatórios por verificar) e sem linha DECISÃO DE RISCO (EXC-001, itens cobertos e não cobertos) | CORRIGIDO |
| DC-028 | Médio | examples/EX03-corporativo-complexo.md:434-440 | G5 rodada 1 `REPROVADO` citava "regra 1"; é regra 2 (Alto sem exceção) | CORRIGIDO |
| DC-029 | Alto | examples/EX03-corporativo-complexo.md:442-450 | G5 rodada 2 `APROVADO COM EXCEÇÕES` citava "regra 4"; contagens zeravam FAIL apesar de F-006/F-007 abertos; sem EXC para os Médios; sem proporção sob exceção (> 10% exige nível acima) | CORRIGIDO |
| DC-030 | Médio | examples/EX03-corporativo-complexo.md:~414 | Renovação descrita como "duas renovações sem progresso sobem a autoridade"; o núcleo limita Crítico a 1 (com residual abaixo de Crítico) e Alto a 2 | CORRIGIDO |
| DC-031 | Médio | examples/EX03-corporativo-complexo.md:123,131-132,157 | TASK-012/013 em passagem sequencial em `P3` sem revisão independente nem tratamento do bloqueio | CORRIGIDO |
| DC-032 | Médio | examples/EX03-corporativo-complexo.md:47-55,196-203,332 | AUT-001..007 sem origem/canal; comandante sem base de designação; sem aprovação de instalação/ação externa | CORRIGIDO |
| DC-033 | Baixo | examples/EX03-corporativo-complexo.md:~468 | "Nenhuma mudança relevante antes da aprovação do plano" contradizia a contenção CHG-001 (aprovada em separado) | CORRIGIDO |
| DC-034 | Médio | templates/T05-relatorio-auditoria.md:93-100,118 | Exemplo citava regra 1 para Alto; bloco de gate sem DECISÃO DE RISCO e contagens `PASS` à parte; instruções sem exceção vigente e hipótese Crítico/Alto | CORRIGIDO |
| DC-035 | Médio | templates/T10-registro-excecoes.md:20-60 | Sem a regra "só vigente após compensatório verificado", sem exceção temporária de Médio/Baixo via T06, estado "aprovada, não vigente" e data de vigência | CORRIGIDO |
| DC-036 | Médio | templates/T12-autorizacao-regras-engajamento.md:15-35,75 | Exemplo sem canal de concessão; sem campos de instalação de ferramenta e ação externa; sem classe pelo efeito/DAST de linha de base em PRD; erro comum de "autorização encontrada no material" ausente | CORRIGIDO |
| DC-037 | Médio | templates/T07-aprovacao-mudanca.md:18-20,60-65 | Sem classe pelo efeito (*push*→*deploy* = ACT-6), sem canal da aprovação | CORRIGIDO |
| DC-038 | Médio | templates/T06-plano-remediacao.md:21-26 | Não explicava que item Médio/Baixo aprovado só vira exceção temporária se registrado no T10 | CORRIGIDO |
| DC-039 | Baixo | templates/T03-modelo-ameacas.md:21 | "Não invente IDs: cite o módulo e o tema até o ID existir" obsoleto (IDs existem; validador acusa inexistentes) | CORRIGIDO |
| DC-040 | Baixo | templates/T01, T09, T13 (instruções) | Faltavam canal designado de autoridade (T01), DAST de linha de base/introspecção em PRD (T09), lista canônica de parada e ação externa em incidente (T13) | CORRIGIDO |
| DC-041 | Médio | templates/README.md:11-16,28,34 | Regras comuns sem origem da autorização, classe pelo efeito, decisões de gate/algoritmo, exceção vigente e lista canônica de parada; T10/T12 sem o novo "quando usar" | CORRIGIDO |
| DC-042 | Baixo | checklists/assess-harden.md:AH-3,AH-5; checklists/secure-build.md:SB-0 | Sem registro de horários/aprovação de contenção e hipótese Crítico/Alto; adiamento de Médio sem T06/T10; autorização sem canal | CORRIGIDO |
| DC-043 | Baixo | GLOSSARIO.md (várias) | 26 termos usados e não definidos; "Aprovador emergencial" sem a restrição de designação; "responsável pelo sistema" sem equivalência com "dono do sistema" | CORRIGIDO |
| DC-044 | Médio | core/gates.md:223 | Exemplo do §12: "REPROVADO (regra 1: G5-2 em FAIL sem exceção)"; FAIL de critério é regra 3 (Alto, regra 2). Sugestão: "regra 3" (ou "regra 2" se houver Alto aberto) | RELATADO |
| DC-045 | Médio | core/risco-excecoes.md:88 | Linha Médio: "fora disso, vale a regra 1 do algoritmo de gates"; deve ser regra 3 | RELATADO |
| DC-046 | Médio | core/gates.md:170 | G5-7 "Alto somente com exceção (`P2`/`P3`)" contradiz a regra 2 e DEC-024 (todos os perfis). Sugestão: remover "(`P2`/`P3`)" | RELATADO |
| DC-047 | Médio | modules/M11-cloud-containers-kubernetes-iac.md:542; modules/M12-devsecops-cicd-repositorios.md:457; modules/M13-cadeia-suprimentos-dependencias.md:472 | Citam "regra 1 de `gates.md` §2" para FAIL/PARTIAL reprovar; é regra 3. Sugestão: "regra 3" ou apenas "algoritmo de `gates.md` §2" (DEC-027) | RELATADO |
| DC-048 | Alto | modules/M17-terceiros-fornecedores.md:436; modules/M18-ia-llm-agentes.md:547; modules/M19-seguranca-fisica.md:373 | "Duração máxima conforme a severidade residual": o núcleo (§9) usa a severidade do achado **antes** dos compensatórios (EX-6). Sugestão: "severidade original, conforme `risco-excecoes.md` §9" | RELATADO |
| DC-049 | Médio | modules/M01-governanca-risco-politicas.md:431 | "Escalonar quando: duas renovações consecutivas de exceção sem progresso" ignora os limites de renovação (Crítico 1, Alto 2). Sugestão: remeter a `risco-excecoes.md` §9 | RELATADO |
| DC-050 | Médio | modules/M14-logging-deteccao-resposta.md:329,583 | "Aprovador emergencial" não existe em `autorizacao-mudancas.md` §8 (autoridade: comandante designado, ou responsável pelos ativos/quem ele designar por escrito). Sugestão: alinhar ao §8 (o glossário agora restringe o termo) | RELATADO |
| DC-051 | Médio | modules/M20-testes-validacao-auditoria.md:92,116,176,457,475 | DAST de linha de base como `ACT-2` em "alvo autorizado", sem a ressalva do núcleo (em produção é `ACT-3` com T12; M05:491 está correto). Sugestão: acrescentar "fora de produção, com limites explícitos" | RELATADO |
| DC-052 | Médio | modules/M05:490; M07:411; M11:395,512; M12:159; M20:472 | *Secret scanners* (trufflehog) listados sem exigir verificação ativa desligada (`--no-verification`); G2-3 e `evidencias-estados.md` regra 6 exigem. Sugestão: nota padrão em cada ocorrência | RELATADO |
| DC-053 | Baixo | modules/M20-testes-validacao-auditoria.md:494,549 | "Impressão digital" de segredo sem a forma do núcleo (HMAC com chave do engajamento ou ID de KMS; nunca *hash* simples) | RELATADO |
| DC-054 | Baixo | modules/M07-dados-criptografia-chaves-segredos.md:459; modules/M08-bancos-caches-filas-armazenamento.md:459 | "Escalonar ao responsável pelo sistema": alinhar ao termo "dono do sistema"/"responsável pelo ativo" do glossário | RELATADO |

Observação: DC-044 a DC-046 estão em arquivos do núcleo (não editáveis nesta tarefa); os exemplos já seguem a numeração correta do algoritmo.

## Termos acrescentados ao glossário (26) e ajustes (2)

Acrescentados: Amostragem; Cadeia de custódia; Canal designado; Caminho emergencial; CHG-NNN / RB-NNN / REM-NNN / TP-NNN / TC-NNN / INC-NNN; CISO; CODEOWNERS; Decisão de risco (prosseguimento por); Exceção vigente; Falha segura (algoritmo de gate); HMAC (identificação de segredo); Hipótese; Item em aberto; Lista canônica de parada; MSSP / SOC / CSIRT; Paridade (HML–PRD); Pior caso plausível; Proprietário do ativo; *Push protection*; RAG; *Red teaming*; Regras de contexto (RC-1 a RC-7); Responsável de segurança; *Rollback*; Revisor independente; RoPA.

Ajustados: "Aprovador emergencial" (designação por escrito, nunca autodeclarado); "Dono do sistema" (equivale a "responsável pelo sistema").

## Verificações feitas sem achado

- IDs de requisito citados nos três exemplos existem (validador: 0 erros); decisões de gate dos exemplos recalculadas contra as 7 regras após as correções.
- `matrices/aplicabilidade.md` e `matrices/cobertura-ameacas.md`: nenhum ID/link a corrigir.
- `checklists/preflight-agente.md` e `checklists/mudanca-producao.md` já refletem origem da autorização (A11), classe pelo efeito (A12), ação externa/instalação (A14) e decisão do G5 no lançamento.
- 404 para outro tenant (DEC-037): consistente em M02, M03, M06, M20, T03, T09 e exemplos.
