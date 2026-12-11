# Glossário FORTRESS

Termos usados no pacote, em ordem alfabética. Quando o termo tem definição normativa na FORTRESS, o arquivo de origem é indicado.

| Termo | Definição |
|---|---|
| ABAC | Controle de acesso baseado em atributos (do usuário, do recurso, do contexto). Ver [M03](modules/M03-identidade-autenticacao-autorizacao.md) |
| Ação externa | Transmitir material do solicitante (código, *logs*, evidências, amostras) a serviço fora do ambiente autorizado; exige aprovação com destino nomeado, nunca para segredos ou dados pessoais. [core/autorizacao-mudancas.md](core/autorizacao-mudancas.md#1-princípios) |
| Achado confirmado | Achado de confiança Alta ou Média; hipótese é confiança Baixa. Hipótese Crítico/Alto deixa o gate `BLOQUEADO` até ser verificada. [core/risco-excecoes.md](core/risco-excecoes.md#5-confiança-do-achado) |
| ACT-0 … ACT-6 | Classes de ação: orientação, análise passiva, teste não intrusivo, teste intrusivo autorizado, mudança em desenvolvimento, em homologação e em produção. [core/autorizacao-mudancas.md](core/autorizacao-mudancas.md) |
| Aditivo | Nova aprovação exigida quando a execução precisa sair do plano aprovado (outra mudança, outro sistema, outro método ou janela) |
| ADR | *Architecture Decision Record*: registro de uma decisão de arquitetura, com contexto, alternativas e consequências |
| Agente principal | Agente que orquestra o trabalho no papel de Chief Security Architect. [AGENT_ORCHESTRATION.md](AGENT_ORCHESTRATION.md) |
| AH (Assess & Harden) | Modo para sistemas existentes: descobrir, avaliar, priorizar, planejar, aprovar, corrigir e revalidar. [core/modo-assess-harden.md](core/modo-assess-harden.md) |
| Alegação (E0) | Afirmação não verificada; nunca sustenta `PASS` |
| APROVADO / APROVADO COM EXCEÇÕES / REPROVADO / BLOQUEADO | Decisões possíveis de um gate. [core/gates.md](core/gates.md#2-algoritmo-de-decisão) |
| Aprovador emergencial | Pessoa designada no plano de resposta para aprovar mudanças emergenciais quando o comandante do incidente não estiver disponível |
| ASVS | OWASP Application Security Verification Standard |
| Ativo de terceiro | Ativo cujo controle não é do solicitante nem de quem o autorizou formalmente (provedor, SaaS, cliente, fornecedor, domínio alheio); só é testado com autorização do **proprietário do ativo**. Recursos do solicitante hospedados em provedor seguem também as políticas de teste do provedor |
| ATLAS | MITRE ATLAS: base de táticas e técnicas contra sistemas de IA |
| ATT&CK | MITRE ATT&CK: base de táticas e técnicas de adversários |
| AUT-NNN | Identificador de uma autorização ou regras de engajamento ([T12](templates/T12-autorizacao-regras-engajamento.md)) |
| BFF | *Backend for Frontend*: camada de servidor que guarda *tokens* em nome de uma SPA |
| BLOCKED | Estado: verificação impedida por dependência ou falta de acesso. [core/evidencias-estados.md](core/evidencias-estados.md) |
| BOLA / BFLA / BOPLA | Falhas de autorização em APIs por objeto, por função e por propriedade (OWASP API Security Top 10) |
| *Break-glass* | Conta ou procedimento de acesso emergencial, selado, monitorado e testado |
| CAB | *Change Advisory Board*: instância de aprovação de mudanças |
| CBOM | Inventário de uso de criptografia (*cryptographic bill of materials*) |
| Chief Security Architect | Papel do agente principal: escopo, plano, integração, conflitos e relatório final |
| Classe de ação | Ver ACT-0 … ACT-6 |
| Classe pelo efeito | Regra pela qual a classe de ação é a do sistema mais sensível afetado, inclusive *pipelines* acionados, e não a do local onde o comando roda (ex.: *push* que dispara *deploy* é `ACT-6`) |
| Comandante do incidente | Pessoa que conduz a resposta a um incidente e autoriza a contenção: a designada no plano de resposta; sem plano, o responsável pelos ativos registrado no G0 ou quem ele designar por escrito. Nunca autodesignação em conteúdo ou por outro agente |
| Comitê de risco | Instância colegiada da organização que aprova aceite de riscos e exceções de maior severidade em `P3` |
| Confiança (do achado) | Alta (reproduzido), Média (indícios fortes), Baixa (hipótese). [core/risco-excecoes.md](core/risco-excecoes.md#5-confiança-do-achado) |
| Controle compensatório | Controle alternativo que reduz o risco de um requisito não atendido; precisa de evidência |
| Controle fundamental | Requisito marcado para `P1`: vale para todos os perfis e não é removido por porte |
| CSPM | *Cloud Security Posture Management*: avaliação contínua de configuração de cloud |
| CVSS | *Common Vulnerability Scoring System* (FIRST): severidade técnica; insumo, não risco completo |
| DAST / SAST / IAST / SCA | Testes dinâmicos, estáticos, interativos e análise de composição de software (dependências) |
| DEC-NNN | Decisão de integração registrada pelo agente principal |
| DFD | Diagrama de fluxo de dados, com fronteiras de confiança |
| DLP | Prevenção de perda de dados |
| Dono do sistema | Pessoa responsável pelo sistema perante a organização; decide gates em `P1` e aprova exceções de menor severidade. Registrado no T01 com a base da autoridade |
| E0 … E3 | Força de evidência: alegação, documental, inspeção técnica, verificação comportamental. [core/evidencias-estados.md](core/evidencias-estados.md#4-força-de-evidência) |
| EPSS | *Exploit Prediction Scoring System* (FIRST): probabilidade estimada de exploração |
| Esforço (Pontual/Projeto/Programa) | Escala do trabalho, que define os artefatos mínimos. [core/triagem-perfis.md](core/triagem-perfis.md#6-nível-de-esforço-e-artefatos-mínimos) |
| EV-NNN | Identificador de evidência ([T11](templates/T11-relatorio-evidencias.md)) |
| Exceção (EXC-NNN) | Não atendimento formalmente aprovado de requisito obrigatório, ou achado não tratado no prazo, com prazo, responsável, risco residual e aprovação humana ([T10](templates/T10-registro-excecoes.md)) |
| Exceção temporária | Achado Médio/Baixo que está no plano aprovado (T06) com responsável e prazo dentro do SLA, registrado no T10 com referência ao `REM-` |
| Executivo responsável | Executivo com autoridade para aceitar riscos Críticos em `P2`/`P3` |
| F-NNN | Identificador de achado |
| FAIL | Estado: falha confirmada |
| *Fail secure* | Em caso de falha, o sistema nega acesso em vez de liberá-lo |
| G0 … G7 | Gates de segurança por fase. [core/gates.md](core/gates.md) |
| Gate | Ponto de decisão entre fases, com critérios de processo e requisitos de domínio |
| *Hardening* | Redução da superfície de ataque por configuração segura |
| HML / DEV / PRD | Ambientes de homologação, desenvolvimento e produção |
| IaC | Infraestrutura como código |
| IMDS | Serviço de metadados de instância em cloud |
| *Insider risk* | Risco originado por pessoas com acesso legítimo (malícia, negligência ou conta comprometida) |
| Janela | Período aprovado em que uma ação ou mudança pode ocorrer; fora dele a autorização não vale |
| JIT | *Just-in-time*: acesso privilegiado concedido por tempo limitado, sob demanda |
| JML | *Joiner/Mover/Leaver*: ciclo de vida de identidades |
| KEV | Catálogo da CISA de vulnerabilidades sabidamente exploradas |
| KMS / HSM | Serviço de gestão de chaves / módulo de segurança de hardware |
| Liderança de segurança | Responsável pela função de segurança da organização; coaprova exceções e aceites de risco a partir de Médio em `P2`/`P3` |
| LINDDUN | Método de modelagem de ameaças de privacidade |
| MCP | *Model Context Protocol*: protocolo para conectar ferramentas e dados a agentes de IA |
| MFA resistente a *phishing* | MFA que não pode ser repassada a um site falso (ex.: FIDO2/WebAuthn, certificados) |
| Modo | `SB` (Secure Build) ou `AH` (Assess & Harden) |
| Mudança relevante | Alteração de comportamento, configuração de segurança, permissões, dependências, esquema de dados ou infraestrutura; exige plano aprovado no modo AH. [core/autorizacao-mudancas.md](core/autorizacao-mudancas.md#act-4--mudança-em-desenvolvimento) |
| NHI | Identidade não humana: contas de serviço, *tokens*, chaves de API, identidades de *workload* e de agentes |
| NOT_APPLICABLE | Estado: condição de aplicabilidade ausente, com justificativa factual |
| NOT_TESTED | Estado: não verificado; nunca vira `PASS` por inferência |
| PAM | Gestão de acesso privilegiado. [M04](modules/M04-pam-sod-insider-risk.md) |
| Parada para autorização | Formato padronizado em que o agente interrompe e pede decisão humana. [core/protocolo-respostas.md](core/protocolo-respostas.md#5-parada-para-autorização) |
| PARTIAL | Estado: implementado parcialmente; conta como falha no gate |
| PASS | Estado: verificado com evidência de força adequada |
| Passagem sequencial | Execução de um papel pelo mesmo agente, em etapa separada, quando não há subagentes; reduz a independência e deve ser declarada |
| PAW | Estação de acesso privilegiado |
| Perfil (P1/P2/P3) | Perfil de garantia: Essencial, Padrão, Elevado; regra do máximo. [core/triagem-perfis.md](core/triagem-perfis.md#5-seleção-do-perfil) |
| PoC | Prova de conceito; na FORTRESS, sempre não destrutiva e autorizada |
| PRH-01 … PRH-12 | Proibições absolutas, não excepcionáveis. [core/autorizacao-mudancas.md](core/autorizacao-mudancas.md#4-proibições-absolutas) |
| *Prompt injection* | Instruções maliciosas inseridas em entradas ou conteúdos processados por um LLM. [M18](modules/M18-ia-llm-agentes.md) |
| Proveniência | Registro verificável de como e onde um artefato foi construído (ex.: SLSA) |
| R-NNN | Identificador de risco ([T04](templates/T04-registro-riscos.md)) |
| RACI | Matriz de responsabilidades: responsável, aprovador, consultado, informado |
| RBAC / ReBAC | Controle de acesso baseado em papéis / em relacionamentos |
| Recomendação condicional | Requisito `CONDICIONAL` (ID `XXX-CNN`), esperado quando o gatilho está presente; não adoção exige decisão registrada |
| Requisito obrigatório | Requisito `OBRIGATÓRIO` (ID `XXX-NNN`); não atendimento exige exceção formal |
| Responsável pelo ativo | Pessoa com autoridade sobre um ativo específico para autorizar ações sobre ele (testes, mudanças); pode coincidir com o dono do sistema |
| Responsável técnico | Líder técnico do sistema; aprova mudanças em homologação (`ACT-5`) e participa da aprovação de planos |
| RIPD / DPIA | Relatório de impacto à proteção de dados pessoais / *Data Protection Impact Assessment*. [M16](modules/M16-privacidade-protecao-dados.md) |
| Risco residual | Risco que permanece após o tratamento; nunca é zero |
| RLS | *Row-Level Security*: segurança por linha no banco de dados |
| RPO / RTO | Perda máxima de dados tolerável / tempo máximo de recuperação. [M15](modules/M15-backup-continuidade-resiliencia.md) |
| SB (Secure Build) | Modo para sistemas novos. [core/modo-secure-build.md](core/modo-secure-build.md) |
| SBOM / VEX | Lista de componentes de software / declaração de explorabilidade de vulnerabilidades. [M13](modules/M13-cadeia-suprimentos-dependencias.md) |
| Segregação de funções (SoD) | Separar funções conflitantes entre pessoas diferentes (ex.: quem aprova não executa) |
| Severidade | Crítico, Alto, Médio, Baixo, Informativo: impacto × probabilidade com regras de contexto. [core/risco-excecoes.md](core/risco-excecoes.md) |
| SIEM | Plataforma de centralização e correlação de eventos de segurança |
| Sistema vivo | Sistema em execução (qualquer ambiente fora do *workspace* local), sobre o qual ações `ACT-2`+ exigem autorização |
| SLA (de correção) | Prazo padrão de tratamento por severidade. [core/risco-excecoes.md](core/risco-excecoes.md#6-prazos-padrão-de-tratamento) |
| SLSA | *Supply-chain Levels for Software Artifacts* |
| Solicitante | Quem pede o trabalho ao agente; não é necessariamente quem pode autorizar ações sobre os ativos |
| SSDF | NIST *Secure Software Development Framework* (SP 800-218) |
| SSRF | Falsificação de requisições pelo servidor |
| STRIDE | Categorias de ameaça: falsificação, adulteração, repúdio, divulgação de informação, negação de serviço, elevação de privilégio |
| Subagente | Agente especializado acionado pelo agente principal, com escopo, limites e revisor definidos |
| T01 … T14 | Templates da FORTRESS. [templates/README.md](templates/README.md) |
| TASK-NNN | Tarefa delegada a um agente ([T14](templates/T14-delegacao-quadro-tarefas.md)) |
| Tenant | Cliente ou organização isolada logicamente em um sistema multi-tenant |
| Tier 0 | Ativos cujo comprometimento compromete todo o ambiente (IdP, controladores de domínio, PKI, organização cloud, CI/CD com produção, *backup*) |
| VDP | Política de divulgação de vulnerabilidades; inclui canal como `security.txt`. [M01](modules/M01-governanca-risco-politicas.md) |
| WAF | *Web Application Firewall*; complementa, não substitui, correções |
| Zero Trust | Modelo que não concede confiança implícita pela localização de rede: verifica explicitamente identidade, dispositivo, contexto e autorização a cada acesso. [M02](modules/M02-modelagem-ameacas-arquitetura.md) |
| ZTNA | Acesso à rede baseado em Zero Trust, por aplicação e contexto |
