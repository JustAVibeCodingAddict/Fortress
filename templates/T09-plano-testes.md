# T09 — Plano de Testes de Segurança

| Campo | Valor |
|---|---|
| ID | T09 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Planejar testes de segurança ligados a requisitos, com positivo e negativo, dados sintéticos, janela e critérios de parada |
| Quando usar | `G5` (pré-release), verificação de correções (reteste), `ACT-5` em HML; qualquer `ACT-3` exige também [T12](T12-autorizacao-regras-engajamento.md) |
| Quem preenche | Agente (papel Security Testing & Verification) |
| Quem aprova | Responsável técnico; liderança de segurança em `P3`; autorização de `ACT-3` por quem tem autoridade sobre o ativo |
| Relacionados | [M20](../modules/M20-testes-validacao-auditoria.md), [evidencias-estados.md](../core/evidencias-estados.md#4-força-de-evidência), [gates.md](../core/gates.md#9-g5--testes-pré-release), [T11](T11-relatorio-evidencias.md), [T12](T12-autorizacao-regras-engajamento.md) |

## Instruções de preenchimento

1. Descreva testes por intenção e resultado esperado; sem *payloads* armados, segredos ou dados reais.
2. Todo caso liga a requisito e traz resultado esperado positivo e negativo (`E3` em controles comportamentais em `P2`/`P3`).
3. Use a menor classe de ação suficiente; `ACT-3` só com `AUT-` aprovada, preferindo HML.
4. Dados e contas de teste sintéticos; nunca dados reais de clientes.
5. Estados canônicos; teste não executado é `NOT_TESTED`; nunca `PASS` sem evidência registrada.
6. Profundidade por perfil: ver [M20](../modules/M20-testes-validacao-auditoria.md).
7. *Spider*/DAST de linha de base só é `ACT-2` fora de PRD e com limites explícitos; em PRD é `ACT-3` com T12. Verificações de permissão em PRD usam introspecção (`ACT-2`) ou réplica em HML; nunca escrita em PRD.

## 1. Identificação e objetivos

| Campo | Valor |
|---|---|
| ID | TP-<NNN> |
| Sistema / versão | <...> |
| Ambiente | <HML/PRD/local> |
| Perfil | <Pn> |
| Objetivos (requisitos verificados) | <módulo/ID, tema> |
| Autorização | <AUT-NNN> |
| Janela (UTC) | <início–fim> |

## 2. Tipos de teste por perfil

| Tipo | P1 | P2 | P3 | Incluído? |
|---|---|---|---|---|
| SAST/SCA/segredos | <...> | <...> | <...> | <S/N> |
| DAST | <...> | <...> | <...> | <S/N> |
| Autorização e abuso (contas de teste) | <...> | <...> | <...> | <S/N> |
| Pentest / red team | <...> | <...> | <...> | <S/N> |

## 3. Casos de teste

| ID | Requisito | Tipo | ACT | Pré-condições | Passos (alto nível) | Esperado positivo | Esperado negativo | Evidência | Estado |
|---|---|---|---|---|---|---|---|---|---|
| TC-<NNN> | <...> | <...> | <ACT-n> | <...> | <...> | <o permitido funciona> | <o proibido é recusado> | <EV-NNN, força> | <estado> |

## 4. Dados, contas, ferramentas e segurança

| Item | Registro |
|---|---|
| Dados sintéticos | <origem, volume> |
| Contas de teste (papéis, tenants; sem senhas) | <...> |
| Ferramentas e versões | <...> |
| Critérios de parada | <degradação, dado real de terceiro, alvo fora de escopo etc.> |
| Limpeza ao final | <...> |
| Reteste (correções) | <TC-NNN, responsável, prazo> |

## Exemplo mínimo preenchido

| ID | Requisito | ACT | Esperado positivo | Esperado negativo | Evidência | Estado |
|---|---|---|---|---|---|---|
| TC-001 | Autorização por objeto (M06) | ACT-3 (AUT-001, HML) | Conta A lê pedido do próprio tenant em `hml.example.com` | Conta A recebe 404 ao pedir pedido do tenant B | EV-002 (E3) | NOT_TESTED |

Contas de teste: `tester-a@example.com` e `tester-b@example.com` (fictícias), tenants distintos, dados sintéticos. Parada: qualquer dado real retornado.

## Erros comuns

- Caso só com teste positivo (sem negativo).
- Testar produção ou usar dados reais sem previsão no T12.
- Requisito sem caso, ou caso sem requisito.
- Registrar `PASS` por "ferramenta rodou sem achados" sem cobertura.
- Esquecer limpeza de contas e dados de teste.
- Não planejar o reteste das correções.
