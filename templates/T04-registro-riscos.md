# T04 — Registro de Riscos

| Campo | Valor |
|---|---|
| ID | T04 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Registrar riscos com pontuação reproduzível, dono, tratamento, prazo, ciclo de vida, risco residual e vínculo a exceções |
| Quando usar | Inicial no `G1`; atualizado em cada gate, achado, tratamento e revisão (`G5`, `G7`) |
| Quem preenche | Agente (papéis Threat Modeling / Privacy & Compliance) propõe; dono do risco confirma |
| Quem aprova | Dono do sistema; aceite de risco pela autoridade da [tabela de risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco) (decisão humana) |
| Relacionados | [risco-excecoes.md](../core/risco-excecoes.md), [T03](T03-modelo-ameacas.md), [T05](T05-relatorio-auditoria.md), [T06](T06-plano-remediacao.md), [T10](T10-registro-excecoes.md), [M01](../modules/M01-governanca-risco-politicas.md) |

## Instruções de preenchimento

1. Severidade = impacto (1–4) × probabilidade (1–4); 12–16 Crítico, 6–9 Alto, 3–4 Médio, 1–2 Baixo. Aplique as regras RC-1 a RC-7 ([seção 3](../core/risco-excecoes.md#3-regras-de-contexto-e-insumos-externos)) em ordem e registre quais.
2. CVSS, EPSS e KEV são insumos; registre-os, não os use no lugar da pontuação.
3. O agente calcula e recomenda; aceitar risco é decisão de pessoa com autoridade (nunca do agente).
4. Nada de segredos nem dados pessoais reais; referencie evidências por `EV-`.
5. Prazo conta da confirmação, pelo [SLA](../core/risco-excecoes.md#6-prazos-padrão-de-tratamento); prazo maior exige aceite registrado.
6. Risco residual zero não existe; nunca registre "sem risco".
7. Recomendação `CONDICIONAL` não adotada com gatilho presente: registre decisão e justificativa na coluna de tratamento.

## 1. Registro

| ID | Título | Origem (`F-`/`TH-`) | Ativo | Impacto | Prob. | RC aplicadas | Pontuação | Severidade | Confiança |
|---|---|---|---|---|---|---|---|---|---|
| R-<NNN> | <...> | <F-NNN> | <A-NNN> | <1–4> | <1–4> | <RC-n> | <I×P> | <...> | <Alta/Média/Baixa> |

| ID | Dono | Tratamento | Plano (`CHG-`/T06) | Prazo (SLA) | Status | Residual (I×P, severidade) | Próxima revisão | `EXC-` |
|---|---|---|---|---|---|---|---|---|
| R-<NNN> | <papel> | <mitigar/evitar/transferir/aceitar> | <...> | <contenção / definitiva> | <NOVO/TRIADO/CONFIRMADO/EM_TRATAMENTO/CORRIGIDO_AGUARDANDO_RETESTE/VERIFICADO/MITIGADO/ACEITO/TRANSFERIDO/FALSO_POSITIVO/DUPLICADO/REABERTO> | <...> | <data> | <EXC-NNN/—> |

## 2. Aceite de risco

| Risco | Severidade residual | Autoridade exigida (perfil) | Aprovador (nome/papel) | Data | Revisão até |
|---|---|---|---|---|---|
| R-<NNN> | <...> | <da tabela> | <...> | <...> | <...> |

Em `P1` com uma única pessoa: registrar "aceite sem segregação de funções" como limitação.

## 3. Resumo

| Severidade | Abertos | Em tratamento | Aceitos (EXC-) | Vencidos |
|---|---|---|---|---|
| Crítico / Alto / Médio / Baixo | <n> | <n> | <n> | <n> |

## Exemplo mínimo preenchido

| ID | Título | Origem | Ativo | I | P | RC | Pont. | Sev. | Conf. |
|---|---|---|---|---|---|---|---|---|---|
| R-001 | Leitura de pedidos de outro tenant em `api.example.com` | F-001 | A-001 | 3 | 3 | RC-7 (impacto 3, sem escala comprovada) | 9 | Alto | Alta (EV-002, E3) |

| ID | Dono | Tratamento | Plano | Prazo | Status | Residual | Revisão | EXC |
|---|---|---|---|---|---|---|---|---|
| R-001 | Líder técnico | Mitigar | T06 item REM-001 / CHG-001 | Definitiva ≤ 30 dias | EM_TRATAMENTO | 3 × 1 = 3, Médio (após reteste, a confirmar) | 2027-01-15 | — |

## Erros comuns

- Usar o CVSS como severidade final e esquecer exposição e criticidade.
- Não registrar as regras RC aplicadas, tornando a pontuação irreproduzível.
- Marcar `VERIFICADO` sem reteste com `EV-`.
- Aceitar risco sem aprovador de autoridade adequada ou sem data de revisão.
- Declarar risco residual "zero" ou deixar de repontuar após tratamento.
- Tratar `ACEITO` como "resolvido": o requisito continua `FAIL` e referencia o `EXC-`.
