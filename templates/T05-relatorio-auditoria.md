# T05 — Relatório de Auditoria / Avaliação

| Campo | Valor |
|---|---|
| ID | T05 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Relatar achados, estados por módulo, controles verificados, cobertura, decisões de gate, riscos residuais e próximos passos |
| Quando usar | Modo `AH` (entrega da avaliação, `G5`, `G7`) e fechamento de qualquer avaliação de Projeto/Programa |
| Quem preenche | Agente (papel Security Testing & Verification) com os demais papéis |
| Quem aprova | Dono do sistema / liderança de segurança (decisões de gate são humanas); revisor independente em `P2`/`P3` |
| Relacionados | [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md#12-registro-de-decisão-de-gate), [T04](T04-registro-riscos.md), [T06](T06-plano-remediacao.md), [T11](T11-relatorio-evidencias.md), [M20](../modules/M20-testes-validacao-auditoria.md) |

## Instruções de preenchimento

1. Redija sumário sem promessas absolutas ("seguro", "sem vulnerabilidades"); diga o que foi visto e o que não foi.
2. Nunca `PASS` sem evidência na força exigida; `NOT_TESTED` e `BLOCKED` aparecem no relatório com motivo.
3. Evidência redigida: nenhum segredo (use tipo, local e, se necessário, ID do KMS ou HMAC com chave do engajamento — nunca *hash* simples de senha/PIN) nem dado pessoal real.
4. Achado de confiança Baixa é hipótese, com severidade marcada "potencial".
5. Cada achado traz a classe de ação necessária para corrigi-lo; correção em produção segue [T07](T07-aprovacao-mudanca.md).
6. Exceção não muda estado: `FAIL` sob exceção continua `FAIL` com `EXC-`; só exceção **vigente** (compensatórios verificados) conta na decisão do gate.
7. Hipótese (confiança Baixa) de severidade potencial Crítico ou Alto deixa o gate `BLOQUEADO` até ser verificada.

## 1. Sumário executivo

<Resultado em 5–8 linhas: escopo, contagem de achados por severidade, decisão de gate recomendada, principais limitações. Sem garantias absolutas.>

## 2. Cobertura e limitações

| Item | Registro |
|---|---|
| Escopo analisado / não analisado | <...> / <...> |
| Classe de ação mais alta e `AUT-` | <ACT-n / AUT-NNN> |
| Ferramentas e versões | <ou "nenhuma ferramenta executada"> |
| Janela temporal (UTC) | <...> |
| Premissas | <...> |
| Limitações conhecidas | <ex.: amostra de 5 de 40 endpoints> |

## 3. Metodologia

| Atividade | Classe (ACT) | Ferramenta/versão | Ambiente | Log de ações (`EV-`) |
|---|---|---|---|---|
| <...> | <ACT-n> | <...> | <HML/PRD> | <EV-NNN> |

## 4. Achados (por severidade, do mais grave ao menos grave)

Formato padrão de cada achado:

| Campo | Conteúdo |
|---|---|
| ID / título | F-<NNN> — <título> |
| Severidade / confiança / estado | <Crítico..Informativo> / <Alta/Média/Baixa> / <ciclo de vida> |
| Ativo | <A-NNN> |
| Evidência (redigida) | <EV-NNN, força E1–E3> |
| Requisito | <módulo/ID> |
| Impacto | <...> |
| Recomendação | <...> |
| Classe de ação para corrigir | <ACT-4/5/6> |

## 5. Estados por módulo e controles verificados

| Módulo | PASS | FAIL | PARTIAL | NOT_TESTED | BLOCKED | NOT_APPLICABLE |
|---|---|---|---|---|---|---|
| <Mxx> | <n> | <n> | <n> | <n> | <n> | <n> |

| Controle verificado (PASS) | Requisito | Evidência (`EV-`, força) |
|---|---|---|
| <...> | <...> | <EV-NNN, E2/E3> |

## 6. Decisões de gate

```text
GATE: <Gn — nome>      DATA: <...>      ESCOPO: <...>
PERFIL: <Pn>      MODO: <SB/AH>      DECISOR: <nome/papel>      PREPARADO POR: <agente/papel>
CRITÉRIOS DE PROCESSO: <Gn-k estado | ...>
REQUISITOS DE DOMÍNIO: <n PASS | n FAIL | n PARTIAL | n NOT_TESTED | n BLOCKED | n NOT_APPLICABLE>
ACHADOS ABERTOS: Crítico <n> | Alto <n> | Médio <n> | Baixo <n>
EXCEÇÕES VIGENTES: <EXC-NNN | nenhuma>
PASS CONTADOS À PARTE: <por amostragem n | com evidência fornecida pelo usuário n | com revisão não independente n>
DECISÃO RECOMENDADA: <APROVADO / APROVADO COM EXCEÇÕES / REPROVADO / BLOQUEADO> (regra <n> do algoritmo de gates.md seção 2)
DECISÃO DE RISCO: <nenhuma | se a organização prosseguir apesar de REPROVADO: EXC-NNN, aprovador, itens cobertos e itens NÃO cobertos>
PARA DESBLOQUEAR: <...>
LIMITAÇÕES: <...>
```

## 7. Riscos residuais, exceções e próximos passos

| Item | Registro |
|---|---|
| Riscos residuais Médio ou superior | <R-NNN ...> |
| Exceções vigentes | <EXC-NNN, expiração> |
| `NOT_TESTED`/`BLOCKED` relevantes | <...> |
| Próximos passos | <plano T06, reteste, reavaliação> |

## 8. Declaração

Este relatório não é certificação nem garantia de segurança. Reflete as evidências disponíveis no escopo, na janela e com as limitações declaradas. Ausência de achados não prova ausência de vulnerabilidades.

## Exemplo mínimo preenchido

- Sumário: avaliação AH do `api.example.com` (HML), P2, ACT-3 sob AUT-001. 1 Alto, 2 Médios; gate G5 recomendado `REPROVADO` (regra 2: Alto sem exceção vigente).
- F-001 — Acesso a pedido de outro tenant. Alto, confiança Alta, `CONFIRMADO`. Ativo A-001. Evidência EV-002 (E3, dados redigidos). Requisito: autorização por objeto (M06). Recomendação: validar tenant no servidor. Corrigir com ACT-4, depois ACT-5 e ACT-6.
- Cobertura: 12 de 40 endpoints; os demais `NOT_TESTED`.

## Erros comuns

- Sumário que afirma "o sistema está seguro" ou omite limitações.
- `PASS` apoiado em "ferramenta sem achados" sem prova de cobertura.
- Evidência com dados pessoais ou segredos em claro.
- Esconder `NOT_TESTED`/`BLOCKED` ou tratar exceção como mudança de estado.
- Achado sem classe de ação, dono ou requisito.
- Decisão de gate escrita como "aprovado" quando há Crítico aberto.
