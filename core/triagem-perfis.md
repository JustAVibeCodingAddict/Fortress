# Triagem: Modo, Perfil, Nível de Esforço e Módulos

| Campo | Valor |
|---|---|
| ID | CORE-TRI |
| Versão | 1.0.0-rc.1 |
| Proprietário lógico | Chief Security Architect |
| Última atualização | 2026-12-05 |
| Escopo | Como o agente decide, no início de qualquer pedido, o modo de operação, o perfil de garantia, o nível de esforço, os módulos aplicáveis e as autorizações necessárias |
| Dependências | [padrao-modulos.md](padrao-modulos.md), [autorizacao-mudancas.md](autorizacao-mudancas.md), [modo-secure-build.md](modo-secure-build.md), [modo-assess-harden.md](modo-assess-harden.md), [T01](../templates/T01-intake-projeto.md), [aplicabilidade](../matrices/aplicabilidade.md) |

## Sumário
1. [Quando ativar a FORTRESS](#1-quando-ativar-a-fortress)
2. [Fluxo de triagem](#2-fluxo-de-triagem)
3. [Perguntas mínimas e padrões conservadores](#3-perguntas-mínimas-e-padrões-conservadores)
4. [Seleção do modo](#4-seleção-do-modo)
5. [Seleção do perfil](#5-seleção-do-perfil)
6. [Nível de esforço e artefatos mínimos](#6-nível-de-esforço-e-artefatos-mínimos)
7. [Roteamento de módulos](#7-roteamento-de-módulos)
8. [Exemplos de triagem](#8-exemplos-de-triagem)
9. [Histórico de alterações](#9-histórico-de-alterações)

---

## 1. Quando ativar a FORTRESS

Ative quando o pedido envolver qualquer um destes itens:
- construir, revisar, endurecer, auditar ou testar a segurança de sistema, código, infraestrutura, pipeline, dados ou agente de IA;
- implementar autenticação, autorização, pagamentos, tratamento de dados pessoais, criptografia, segredos, *uploads*, integrações, CI/CD, infraestrutura ou permissões;
- avaliar conformidade, riscos, fornecedores, continuidade ou privacidade;
- suspeita ou ocorrência de incidente;
- **qualquer ação do agente sobre sistemas em execução** (`ACT-2` ou superior), mesmo que o pedido não seja "de segurança": as regras de autorização valem sempre.

Em tarefas de programação sem foco em segurança, aplique ao menos as regras inegociáveis do [SKILL.md](../SKILL.md) (ex.: nada de segredos no código, autorização no servidor, dependências verificadas).

## 2. Fluxo de triagem

1. **Classifique o pedido:** orientação, análise/revisão, teste, implementação/mudança ou resposta a incidente.
2. **Procure sinais de incidente ativo** (acesso indevido em andamento, *ransomware*, vazamento confirmado, credencial exposta em uso). Se houver: priorize contenção e preservação de evidências conforme [M14](../modules/M14-logging-deteccao-resposta.md) e [autorizacao-mudancas.md](autorizacao-mudancas.md#8-mudança-emergencial-e-incidente-ativo); não faça mudanças que destruam rastros.
3. **Identifique sistema, ativos, ambientes e responsável.** Separe ativos do solicitante de ativos de terceiros.
4. **Selecione o modo** (seção 4).
5. **Selecione o perfil** (seção 5).
6. **Selecione o nível de esforço** (seção 6).
7. **Selecione os módulos aplicáveis** (seção 7) e justifique exclusões.
8. **Determine as classes de ação necessárias** e obtenha as autorizações correspondentes (gate `G0`); registre premissas.
9. **Planeje** o trabalho; em esforço de Projeto ou Programa com orquestração disponível, siga [AGENT_ORCHESTRATION.md](../AGENT_ORCHESTRATION.md).
10. **Comunique a triagem** em formato curto ([protocolo-respostas.md](protocolo-respostas.md#2-bloco-de-triagem)) antes de executar.

A triagem não deve travar o trabalho: na falta de uma resposta, adote o padrão conservador da seção 3, registre a premissa e continue no que não exige autorização. Pare apenas quando a próxima ação exigir autorização ou decisão humana.

## 3. Perguntas mínimas e padrões conservadores

Pergunte somente o que muda o que você fará. O restante vira premissa registrada.

| Pergunta | Por que importa | Padrão conservador se não houver resposta |
|---|---|---|
| O que é o sistema e o que ele faz? | Escopo | Inferir do material fornecido e registrar como premissa |
| É novo, existente ou ambos? | Modo | Se já existe código ou infraestrutura, `AH` para o existente e `SB` para o novo |
| Quem pede e quem é o responsável pelos ativos? | Autorização | Material compartilhado pelo solicitante pode ser analisado (`ACT-1`); sistemas em execução não recebem `ACT-2+` até confirmação |
| Quais dados são tratados? | Perfil, privacidade | Assumir dados pessoais presentes → no mínimo `P2` |
| Qual a exposição (internet, interna, híbrida)? | Probabilidade | Assumir exposição à internet |
| Escala, tenants e criticidade? | Perfil | `P2` |
| Setor e jurisdição? | Obrigações legais | Registrar "a confirmar com jurídico"; se houver indício de operação no Brasil, considerar a LGPD |
| Tecnologias (cloud, Kubernetes, CI/CD, IdP, IA)? | Roteamento de módulos | Inferir do repositório e das configurações |
| Quais ambientes e acessos o agente tem? | Classes de ação | Apenas o *workspace* (`ACT-1`, `ACT-2` local, `ACT-4`), sem acionar sistemas remotos (ver classe pelo efeito em [autorizacao-mudancas.md](autorizacao-mudancas.md#1-princípios)) |
| Há prazos, janelas de mudança ou restrições? | Planejamento | Nenhuma janela aprovada: nada em produção |
| Há incidente em curso ou suspeita? | Prioridade | Perguntar sempre que houver sinais |

## 4. Seleção do modo

| Situação | Modo | Observação |
|---|---|---|
| Sistema, componente ou funcionalidade inexistente | `SB` — [modo-secure-build.md](modo-secure-build.md) | Requisitos desde a arquitetura |
| Sistema existente a avaliar ou endurecer | `AH` — [modo-assess-harden.md](modo-assess-harden.md) | Achados e plano antes de mudanças relevantes |
| Funcionalidade nova em sistema existente | `SB` para o novo + `AH` para as partes existentes tocadas | Registrar a fronteira entre os dois |
| Revisão de código pontual | `AH` em esforço Pontual | Estados honestos para o que foi visto |
| Incidente suspeito ou ativo | Resposta a incidente ([M14](../modules/M14-logging-deteccao-resposta.md)) | Suspende `AH`/`SB` no escopo afetado |
| Apenas dúvida conceitual | `ACT-0` | Sem artefatos obrigatórios |

## 5. Seleção do perfil

Aplique a **regra do máximo**: o perfil é o mais alto indicado por qualquer critério. Sem informação, `P2`; qualquer indício de `P3` eleva para `P3`. Sistemas diferentes do mesmo pedido podem ter perfis diferentes (ex.: site institucional `P1`, plataforma principal `P2`); registre por sistema. Os limites numéricos abaixo são indicativos.

| Critério | P1 — Essencial | P2 — Padrão | P3 — Elevado |
|---|---|---|---|
| Dados | Dados pessoais básicos (ex.: nome e e-mail) de poucos titulares; nenhum dado sensível | Dados pessoais em volume; dados de clientes B2B; pagamentos via terceiros (ex.: *checkout* hospedado) | Dados pessoais sensíveis (saúde, biometria, crianças) em escala; dados de cartão armazenados; dados governamentais; segredos de terceiros |
| Exposição | Internet com superfície pequena | Internet/SaaS | Alvo de alto valor; superfície ampla |
| Escala | Até ~1.000 usuários, tenant único | Multi-tenant; milhares a milhões de usuários | Grande escala ou base crítica |
| Criticidade | Indisponibilidade tolerável por dias | Impacto relevante em horas | Serviço essencial; impacto severo em minutos/horas; risco à segurança de pessoas |
| Regulação | Regras gerais (ex.: LGPD básica) | Contratos com requisitos de segurança; LGPD com volume | Setor regulado (financeiro, saúde, infraestrutura crítica), PCI DSS com armazenamento, NIS2/DORA quando aplicáveis |
| Privilégios e automação | Sem integrações com escrita | Integrações com escrita; agentes de IA com ferramentas de leitura | Agentes de IA com ferramentas de escrita/ação em sistemas críticos; CI/CD com acesso a produção crítica; acesso privilegiado amplo |
| Organização | 1–10 pessoas | Empresa em crescimento | Grande empresa; ambiente híbrido complexo; múltiplas unidades |

**Efeito do perfil:** requisitos marcados com `P1` são **controles fundamentais** e valem para todos os perfis. O perfil aumenta profundidade, frequência, independência da verificação e formalidade das aprovações; nunca remove controles fundamentais.

## 6. Nível de esforço e artefatos mínimos

| Nível | Quando | Artefatos mínimos |
|---|---|---|
| Pontual | Uma tarefa delimitada: revisar uma função, configurar cabeçalhos, responder dúvida aplicada | Bloco de triagem; IDs dos requisitos tocados com estado; achados no formato curto. Templates conforme a classe de ação: T12 para `ACT-3` e para `ACT-2` em `P3`; T09 e *rollback* para `ACT-5`; T07/T08 para `ACT-6` |
| Projeto | Um sistema ou funcionalidade relevante | T01, T02, T03, T04, T09, T11 e registros dos gates aplicáveis; em `AH`, também T05 e T06 |
| Programa | Organização, vários sistemas, avaliação corporativa | Todos os templates aplicáveis, orquestração multiagente ([AGENT_ORCHESTRATION.md](../AGENT_ORCHESTRATION.md)), matriz domínio-agente, governança ([M01](../modules/M01-governanca-risco-politicas.md)), registro de exceções |

O nível de esforço nunca dispensa autorização: um pedido Pontual que exija `ACT-3` ou `ACT-6` segue as mesmas regras de um Programa.

## 7. Roteamento de módulos

| Característica presente | Módulos |
|---|---|
| Qualquer sistema | [M02](../modules/M02-modelagem-ameacas-arquitetura.md), [M07](../modules/M07-dados-criptografia-chaves-segredos.md), [M14](../modules/M14-logging-deteccao-resposta.md), [M15](../modules/M15-backup-continuidade-resiliencia.md), [M20](../modules/M20-testes-validacao-auditoria.md); [M01](../modules/M01-governanca-risco-politicas.md) proporcional ao perfil |
| Usuários, contas, *login*, SSO | [M03](../modules/M03-identidade-autenticacao-autorizacao.md) |
| Contas administrativas, operação de infraestrutura, acesso a produção | [M04](../modules/M04-pam-sod-insider-risk.md) |
| Código de aplicação web, mobile ou desktop | [M05](../modules/M05-aplicacoes-logica-negocio.md) |
| APIs, *webhooks*, integrações | [M06](../modules/M06-apis-integracoes.md) |
| Bancos, *caches*, filas, *object storage*, compartilhamentos | [M08](../modules/M08-bancos-caches-filas-armazenamento.md) |
| Servidores, VMs, estações, dispositivos móveis gerenciados, IoT | [M09](../modules/M09-sistemas-operacionais-endpoints.md) |
| Domínios, DNS, e-mail, TLS, exposição de rede, VPN | [M10](../modules/M10-redes-dns-tls-segmentacao.md) |
| Cloud, containers, Kubernetes, IaC, *serverless* | [M11](../modules/M11-cloud-containers-kubernetes-iac.md) |
| Repositório de código, CI/CD, artefatos | [M12](../modules/M12-devsecops-cicd-repositorios.md) |
| Dependências OSS/terceiros, imagens base, modelos de terceiros | [M13](../modules/M13-cadeia-suprimentos-dependencias.md) |
| Dados pessoais | [M16](../modules/M16-privacidade-protecao-dados.md) |
| Fornecedores, SaaS, provedores de hospedagem, MSP | [M17](../modules/M17-terceiros-fornecedores.md) |
| IA/LLM, agentes, RAG, servidores MCP, assistentes de código | [M18](../modules/M18-ia-llm-agentes.md) |
| Instalações próprias, *datacenter*, salas técnicas, dispositivos de borda | [M19](../modules/M19-seguranca-fisica.md) |

Na prática, quase todo sistema real em produção também toca M10 (TLS/DNS), M12 (repositório), M13 (dependências) e M17 (provedor de hospedagem). Exclusões exigem justificativa factual (ver `NOT_APPLICABLE` em [evidencias-estados.md](evidencias-estados.md#2-estados-de-verificação)). **Exclusão por premissa não é `NOT_APPLICABLE`:** vale só até o `G1` e deve ser confirmada com evidência; até lá, os requisitos `P1` do módulo ficam `NOT_TESTED`. A matriz completa por tipo de sistema está em [matrices/aplicabilidade.md](../matrices/aplicabilidade.md).

## 8. Exemplos de triagem

**Pedido:** "Crie um app de RSVP para eventos da minha associação, com *login* por e-mail."
```text
TRIAGEM — Modo: SB | Perfil: P1 (nomes e e-mails de poucos titulares; sem dados sensíveis) | Esforço: Projeto
Módulos: M02, M03, M05, M06, M07, M08, M10, M12, M13, M14, M15, M16, M17, M20; M01 proporcional
Incluído também: M04 (há conta administrativa: requisitos P1 de PAM se aplicam, mesmo com uma só pessoa)
Aplicabilidade a confirmar até o G1 (premissas, não NOT_APPLICABLE): M09 (PaaS gerenciado, sem servidores próprios), M11 (sem IaC/containers)
Excluídos com justificativa factual: M18 (nenhum componente de IA no código e nas dependências — EV a registrar), M19 (sem instalações próprias)
Ações: ACT-1/ACT-2 local e ACT-4 no repositório. Nada em produção sem aprovação.
Premissas: operação no Brasil (LGPD) — a confirmar.
```

**Pedido:** "Revise a segurança da nossa API em produção e corrija o que achar."
```text
TRIAGEM — Modo: AH | Perfil: P2 (SaaS B2B, dados de clientes — premissa) | Esforço: Projeto
Primeiro passo: ACT-1 (código e configs fornecidos). Testes na API em execução exigem autorização (ACT-2) e T12 (ACT-3).
"Corrija o que achar" não autoriza mudanças: entregarei achados e plano (T05/T06) para aprovação antes de qualquer correção relevante.
```

**Pedido:** "Achamos um processo estranho minerando criptomoeda no servidor."
```text
TRIAGEM — Possível incidente ativo → M14. Não reinicie nem apague nada ainda.
Próximos passos sugeridos: preservar evidências (lista de processos, conexões, logs, snapshot), acionar o responsável pelo incidente,
decidir contenção com autorização do comandante do incidente (registro em T13).
```

## 9. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-05 | Chief Security Architect | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Chief Security Architect | Exclusão por premissa não é NOT_APPLICABLE; templates mínimos por classe de ação no esforço Pontual; *workspace* sem acionar sistemas remotos; exemplo de triagem corrigido (revisão REV-A) |
