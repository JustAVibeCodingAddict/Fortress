# T03 — Modelo de Ameaças

| Campo | Valor |
|---|---|
| ID | T03 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Registrar escopo, DFD, fronteiras, atores, ameaças priorizadas e a mitigação mapeada a módulos e requisitos |
| Quando usar | Gate `G1` (`SB` antes de construir; `AH` antes de priorizar); atualizar no `G2` quando a mudança altera fronteiras, fluxos ou dados |
| Quem preenche | Agente (papel Threat Modeling) com o arquiteto |
| Quem aprova | Arquiteto/líder técnico; revisão independente em `P2`/`P3` (revisor diferente do autor) |
| Relacionados | [T02](T02-inventario-ativos.md), [T04](T04-registro-riscos.md), [risco-excecoes.md](../core/risco-excecoes.md#2-método-de-pontuação), [M02](../modules/M02-modelagem-ameacas-arquitetura.md), [M18](../modules/M18-ia-llm-agentes.md) |

## Instruções de preenchimento

1. Descreva cenários por intenção e sinal esperado; sem *payloads* armados, segredos ou dados pessoais reais.
2. Cada ameaça aponta ativo do [T02](T02-inventario-ativos.md) e mitigação por módulo/requisito; cite o ID real do requisito do módulo (os IDs existem nos módulos e na [matriz de rastreabilidade](../matrices/rastreabilidade.md)); não invente IDs.
3. Severidade = impacto (1–4) × probabilidade (1–4) com as regras RC aplicadas (ver [T04](T04-registro-riscos.md)).
4. Estado de cada mitigação: estados canônicos. Em `SB`, antes da construção, mitigação planejada é `NOT_TESTED` (planejada), nunca `PASS`. Em `AH`, mitigação inexistente é lacuna conhecida: `FAIL` com achado `F-`.
5. Toda ameaça Alto/Crítico tem mitigação ou risco registrado (`R-`).
6. Incluir insiders, fornecedores e agentes de IA como atores.

## 1. Escopo e premissas

| Campo | Valor |
|---|---|
| Sistema/versão | <...> |
| Dentro do escopo | <A-NNN...> |
| Fora do escopo | <...> |
| Perfil | <P1/P2/P3> |
| Premissas | <...> |

## 2. Diagrama de fluxo de dados

```mermaid
flowchart LR
  U[Usuário] -->|HTTPS| W[Web app]
  W -->|API| A[API]
  A -->|SQL| D[(Banco)]
  subgraph Fronteira_1[Zona de confiança: backend]
    A
    D
  end
```

## 3. Fronteiras, atores e pontos de entrada

| Item | Descrição |
|---|---|
| Fronteiras de confiança | <FT-1: internet/app; FT-2: app/dados; FT-3: app/terceiro> |
| Atores | <usuário legítimo, usuário malicioso, insider, administrador, fornecedor/MSP, agente de IA, automação CI> |
| Pontos de entrada | <endpoints, filas, uploads, webhooks, consoles, pipelines, prompts> |

## 4. Ameaças

| ID | Categoria (STRIDE/ATT&CK) | Cenário | Ativo | Impacto | Prob. | Severidade | Mitigação (módulo/requisito) | Estado | Risco residual |
|---|---|---|---|---|---|---|---|---|---|
| TH-<NNN> | <ex.: Elevation of Privilege> | <quem, como, o quê> | <A-NNN> | <1–4> | <1–4> | <...> | <Mxx: tema / ID> | <estado> | <R-NNN / severidade> |

## 5. Casos de abuso

| ID | Ator | Abuso da funcionalidade | Sinal de detecção esperado | Ameaça |
|---|---|---|---|---|
| AB-<NNN> | <...> | <intenção, sem passo a passo armado> | <log/alerta> | <TH-NNN> |

## 6. Revisão independente e gatilhos de atualização

| Campo | Valor |
|---|---|
| Autor / Revisor (diferente) | <papel> / <papel> — data: <...> |
| Resultado da revisão | <aprovado / ajustes: ...> |
| Gatilhos de atualização | Nova integração; mudança de exposição, autenticação ou dados; incidente; ameaça nova relevante; revisão periódica por perfil |

## Exemplo mínimo preenchido

| ID | Categoria | Cenário | Ativo | I | P | Sev. | Mitigação | Estado | Residual |
|---|---|---|---|---|---|---|---|---|---|
| TH-001 | Information Disclosure (STRIDE) | Usuário autenticado altera o `id` na URL e lê pedido de outro tenant em `api.example.com` | A-001 | 3 (RC-7) | 3 | 9, Alto | M06: autorização por objeto; M03: modelo de autorização | NOT_TESTED (teste em HML previsto, AUT-001) | R-001 |
| TH-002 | Agente de IA (ATLAS: injeção indireta) | Documento do RAG instrui o agente a chamar ferramenta de escrita | A-004 | 3 | 2 | 6, Alto | M18: permissões de ferramentas | PARTIAL | R-002 |

## Erros comuns

- DFD sem fronteiras de confiança, ou sem fluxos de terceiros.
- Ignorar insiders, fornecedores e agentes de IA como atores.
- Mitigação sem requisito ou módulo, ou marcada `PASS` sem teste.
- Cenários como lista de ferramentas, sem ativo, impacto e probabilidade.
- Não atualizar o modelo após mudanças de arquitetura.
