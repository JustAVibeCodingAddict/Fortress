# Modo Secure Build (SB) — Sistemas Novos

| Campo | Valor |
|---|---|
| ID | CORE-SB |
| Versão | 1.0.0-rc.1 |
| Proprietário lógico | Chief Security Architect |
| Última atualização | 2026-12-11 |
| Escopo | Fluxo de segurança para sistema, componente ou funcionalidade nova, da descoberta à operação; regras para agentes de codificação (*vibe coding*) |
| Dependências | [triagem-perfis.md](triagem-perfis.md), [gates.md](gates.md), [autorizacao-mudancas.md](autorizacao-mudancas.md), [evidencias-estados.md](evidencias-estados.md), [modo-assess-harden.md](modo-assess-harden.md) |

## Sumário
1. [Objetivo e quando usar](#1-objetivo-e-quando-usar)
2. [Visão das fases](#2-visão-das-fases)
3. [SB-0 — Intake e autorização](#3-sb-0--intake-e-autorização)
4. [SB-1 — Descoberta e contexto](#4-sb-1--descoberta-e-contexto)
5. [SB-2 — Arquitetura, ameaças e requisitos](#5-sb-2--arquitetura-ameaças-e-requisitos)
6. [SB-3 — Construção](#6-sb-3--construção)
7. [SB-4 — Verificação pré-lançamento](#7-sb-4--verificação-pré-lançamento)
8. [SB-5 — Lançamento](#8-sb-5--lançamento)
9. [SB-6 — Operação](#9-sb-6--operação)
10. [Regras para agentes de codificação](#10-regras-para-agentes-de-codificação)
11. [Pontos de parada](#11-pontos-de-parada)
12. [Erros comuns](#12-erros-comuns)
13. [Histórico de alterações](#13-histórico-de-alterações)

---

## 1. Objetivo e quando usar

Incorporar segurança e privacidade desde a concepção até a operação de algo **novo**, com requisitos selecionados por perfil, verificação contínua e decisão de lançamento baseada em evidência. Use também para a parte nova de uma mudança em sistema existente (a parte existente tocada segue [modo-assess-harden.md](modo-assess-harden.md)).

## 2. Visão das fases

| Fase | Objetivo | Gate | Classes de ação típicas | Artefatos | Módulos-chave |
|---|---|---|---|---|---|
| SB-0 | Escopo, perfil, autorizações | G0 | ACT-0, ACT-1 | T01 | Triagem |
| SB-1 | Entender requisitos, dados, atores, integrações e ambiente | — | ACT-0, ACT-1 | T01 completo, T02 inicial | M01, M16, M17 |
| SB-2 | Arquitetura segura, ameaças e requisitos | G1 | ACT-0, ACT-1 | T02, T03, T04, T09 (rascunho), ADRs | M02 + módulos aplicáveis |
| SB-3 | Construir com padrões seguros e verificação contínua | G2, G3, G4 | ACT-2 (local), ACT-4 | PRs revisados, saídas de ferramentas, T11 parcial | M03–M13, M18 |
| SB-4 | Verificar antes de lançar | G5 | ACT-2, ACT-3 (com T12, em HML), ACT-5 | T09 executado, T11, T05 (quando aplicável), riscos residuais | M14, M15, M16, M20 |
| SB-5 | Lançar com controle de mudança | G6 | ACT-6 | T07, T08, verificação pós-*deploy* | M12, M14 |
| SB-6 | Operar e manter | G7 | ACT-2, ACT-6 | Métricas, reverificações | Todos os aplicáveis |

## 3. SB-0 — Intake e autorização

1. Execute a triagem de [triagem-perfis.md](triagem-perfis.md): modo, perfil, esforço, módulos.
2. Registre o T01 (em esforço Pontual, basta o bloco de triagem).
3. Liste as classes de ação previstas: em `SB`, normalmente `ACT-1`, `ACT-2` local e `ACT-4`; homologação (`ACT-5`) e produção (`ACT-6`) dependem de aprovação específica no momento oportuno.
4. **Saída:** decisão do G0. Sem autorização para ambientes vivos, o trabalho segue apenas no *workspace*.

## 4. SB-1 — Descoberta e contexto

1. Levante requisitos de negócio, usuários e papéis, dados (tipos, volume, sensibilidade), integrações, fornecedores e ambiente-alvo (cloud, PaaS, *on-premises*).
2. Identifique obrigações legais e contratuais prováveis ([M01](../modules/M01-governanca-risco-politicas.md), [M16](../modules/M16-privacidade-protecao-dados.md)), marcando "a confirmar com jurídico".
3. Liste terceiros e serviços gerenciados que serão usados ([M17](../modules/M17-terceiros-fornecedores.md)).
4. **Saída:** T01 completo, T02 inicial, premissas registradas.

## 5. SB-2 — Arquitetura, ameaças e requisitos

1. Monte o inventário de ativos e fluxos de dados (T02) e o diagrama com fronteiras de confiança.
2. Modele ameaças (T03) com a profundidade do perfil ([M02](../modules/M02-modelagem-ameacas-arquitetura.md)): atores externos e internos, abuso de contas legítimas, cadeia de suprimentos, agentes de IA.
3. Selecione os requisitos aplicáveis de cada módulo para o perfil (use os checklists de gate e a [matriz de rastreabilidade](../matrices/rastreabilidade.md)); registre a lista de IDs.
4. Escolha padrões seguros por padrão: provedor de identidade maduro em vez de autenticação própria, autorização centralizada com *deny by default*, ORM/consultas parametrizadas, *templates* com *auto-escaping*, cofre de segredos, criptografia gerenciada, *logs* estruturados, infraestrutura declarativa.
5. Registre decisões de segurança relevantes como ADRs; em `P2`/`P3`, obtenha revisão por papel independente.
6. Registre riscos iniciais (T04) e rascunhe o plano de testes (T09).
7. **Saída:** decisão do G1. Sem G1 aprovado, não construa os componentes afetados.

## 6. SB-3 — Construção

1. Implemente com as configurações seguras definidas no SB-2; cada mudança passa pelo `G2` (revisão, SAST, segredos, testes, incluindo testes de autorização dos *endpoints* novos).
2. Cada *build* promovível passa pelo `G3` (dependências, SCA, SBOM e assinatura conforme perfil); cada mudança de infraestrutura pelo `G4`.
3. Valide autorização no servidor/serviço responsável, nunca no cliente.
4. Use bibliotecas e padrões maduros; não crie criptografia, autenticação ou *parsers* de segurança próprios.
5. Mantenha segredos fora do código, dos artefatos e dos *logs* ([M07](../modules/M07-dados-criptografia-chaves-segredos.md)).
6. Atualize o modelo de ameaças quando surgir fronteira, fluxo ou dado novo.
7. Registre evidências de verificação à medida que forem produzidas (T11), com estados honestos.

## 7. SB-4 — Verificação pré-lançamento

1. Execute o plano de testes (T09) conforme o perfil ([M20](../modules/M20-testes-validacao-auditoria.md)). Testes ativos (`ACT-3`) somente com T12, preferencialmente em homologação.
2. Verifique: autorização e casos de abuso das funcionalidades críticas; *logs* e alertas dos eventos de segurança; *backup* e restauração dos dados novos (`P2`/`P3`); requisitos de privacidade.
3. Classifique os achados ([risco-excecoes.md](risco-excecoes.md)), registre riscos residuais, exceções e itens `NOT_TESTED`/`BLOCKED`.
4. Aplique o algoritmo de decisão de [gates.md](gates.md#2-algoritmo-de-decisão). **Não recomende o lançamento** com achado Crítico aberto, com Alto aberto sem exceção vigente (em qualquer perfil) ou com hipótese Crítico/Alto não verificada.
5. **Saída:** registro de decisão do G5 e recomendação de lançamento com limitações declaradas.

## 8. SB-5 — Lançamento

1. Prepare T07 e T08; obtenha aprovação conforme [autorizacao-mudancas.md](autorizacao-mudancas.md#3-quem-autoriza-o-quê).
2. ⛔ **PARE:** sem T07 aprovado e janela definida, não implante em produção.
3. Implante o artefato verificado (*digest*/assinatura), monitore durante a janela e aplique os critérios de parada.
4. Execute a verificação pós-*deploy* (funcional e de segurança) e registre a evidência.
5. **Saída:** decisão do G6.

## 9. SB-6 — Operação

1. Ative as rotinas do `G7` (vulnerabilidades, *patches*, revisões de acesso, monitoramento, exercícios, restauração, rotação, exceções).
2. Defina gatilhos de reavaliação: mudança relevante, incidente, ameaça crítica nova, prazo periódico do perfil.
3. Ciclos seguintes sobre o sistema já existente usam o modo `AH`.

## 10. Regras para agentes de codificação

Aplicam-se a qualquer agente que gere ou altere código (*vibe coding*), mesmo em esforço Pontual:

1. **Triagem primeiro:** uma linha com perfil, dados tratados e módulos tocados antes de gerar código relevante.
2. **Escolhas seguras por padrão:** *framework* com *auto-escaping*, ORM/consultas parametrizadas, autenticação por IdP ou biblioteca madura, autorização no servidor com *deny by default*, validação de entrada por esquema, cabeçalhos de segurança, *cookies* `Secure`/`HttpOnly`/`SameSite`.
3. **Segredos:** nunca no código, no *front-end*, em exemplos versionados ou em *logs*; forneça `.env.example` sem valores reais e garanta que `.env` esteja no `.gitignore`. Chaves privilegiadas de serviços (ex.: chaves de serviço de *backend-as-a-service*) jamais no cliente.
4. **Autorização testada:** para cada rota ou objeto novo, escreva ao menos um teste negativo (usuário A não acessa recurso de B).
5. **Dependências:** antes de adicionar um pacote, confirme que ele existe no registro oficial, é mantido e tem o nome exato (evita pacotes alucinados e *typosquatting*); fixe versões e mantenha o *lockfile* ([M13](../modules/M13-cadeia-suprimentos-dependencias.md)).
6. **Erros e *logs*:** sem *stack traces* para o usuário; *logs* de eventos de segurança sem dados sensíveis.
7. **Limites:** *rate limiting* em autenticação e *endpoints* caros.
8. **Nada de atalhos:** não desative *linters*, testes, verificações de tipo ou controles de segurança para fazer o *build* passar.
9. **Sem ações em ambientes vivos** sem autorização: *deploy*, migração, mudança de DNS ou de infraestrutura em produção seguem `ACT-6` — inclusive quando disparados indiretamente, como *push*/*merge* em ramo com *deploy* automático ou comandos executados do *workspace* com credenciais reais (a classe é a do efeito).
10. **Notas de segurança por entrega:** ao final de cada entrega relevante, liste os requisitos tocados e seus estados (o que não foi testado fica `NOT_TESTED`).
11. **Código gerado por IA** passa pelos mesmos gates do código humano ([M18](../modules/M18-ia-llm-agentes.md)).

## 11. Pontos de parada

Use a **lista canônica** de gatilhos de parada de [protocolo-respostas.md](protocolo-respostas.md#5-parada-para-autorização). No modo `SB`, os mais frequentes são: implantar em homologação (`ACT-5`) ou produção (`ACT-6`, inclusive via *deploy* automático), testes ativos (`ACT-3`), instalar ferramentas no ambiente do usuário, enviar código a serviço externo, aceitar risco ou exceção, sinais de incidente ([M14](../modules/M14-logging-deteccao-resposta.md)) e requisito legal incerto.

## 12. Erros comuns

- Tratar segurança como etapa final (só no SB-4): os gates `G1`–`G4` existem para evitar retrabalho.
- Implementar autenticação ou criptografia própria "por ser simples".
- Considerar o projeto `P1` e pular controles fundamentais: o perfil muda profundidade, não a existência do controle.
- Declarar `PASS` porque "o *framework* já protege": sem evidência de configuração e teste, é `NOT_TESTED`.
- Lançar com itens `NOT_TESTED` sem declará-los no relatório.

## 13. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Chief Security Architect | Lançamento bloqueado por Alto em todos os perfis e por hipóteses Crítico/Alto; *deploy* indireto como ACT-6; pontos de parada remetem à lista canônica (revisão REV-A) |
