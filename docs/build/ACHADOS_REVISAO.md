# Achados de revisão e decisões de integração

Consolida os achados sobre o próprio pacote — de revisores independentes e de agentes que, ao usar o núcleo, encontraram problemas — e a decisão do agente principal para cada um. Arquivos brutos dos revisores: `build/reviews/REV-*.md`.

Decisões: `CORRIGIDO` (com local), `ACEITO COMO LIMITAÇÃO` (declarado no relatório de qualidade), `REJEITADO` (com justificativa), `PENDENTE` (não resolvido nesta versão).

## 1. Inconsistências apontadas pelo agente de templates (TASK-022)

| ID | Achado | Decisão |
|---|---|---|
| TPL-1 | ACT-2 em `P3` exigia T12 formal em `autorizacao-mudancas.md`, mas o contrato dizia só "autorização registrada" | CORRIGIDO: contrato (3.3) e `SKILL.md` §4 indicam T12 formal em `P3` |
| TPL-2 | Dúvida se `protocolo-respostas.md` integra o pacote | REJEITADO: o arquivo existe e está na lista do validador |
| TPL-3 | Regra "aprovador ≠ implementador" ausente da linha ACT-6 do contrato | CORRIGIDO: contrato 3.3 |
| TPL-4 | Campos mínimos de cadeia de custódia não definidos no core | CORRIGIDO: `evidencias-estados.md` §7 (item, hash, custodiante, transferências, finalidade) |
| TPL-5 | Severidade Informativo sem faixa de pontuação | CORRIGIDO: `risco-excecoes.md` §2 (não pontuado, `N/A`) |
| TPL-6 | Redundância entre prazo de aceite de Crítico em `P1` e duração máxima de exceção | ACEITO: coerentes; mantidos |
| TPL-7 | Templates citam "módulo + tema" em vez de IDs de requisito | ACEITO nesta versão: exemplos dos templates são genéricos; IDs reais aparecem nos exemplos aplicados |
| TPL-8 | IDs locais `A-`, `FD-`, `ID-`, `TH-`, `AB-`, `REM-`, `TC-` não canônicos | CORRIGIDO: registrados no contrato 3.8 (DEC-020) |

## 2. Ambiguidades encontradas pelos autores dos exemplos (TASK-024, TASK-025)

| ID | Achado | Decisão |
|---|---|---|
| EX-1 | Regra 1 do algoritmo de gate reprovava por qualquer `FAIL` obrigatório, inclusive Médio dentro do prazo, em conflito com "Médio não bloqueia sozinho" | CORRIGIDO: achados Médio/Baixo no plano aprovado (T06), com dono e prazo no SLA, valem como exceção temporária registrada no T10 (`gates.md` §2 regra 4; `risco-excecoes.md` §4 e §9) |
| EX-2 | Prazos de Crítico/Alto não consideravam o ciclo de aprovação do modo AH | CORRIGIDO: `modo-assess-harden.md` §6 passo 4 (pedido de aprovação imediato, registro de horários, caminho emergencial se houver exploração ativa) |
| EX-3 | Exceções com controles compensatórios ainda não implantados | CORRIGIDO: exceção só é vigente após verificação dos compensatórios (`risco-excecoes.md` §9) |
| EX-4 | Reteste comportamental em produção limitado a `E2` sem T12 | CORRIGIDO: `E3` em HML vale para PRD com evidência `E2` de paridade de artefato e configuração (`evidencias-estados.md` §4) |
| EX-5 | Não estava claro se G0/G1 avaliam existência ou efetividade dos requisitos de domínio | CORRIGIDO: em G0/G1 avalia-se a incorporação ao escopo/desenho/plano; efetividade nos gates seguintes (`gates.md` §1) |
| EX-6 | Duração máxima de exceção quando o compensatório reduz a severidade | CORRIGIDO: vale a severidade original (`risco-excecoes.md` §9) |
| EX-7 | Registro de gate sem campo para "prosseguimento por decisão de risco" | CORRIGIDO: linha `DECISÃO DE RISCO` no bloco de `gates.md` §12 |

## 3. Lacunas de cobertura de ameaças (TASK-026)

Fonte: [matrices/cobertura-ameacas.md](https://github.com/JustAVibeCodingAddict/Fortress/blob/9446340/skills/fortress/matrices/cobertura-ameacas.md). Todas as lacunas abaixo são **declaradas no relatório de qualidade**; nenhuma foi tratada como falha estrutural.

| ID | Lacuna | Decisão |
|---|---|---|
| COV-1 | Reconhecimento e desenvolvimento de recursos do adversário só têm cobertura indireta | ACEITO COMO LIMITAÇÃO: fora do controle do defensor; mitigado por superfície externa (M10) e inteligência de ameaças (M14) |
| COV-2 | Em `P1` não há controle de *egress* nem segmentação leste-oeste obrigatórios; DLP só condicional | ACEITO COMO LIMITAÇÃO (proporcionalidade `P1`); candidato a revisão na 1.1 |
| COV-3 | Desativação de EDR (*Defense Impairment*) coberta parcialmente; alerta dedicado só `P2`/`P3` | ACEITO COMO LIMITAÇÃO; candidato a 1.1 |
| COV-4 | *Insider* malicioso em `P1` com controles majoritariamente `P2`/`P3` | ACEITO COMO LIMITAÇÃO (equipes de 1–10 pessoas); controles fundamentais de M03/M04 valem para `P1` |
| COV-5 | Sem requisito de não repúdio com valor probatório (assinatura/carimbo de tempo de *logs*) | PENDENTE: candidato a recomendação condicional em M14 na 1.1 |
| COV-6 | Integridade de dados e mensagens só `P2`/`P3` | ACEITO COMO LIMITAÇÃO |
| COV-7 | Envenenamento de dados/modelo/memória e cascata entre agentes com cobertura `P2`/`P3` ou condicional | ACEITO COMO LIMITAÇÃO; candidato a 1.1 |
| COV-8 | LINDDUN: *detectability* e *non-repudiation* sem requisito dedicado | PENDENTE: candidato a M16 na 1.1 |
| COV-9 | Falha de fornecedor e DoS majoritariamente `P2`/`P3` | ACEITO COMO LIMITAÇÃO (proporcionalidade) |
| COV-10 | Identidade/atestação de agentes de IA sem requisito explícito próprio | PENDENTE: candidato a M18 na 1.1 |
| COV-11 | Ameaça "colher agora, decifrar depois" (pós-quântico) só condicional | ACEITO COMO LIMITAÇÃO: preparação pós-quântica condicionada a dados de longa vida (M07) |

## 4. Revisão defensiva independente (TASK-027 a TASK-029)

Arquivos brutos: [REV-A](reviews/REV-A.md) (núcleo, orquestração, templates, checklists), [REV-B](reviews/REV-B.md) (M01–M10), [REV-C](reviews/REV-C.md) (M11–M20). Atenção: o prefixo `RB-` dos achados do REV-B coincide com o prefixo canônico de plano de *rollback*; aqui ele designa achados de revisão (limitação registrada para revisões futuras).

### 4.1 REV-A — 51 achados (Alto 9, Médio 23, Baixo 16, Informativo 3); corrigidos pelo agente principal

| Achados | Decisão | Onde |
|---|---|---|
| RA-001, RA-002, RA-010, RA-049 (algoritmo de gate, hipóteses, Alto em `P1`, itens sob exceção) | CORRIGIDO | `core/gates.md` §2 (algoritmo com falha segura e casos de teste), `core/risco-excecoes.md` §4, §5, §9; `SKILL.md`; `core/protocolo-respostas.md`; `core/modo-secure-build.md`; checklist SB; DEC-024 |
| RA-003 (lista de parada estreita) | CORRIGIDO | Lista canônica em `core/protocolo-respostas.md` §5; SB §11 remete a ela |
| RA-004 (origem da autorização) | CORRIGIDO | `core/autorizacao-mudancas.md` §5 passo 0; `AGENT_ORCHESTRATION.md` §10; *preflight* A11; T12; `SKILL.md` R13; DEC-025 |
| RA-005, RA-011 (caminho emergencial, PRH-12) | CORRIGIDO | `core/autorizacao-mudancas.md` §4 e §8; T13 |
| RA-006 (classe pelo efeito) | CORRIGIDO | `core/autorizacao-mudancas.md` princípio 7; `SKILL.md` §4; SB regra 9; *preflight* A12; triagem; contrato 3.3 |
| RA-007 (revisão humana de código de IA) | CORRIGIDO | G2-1; M12 alinhado pela remediação; DEC-026 |
| RA-008 (*secret scanner* com verificação ativa) | CORRIGIDO | G2-3; `core/evidencias-estados.md` regra 6; M12 |
| RA-009 (ação externa) | CORRIGIDO | `core/autorizacao-mudancas.md` princípio 8; `SKILL.md` R7; lista de parada; *preflight* A14; DEC-023 |
| RA-012, RA-013, RA-042 (terceiros, papéis, termos) | CORRIGIDO | `core/autorizacao-mudancas.md` §2 e §5; *preflight* A1; 18 termos novos no glossário |
| RA-014, RA-033 (exemplo de triagem, mínimos do esforço Pontual) | CORRIGIDO | `core/triagem-perfis.md` §6–§8; `templates/README.md` |
| RA-015, RA-023, RA-024, RA-037 (quem decide gates, independência, conferência de evidência, papéis) | CORRIGIDO | `core/gates.md` §1; `core/evidencias-estados.md` regra 5; `AGENT_ORCHESTRATION.md` §3, §7, §10, §13, §15 |
| RA-016, RA-017, RA-025–RA-029 (renovações, amostragem, evidência do usuário, impressão digital, retenção, invalidação, falta de ferramenta) | CORRIGIDO | `core/risco-excecoes.md` §9; `core/evidencias-estados.md` §4, §6, §7, §9; T10; T11; T05 |
| RA-018, RA-019, RA-022, RA-038, RA-050 (DAST de linha de base, instalação, parada/retomada, dados reais, conteúdo com instruções) | CORRIGIDO | `core/autorizacao-mudancas.md` §1, §2, §9, §10; T12 |
| RA-020, RA-030, RA-031, RA-039, RA-040, RA-041, RA-044, RA-047 (precedência, regras sempre ativas, integridade, instalação, essenciais no SKILL, linguagem, descrição) | CORRIGIDO | `SKILL.md` R13, §2, §11, §12; `README.md` §2, §6, §7; `MANIFEST.sha256` |
| RA-021, RA-034, RA-035, RA-036, RA-043, RA-045, RA-051 (G5 no T07, T03, exemplos, checklists) | CORRIGIDO | T07; G6-1; T03; `core/gates.md` §12; `core/protocolo-respostas.md` §11; checklists |
| RA-032 (contrato resumido mais fraco) | CORRIGIDO | `core/padrao-modulos.md` 3.3 |
| RA-046 (arquivos ausentes durante a revisão) | CORRIGIDO | Todos criados; validação final sem links quebrados |
| RA-048 (histórico de alterações) | PARCIAL | Histórico acrescentado a todos os arquivos de `core/` e ao `AGENT_ORCHESTRATION.md`; templates versionados via CHANGELOG |

Reteste por revisor diferente do autor das correções: **não realizado** nesta versão (ver relatório de qualidade).

### 4.2 REV-C — 84 achados (Alto 3, Médio 29, Baixo 44, Informativo 8); corrigidos por subagentes de remediação (TASK-031 a TASK-035)

| Módulos | Resultado da remediação |
|---|---|
| M11, M12 | Todos corrigidos (inclui RC-001 auditoria do Kubernetes em `Metadata` para segredos e *tokens*, RC-002 kube-bench, RC-003/RC-004 fatos de IMDS e *anonymous auth*); RC-035 resolvido no M13 (novo SCM-019); RC-073 resolvido no M20 |
| M13, M14 | Todos corrigidos (inclui RC-027 retenção de SBOM sob o CRA: ≥ 10 anos ou período de suporte, a confirmar com jurídico; novo requisito SCM-019) |
| M15, M16 | Todos corrigidos (inclui RC-044 caos em produção só planejado pelo agente; RC-049 perfilamento publicitário de menores tratado como vedado) |
| M17, M18 | Todos corrigidos, exceto RC-059 PARCIAL (classes de fornecedor não renomeadas, por estarem em dezenas de requisitos; classe e severidade agora distinguidas) |
| M19, M20 | Todos corrigidos (inclui RC-075: exemplo não oferece mais reconhecimento de ativo de concorrente como "alternativa segura") |

Transversais aplicados em todos os módulos M11–M20: autoridade, prazos e duração de exceções por referência ao core (DEC-027); regras de gate e agregação por referência a `core/gates.md`; classes de ação pelo efeito (DEC-028); exemplos com conferência de autoridade (DEC-029).

### 4.3 REV-B — 89 achados (Alto 4, Médio 40, Baixo 36, Informativo 9); corrigidos por subagentes de remediação (TASK-036 a TASK-040)

| Módulos | Resultado da remediação |
|---|---|
| M01, M02 | Todos corrigidos; RB-028 (lado M02) concluído após o ajuste de IAM-014/API-005 (DEC-037) |
| M03, M04 | Todos corrigidos; o M04 (veredito "requer revisão substancial") foi revisto: PAM-014 verifica por introspecção de permissões (nunca escrita em produção, DEC-033), PAM-006 *break-glass* com FIDO2/CBA e teste como cerimônia humana (DEC-032), PAM-016 dono da impersonação, MFA de administradores por referência a IAM-004 |
| M05, M06 | Todos corrigidos; HSTS citado como NET-022; 404 para outro tenant (DEC-037) |
| M07, M08 | Todos corrigidos (lista de algoritmos com ML-KEM/ML-DSA/SLH-DSA/AES-XTS e RSA-2048 na transição, DEC-034; exemplo sem teste entre tenants sem T12; prazos e durações pelo core) |
| M09, M10 | Todos corrigidos, exceto RB-080 PARCIAL (limiares de SYS-003 interpretados, pois a sugestão do revisor era contraditória); novo NET-022 (HSTS obrigatório, DEC-036) |

Pendência registrada: o prefixo `RB-` dos achados de revisão colide com o de plano de *rollback*; revisões futuras devem usar outro prefixo.

### 4.4 Estado após a remediação

- Todos os 20 módulos validam com 0 erros e 0 avisos; 523 requisitos (novos: SCM-019 e NET-022).
- Achados Alto das três revisões: 16; todos corrigidos.
- **Não houve reteste independente das correções** (recomendação de REV-A); a revisão de documentação e consistência (TASK-030) cobre só consistência, não a correção técnica das remediações.

## 5. Revisão de documentação e consistência (TASK-030, REV-D)

54 itens (Alto 10, Médio 30, Baixo 14): 43 corrigidos pelo próprio revisor em exemplos, templates, glossário (26 termos novos) e checklists de processo; 11 relatados em arquivos fora do escopo dele e corrigidos pelo agente principal:

| Itens | Correção |
|---|---|
| DC-048 | Duração de exceção pela severidade **original** em M17, M18 e M19 |
| DC-044–DC-047 | Numeração das regras do algoritmo de gate em `core/gates.md` (exemplo do §12 e G5-7, com Alto em todos os perfis), `core/risco-excecoes.md` e M11–M13 |
| DC-049 | Limites de renovação no escalonamento do M01 |
| DC-050 | M14 usa a designação de autoridade do caminho emergencial do core, sem "aprovador emergencial" genérico |
| DC-051 | M20: DAST de linha de base é `ACT-2` só fora de produção; em produção, `ACT-3` com T12 |
| DC-052 | M05, M07, M11, M12: *secret scanners* com verificação ativa desligada; M11 também passou a classificar a execução local como `ACT-2` |
| DC-053 | M20: segredos identificados por ID de KMS ou HMAC, nunca *hash* simples |
| DC-054 | "Responsável pelo sistema" registrado no glossário como sinônimo de "dono do sistema" |

Após as correções: validação completa com 0 erros e 0 avisos.

## 6. Mudança de escopo: segurança técnica apenas (DEC-038, 2026-12-12)

Decisão do usuário: a skill não trata de questões jurídicas nem de conformidade legal. Executada por quatro agentes de edição (módulos M01/M16; M04, M14, M15, M17–M20; M02, M03, M05–M13; exemplos, templates, referências, glossário e matrizes), mais o agente principal no núcleo.

- **Requisitos removidos (inteiramente jurídicos):** M01 GOV-009; M16 PRV-002, -004, -006, -007, -009, -014, -015, -C02, -C05; M13 SCM C07 (CRA); M17 TPR C01 (DORA). Os demais requisitos jurídicos foram reescritos como controles técnicos equivalentes (ex.: M16 PRV-004, localizar/exportar/excluir tecnicamente com propagação a *cache*, índices e *backups*).
- **Renumeração** para eliminar buracos, com troca em duas fases em todo o pacote: GOV-010…016 → 009…015; PRV-003…021 → 002…014 (e condicionais C03, C04, C06 → C02, C03, C04); TPR-C02…C05 → C01…C04.
- **Referências:** 14 entradas legais retiradas do registro (IDs não reaproveitados).
- **Papel** "Privacy & Compliance" renomeado para "Data Protection & Governance".
- Os arquivos `build/reviews/REV-*.md` e as seções anteriores deste documento citam os IDs da época e **não foram atualizados** (registro histórico).
- Verificação: validador com 0 erros e 0 avisos (511 requisitos); varredura de termos jurídicos sem ocorrências fora das frases "fora do escopo da skill". Sem revisão independente desta mudança.

