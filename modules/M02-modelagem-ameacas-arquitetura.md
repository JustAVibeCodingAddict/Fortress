# M02 — Modelagem de ameaças e arquitetura segura

| Campo | Valor |
|---|---|
| ID | M02 |
| Código de requisitos | TMA |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Threat Modeling |
| Autor | Subagente Threat Modeling (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Modelagem de ameaças, diagramas de fluxo de dados, fronteiras de confiança, princípios arquiteturais testáveis, isolamento multi-tenant, revisão de arquitetura e reconstrução da arquitetura real de sistemas existentes |
| Dependências | [padrao-modulos](../core/padrao-modulos.md), [gates](../core/gates.md), [risco-excecoes](../core/risco-excecoes.md), [evidencias-estados](../core/evidencias-estados.md), [autorizacao-mudancas](../core/autorizacao-mudancas.md), [modo-secure-build](../core/modo-secure-build.md), [modo-assess-harden](../core/modo-assess-harden.md), T02, T03, T04 |

## Sumário

1. [Objetivo e escopo](#1-objetivo-e-escopo)
2. [Ameaças e riscos cobertos](#2-ameaças-e-riscos-cobertos)
3. [Critérios de aplicabilidade](#3-critérios-de-aplicabilidade)
4. [Requisitos obrigatórios](#4-requisitos-obrigatórios)
5. [Recomendações condicionais](#5-recomendações-condicionais)
6. [Procedimentos passo a passo](#6-procedimentos-passo-a-passo)
7. [Ferramentas de verificação possíveis](#7-ferramentas-de-verificação-possíveis)
8. [Evidências esperadas](#8-evidências-esperadas)
9. [Critérios PASS/FAIL](#9-critérios-passfail)
10. [Exceções e escalonamento](#10-exceções-e-escalonamento)
11. [Riscos de implementação e rollback](#11-riscos-de-implementação-e-rollback)
12. [Exemplos seguros e anti-padrões](#12-exemplos-seguros-e-anti-padrões)
13. [Exemplo de atuação do agente](#13-exemplo-de-atuação-do-agente)
14. [Referências oficiais](#14-referências-oficiais)
15. [Relações com outros módulos](#15-relações-com-outros-módulos)
16. [Histórico de alterações](#16-histórico-de-alterações)

## 1. Objetivo e escopo

**Objetivo.** Tornar explícito, antes de construir (`SB`) ou antes de priorizar correções (`AH`), **o que se protege, de quem, por onde o ataque entra e quais decisões de desenho reduzem o dano**. O módulo transforma ameaças em requisitos rastreáveis (módulos e IDs), define princípios arquiteturais **testáveis** (não slogans) e mantém o modelo como artefato vivo.

**Cobre:**
- Modelagem de ameaças: STRIDE, PASTA, árvores de ataque, casos de abuso/mau uso e modelagem informada por MITRE ATT&CK; escolha do método por contexto e perfil.
- Elementos do modelo: inventário de ativos ([T02](../templates/T02-inventario-ativos.md)), diagrama de fluxo de dados (DFD), fronteiras de confiança, atores, pontos de entrada, premissas.
- Derivação de requisitos a partir de ameaças e registro de risco residual ([T03](../templates/T03-modelo-ameacas.md), [T04](../templates/T04-registro-riscos.md)).
- Princípios arquiteturais: Zero Trust, defesa em profundidade, compartimentalização, menor privilégio **no desenho**, *secure by default*, *fail secure*, redução de superfície, separação de ambientes, isolamento multi-tenant (*silo*/*pool*/*bridge*), padrões seguros (*gateway*, BFF, *token exchange*).
- Revisão de arquitetura, ADRs e gatilhos de atualização.
- `AH`: reconstrução da arquitetura **real** a partir de código, IaC e configuração, tratando divergências como achados.

**Não cobre (módulo dono):**
- Controle de identidade, MFA, sessões e modelo de autorização: M03. Contas privilegiadas e *insider risk* operacional: M04.
- Implementação de controles em código e lógica de negócio: M05; APIs e *gateways* (configuração e autorização por objeto): M06.
- Criptografia, chaves e segredos: M07; armazenamento e isolamento multi-tenant **no armazenamento**: M08.
- Segmentação, DNS, TLS e egress (implementação): M10; cloud, containers, Kubernetes e IaC (implementação e *scanning*): M11; separação de ambientes **no pipeline**: M12.
- Modelagem de ameaças de privacidade (LINDDUN): M16 (aqui apenas ponteiro). Ameaças específicas de LLM, agentes e MCP: M18 (aqui apenas ponteiro e ator).
- Pontuação de risco, severidades e exceções: `core/risco-excecoes.md`. Programa de testes: M20.

**Sistemas abrangidos:** aplicações web/mobile/desktop, APIs, SaaS multi-tenant, plataformas cloud, ambientes corporativos, sistemas com componentes de IA, IoT/embarcados (no nível de desenho). O módulo não promete eliminar ameaças: o modelo reduz incerteza, e o que ele não cobre deve ser declarado como premissa ou lacuna.

## 2. Ameaças e riscos cobertos

Esta tabela cobre os **riscos do próprio processo de modelagem e desenho** (o que dá errado quando não há modelo ou ele é ruim) e as classes de ameaça de arquitetura que o módulo previne.

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Ausência ou obsolescência do modelo | Nova integração com terceiro entra em produção sem revisar fluxos de dados; modelo de 2 anos atrás ignora o serviço | Ameaças não tratadas; requisitos faltantes descobertos em incidente | TMA-001, TMA-002, TMA-011, TMA-012 |
| Fronteira de confiança mal desenhada (STRIDE: *Spoofing*, *Elevation of Privilege*) | Serviço interno confia em cabeçalho de identidade enviado por qualquer chamador da rede | Falsificação de identidade, movimento lateral | TMA-003, TMA-006, TMA-008 |
| Confiança implícita por localização de rede | VPN/rede interna concede acesso amplo a painéis administrativos (ATT&CK: *Valid Accounts*, *Remote Services* para movimento lateral) | Comprometimento de um ponto vira comprometimento do ambiente | TMA-006, TMA-007 |
| Falha aberta (*fail open*) | Serviço de autorização indisponível faz o gateway liberar requisições | Bypass de autorização sob falha ou ataque de disponibilidade | TMA-008 |
| Padrões inseguros por omissão | Bucket, painel ou serviço novo nasce público/sem autenticação | Exposição de dados; superfície ampliada | TMA-009, TMA-010 |
| Vazamento entre tenants (STRIDE: *Information Disclosure*) | Consulta sem filtro de tenant em recurso compartilhado expõe dados de outro cliente | Violação de confidencialidade em escala; dano contratual e regulatório | TMA-013, TMA-C01 |
| Ambientes misturados | Credencial ou dado de produção usado em dev/teste; pipeline de dev com acesso à produção | Vazamento e alteração indevida em produção | TMA-010 |
| Atores esquecidos (insiders, fornecedores, agentes de IA, cadeia de suprimentos) | Modelo considera só "usuário malicioso externo"; MSP com acesso amplo não aparece | Vetor mais provável fica sem controle | TMA-004, TMA-005 |
| Dano em cascata por compartilhamento | Um segredo, conta ou banco compartilhado entre serviços de criticidade distinta | Raio de explosão (*blast radius*) grande | TMA-007 |
| Arquitetura documentada diverge da real (`AH`) | Diagrama oficial não mostra fila, *webhook* ou conta de serviço criada fora do processo | Falsa confiança; controles aplicados a ativos errados | TMA-014, TMA-015 |
| Mitigação planejada tratada como implementada | Modelo marca "autorização por tenant" como mitigada sem teste | Risco residual subestimado | TMA-016, TMA-017 |
| Decisões de desenho não rastreáveis | Exceção arquitetural aceita em chat; ninguém sabe por quê nem até quando | Dívida de segurança invisível | TMA-018 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo sistema novo ou existente com algum ativo a proteger. Em `SB`, o modelo é pré-requisito do gate `G1`; em `AH`, é produzido a partir do estado real antes da priorização.

**`NOT_APPLICABLE`** só com justificativa factual verificável. Exemplos aceitáveis:
- TMA-013 (isolamento multi-tenant): o sistema tem um único cliente/organização por instalação (*single-tenant* por implantação), confirmado por inspeção da arquitetura de implantação e do esquema de dados.
- TMA-006 (Zero Trust entre serviços): sistema de um único processo, sem comunicação de rede entre componentes além do cliente.
- "Sistema pequeno" ou "baixo risco" **não** justifica `NOT_APPLICABLE` do modelo; justifica profundidade `P1`.

**Profundidade por perfil** (o controle existe sempre; muda a formalidade):

| Aspecto | `P1` Essencial | `P2` Padrão | `P3` Elevado |
|---|---|---|---|
| Modelo | Leve: 1 página, DFD simples, principais ameaças (≥ 5), premissas | DFD com fronteiras de confiança, STRIDE por elemento/fronteira, rastreio ameaça → requisito → módulo | Modelo formal: PASTA ou equivalente, árvores de ataque para ativos críticos, ameaças mapeadas a técnicas ATT&CK |
| Revisão | Autorrevisão do arquiteto + checklist | Revisor independente (diferente do autor) | Segundo especialista de segurança, registro de revisão e aprovação em `G1` |
| Atualização | Gatilhos da TMA-012 + revisão anual (G7-9) | Gatilhos da TMA-012 + revisão semestral (G7-9, `gates.md` §11) | Gatilhos + revisão trimestral para sistemas críticos (G7-9) e após incidente relevante |
| ADRs | Lista de decisões de segurança com data e justificativa | ADR por decisão que mexe em fronteira, identidade, dados ou isolamento | ADR com alternativas, riscos e revisão independente |
| Rastreabilidade | Ameaça → controle | Ameaça → requisito → evidência | Idem + risco residual em T04 com dono e prazo |

Sem informação suficiente para o perfil, assumir `P2` e registrar a premissa ([triagem-perfis](../core/triagem-perfis.md)).

## 4. Requisitos obrigatórios

#### TMA-001 — Modelo de ameaças registrado antes do gate de arquitetura
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema novo (`SB`) ou existente (`AH`) com ativo a proteger; toda mudança de desenho que altere fronteiras, fluxos ou dados.
- **Requisito:** Produzir e versionar um modelo de ameaças no formato [T03](../templates/T03-modelo-ameacas.md) contendo escopo (ativos do T02 dentro e fora), perfil, premissas, DFD, atores, pontos de entrada, ameaças priorizadas e mitigação mapeada, antes da aprovação de `G1` (`SB`) ou antes da priorização (`AH`). A profundidade segue a tabela da seção 3; em `P1`, 1 página com no mínimo 5 ameaças priorizadas é suficiente.
- **Verificação:** ACT-1: localizar o T03 no repositório ou na pasta do projeto, conferir presença de cada seção e o vínculo com ativos do T02; comparar a data do modelo com a última mudança de desenho.
- **Evidência:** T03 versionado com data e autor (E1); lista de ativos do escopo coincidente com o T02 (E1).
- **PASS:** T03 existe, cobre todas as seções, referencia ativos do T02 e é anterior ou contemporâneo à aprovação do gate.
- **FAIL:** Não há modelo; ou o modelo existe sem DFD, atores ou ameaças priorizadas (PARTIAL quando faltar apenas uma seção e houver plano com prazo).
- **Gates:** G1, G2, G7
- **Referências:** NIST SP 800-218 (PW.1); OWASP Threat Modeling Cheat Sheet; Threat Modeling Manifesto

#### TMA-002 — Método de modelagem adequado ao perfil e cobertura sistemática
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo modelo de ameaças.
- **Requisito:** Declarar no T03 o método usado e a razão da escolha, e aplicá-lo de forma sistemática: STRIDE aplicado a cada elemento e fluxo do DFD que cruza fronteira de confiança (`P2`/`P3`) ou às principais fronteiras (`P1`); casos de abuso/mau uso para funções de negócio sensíveis (cadastro, pagamento, recuperação de conta, exportação de dados); em `P3`, processo PASTA ou equivalente com análise de impacto de negócio, árvores de ataque para cada ativo crítico e ameaças mapeadas a técnicas MITRE ATT&CK pelo nome. LINDDUN não é aplicado aqui: registrar ponteiro para M16 quando houver dados pessoais.
- **Verificação:** ACT-1: para uma amostra de 3 fluxos que cruzam fronteira, verificar que existe ao menos uma ameaça por categoria STRIDE aplicável ou justificativa de não aplicabilidade; em `P3`, verificar a presença de árvores de ataque e do mapeamento ATT&CK.
- **Evidência:** Tabela de ameaças do T03 com categoria, elemento e fluxo afetados (E1); registro da escolha do método (E1).
- **PASS:** Método declarado; os fluxos amostrados têm cobertura STRIDE ou justificativa; em `P3`, árvores de ataque e mapeamento ATT&CK presentes para ativos críticos.
- **FAIL:** Lista de ameaças genérica sem vínculo a elementos do DFD; método não declarado; `P3` sem árvores de ataque ou sem mapeamento ATT&CK (PARTIAL quando faltar apenas o mapeamento ATT&CK em ameaças de menor severidade).
- **Gates:** G1, G7
- **Referências:** Threat Modeling Manifesto; OWASP Threat Modeling Cheat Sheet; MITRE ATT&CK (Enterprise); NIST SP 800-30 Rev. 1

#### TMA-003 — DFD com fronteiras de confiança e fluxos de dados classificados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com mais de um componente, ou com clientes externos, terceiros ou armazenamento de dados.
- **Requisito:** Manter um DFD versionado (texto/diagrama como código, ou exportação de ferramenta de modelagem) que mostre processos, repositórios de dados, entidades externas, fluxos com protocolo e classificação dos dados trafegados, e fronteiras de confiança nomeadas (por exemplo internet/aplicação, aplicação/dados, aplicação/terceiro, ambiente de dev/produção, tenant/tenant). Em `P1`, aceita-se DFD simples de nível 0/1; em `P2`/`P3`, detalhar cada fronteira e cada fluxo que a cruza, incluindo filas, *webhooks*, *jobs* e pipelines.
- **Verificação:** ACT-1: abrir o DFD, contar fronteiras e fluxos; comparar uma amostra de 5 fluxos com a configuração ou o código (portas, endpoints, filas) e confirmar que existem no DFD.
- **Evidência:** Arquivo do DFD versionado com histórico (E1); registro da comparação com a configuração (E2).
- **PASS:** DFD versionado; todo fluxo que carrega dado classificado como confidencial ou superior e toda fronteira cruzada estão representados; amostra de 5 fluxos confere com a configuração.
- **FAIL:** Não há DFD, ou fluxos de dados sensíveis/terceiros ausentes; ou a amostra revela fluxo real inexistente no diagrama (PARTIAL quando faltar detalhe sem fluxo sensível omitido).
- **Gates:** G1, G2, G7
- **Referências:** OWASP Threat Modeling Cheat Sheet; Microsoft STRIDE/DFD guidance; NIST SP 800-207 (modelo lógico)

#### TMA-004 — Atores de ameaça completos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo modelo de ameaças.
- **Requisito:** Enumerar no T03 os atores com capacidade, acesso e motivação presumidos: usuário legítimo que erra, usuário malicioso, atacante externo sem credenciais, atacante com credencial roubada, *insider* (funcionário ou prestador com acesso legítimo), administrador, fornecedor/MSP com acesso, **agentes de IA e automações** que agem com credenciais próprias, comprometimento da cadeia de suprimentos (dependência, imagem, ação de CI) e outro tenant. Cada ator relevante deve aparecer em ao menos uma ameaça ou em justificativa de exclusão.
- **Verificação:** ACT-1: conferir que a lista inclui as classes acima (ou justificativa por classe ausente) e que insiders, fornecedores e agentes de IA aparecem em ameaças ou em casos de abuso.
- **Evidência:** Seção de atores do T03 com ameaças vinculadas (E1).
- **PASS:** Todas as classes de atores estão presentes ou excluídas com justificativa; insider, fornecedor e agente de IA têm ao menos uma ameaça (se o sistema tiver o ator).
- **FAIL:** Modelo considera apenas o atacante externo; atores presentes no sistema (ex.: agente de IA com acesso a ferramentas) ausentes do modelo.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-30 Rev. 1 (fontes de ameaça); MITRE ATT&CK (Initial Access, Supply Chain Compromise); OWASP Top 10 CI/CD Security Risks

#### TMA-005 — Inventário de ativos e pontos de entrada ligados ao modelo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo modelo de ameaças.
- **Requisito:** Basear o modelo no inventário [T02](../templates/T02-inventario-ativos.md) (ativos, dados com classificação, fluxos `FD-`, identidades `ID-`) e listar explicitamente os pontos de entrada: endpoints públicos e internos, consoles administrativos, filas e *webhooks* receptores, *uploads*, pipelines e *runners*, contas de serviço, integrações de terceiros, interfaces de agentes de IA (*prompts*, ferramentas). Cada ameaça aponta o ativo (`A-NNN`) afetado. A responsabilidade organizacional pelo inventário pertence a M01; este requisito exige apenas o vínculo entre modelo e inventário.
- **Verificação:** ACT-1: escolher 5 ameaças e verificar que o ativo existe no T02; comparar a lista de pontos de entrada com rotas/ingress/IaC disponíveis para leitura.
- **Evidência:** T03 e T02 com IDs cruzados (E1); comparação dos pontos de entrada com a configuração (E2).
- **PASS:** Toda ameaça aponta ativo existente; os pontos de entrada da amostra constam no modelo.
- **FAIL:** Ameaças sem ativo; ponto de entrada acessível da internet ausente do modelo (PARTIAL quando o ponto ausente for interno e de baixo impacto).
- **Gates:** G1, G2
- **Referências:** NIST SP 800-30 Rev. 1; CIS Controls v8.1 (1, 2); OWASP Attack Surface Analysis Cheat Sheet

#### TMA-006 — Zero Trust aplicado ao desenho: nenhuma confiança por localização de rede
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com comunicação entre componentes, serviços, usuários e dados; em `P1` aplica-se à fronteira usuário/aplicação e às interfaces administrativas.
- **Requisito:** Projetar de modo que cada requisição a recurso protegido seja autenticada e autorizada por si mesma, no ponto de aplicação, independentemente de origem de rede (rede interna, VPN ou *peering* não concedem acesso por si). Registrar no desenho: (a) qual componente decide e qual aplica a política de acesso para cada recurso; (b) que identidade (usuário, workload, dispositivo quando exigido) é verificada; (c) que sinal de contexto é usado em `P3` (postura do dispositivo, risco). Interfaces administrativas e de gestão não são expostas sem autenticação forte e passam por ponto de aplicação distinto do plano de dados.
- **Verificação:** ACT-1: ler DFD e configuração e listar os componentes que aceitam chamadas sem autenticar o chamador; ACT-3 (com T12, em homologação): de um segmento interno de teste, chamar um serviço interno sem credencial e confirmar recusa (teste negativo).
- **Evidência:** Matriz recurso × ponto de decisão/aplicação × identidade verificada (E1/E2); registro do teste negativo (E3 em `P2`/`P3`).
- **PASS:** Todo recurso protegido tem ponto de aplicação que exige identidade verificada e, em `P2`/`P3`, o teste negativo de chamada interna sem credencial foi recusado (E3); em `P1`, E2 com a limitação registrada.
- **FAIL:** Serviço ou console confia em origem de rede, cabeçalho de identidade não verificado ou "rede interna"; chamada interna sem credencial é aceita. Com `EXC-` vigente (ex.: componente legado, com prazo) o estado permanece `FAIL` (ver core); o gate pode ser `APROVADO COM EXCEÇÕES`.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-207; CISA Zero Trust Maturity Model v2.0; NIST SP 800-53 Rev. 5 (AC-3, AC-4)

#### TMA-007 — Defesa em profundidade, compartimentalização e menor privilégio no desenho
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema; a granularidade cresce com o perfil.
- **Requisito:** Para cada ameaça Alto/Crítico do modelo, indicar no mínimo duas camadas de controle independentes (por exemplo: validação + autorização + limitação de dano) e o **raio de explosão** esperado se a primeira camada falhar. Compartimentalizar por criticidade e função (contas, redes lógicas, bancos, segredos e identidades de workload separados entre componentes de criticidade distinta; nenhum segredo ou credencial compartilhado entre serviços independentes). Definir no desenho o conjunto mínimo de permissões de cada identidade de componente (menor privilégio), sem curingas (`*`) em ação e recurso sem justificativa registrada.
- **Verificação:** ACT-1: para 3 ameaças Alto/Crítico, verificar as camadas listadas e conferir na configuração/IaC que ambas existem; inspecionar políticas de identidade de componentes e listar curingas e credenciais compartilhadas.
- **Evidência:** Coluna de camadas de controle e raio de explosão no T03 (E1); inspeção de políticas/IaC redigida (E2).
- **PASS:** Ameaças Alto/Crítico amostradas têm ≥ 2 camadas independentes implementadas conforme inspeção; nenhuma credencial compartilhada entre serviços independentes (nem entre componentes de criticidade distinta); curingas apenas com justificativa.
- **FAIL:** Ameaça Alto/Crítico depende de um único controle; credencial compartilhada entre serviços independentes; identidade de componente com permissões administrativas amplas sem justificativa (PARTIAL quando a segunda camada estiver planejada com prazo e a primeira verificada).
- **Gates:** G1, G4, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-6, SC-7); NIST SP 800-207; CIS Controls v8.1 (3, 6, 13)

#### TMA-008 — Falha segura (*fail secure*) definida e testada nos pontos de decisão
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Componentes que decidem autenticação, autorização, validação de entrada, limitação de uso, verificação de assinatura/certificado ou acesso a segredos.
- **Requisito:** Definir no desenho o comportamento sob falha de cada ponto de decisão: ao falhar, expirar tempo ou receber dado malformado, o componente nega acesso (ou degrada para modo restrito somente leitura declarado) e registra o evento; é proibido liberar por padrão. Exceções de disponibilidade (*fail open*) por motivo de negócio exigem ADR e exceção ([T10](../templates/T10-registro-excecoes.md)). Incluir cenário de falha no modelo para cada ponto de decisão crítico.
- **Verificação:** ACT-1: ler código/configuração dos pontos de decisão e listar o tratamento de exceção, tempo-limite e valor padrão; ACT-3 (com T12, em homologação): derrubar ou tornar indisponível o serviço de decisão de teste e confirmar que a requisição protegida é negada.
- **Evidência:** Tabela de pontos de decisão × comportamento sob falha (E1/E2); registro do teste de indisponibilidade (E3 em `P2`/`P3`).
- **PASS:** Todos os pontos de decisão críticos negam sob falha, e o teste de indisponibilidade na homologação confirmou a negação.
- **FAIL:** Algum ponto crítico libera acesso sob falha, erro ou tempo esgotado, sem ADR e exceção aprovados.
- **Gates:** G1, G2, G5
- **Referências:** NIST SP 800-53 Rev. 5 (SC-24); OWASP ASVS 5.0 (Error Handling, Authorization); Saltzer e Schroeder, *fail-safe defaults*

#### TMA-009 — Seguro por padrão e redução de superfície
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo componente novo, template, módulo de IaC e configuração padrão fornecida a equipes ou clientes.
- **Requisito:** Definir no desenho que a configuração padrão de cada componente é a mais restritiva viável: sem exposição pública, sem credenciais padrão, autenticação exigida, recursos opcionais e portas/rotas/depuração desligados, criptografia habilitada. Cada ponto de entrada (TMA-005) deve ter justificativa de negócio; pontos de entrada, funcionalidades e dependências sem uso são removidos ou desligados. Qualquer abertura exige decisão explícita registrada.
- **Verificação:** ACT-1: instanciar mentalmente ou ler o template/IaC/valores padrão e listar exposições públicas, portas, rotas de depuração e credenciais padrão; ACT-3 (com T12, em ambiente de teste): subir o componente com configuração padrão e listar portas abertas.
- **Evidência:** Inspeção da configuração padrão (E2); lista de pontos de entrada com justificativa (E1).
- **PASS:** A configuração padrão não expõe nada publicamente nem usa credenciais padrão; cada ponto de entrada tem justificativa; recursos sem uso estão desligados.
- **FAIL:** Padrão público, sem autenticação ou com credencial padrão; ponto de entrada sem dono ou justificativa (PARTIAL quando houver exposição desnecessária de baixo impacto com plano de remoção).
- **Gates:** G1, G2, G4
- **Referências:** CISA Secure by Design principles; NIST SP 800-53 Rev. 5 (CM-6, CM-7); CIS Controls v8.1 (4, 12)

#### TMA-010 — Separação de ambientes no desenho
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com mais de um ambiente (dev, teste, homologação, produção) ou com pipeline de entrega.
- **Requisito:** Projetar a separação de ambientes como princípio de desenho e registrá-la no T03/ADR: ambientes e fronteira de confiança dev/produção declarados, identidades e chaves distintas por ambiente, nenhuma identidade de dev/teste com permissão em produção, dados reais de produção fora de ambientes inferiores e rede de produção sem rota para dev. Em `P1` com ambiente único, registrar a premissa e como o ambiente local/dev se separa dos dados reais. Este módulo é dono do desenho; a verificação das credenciais e identidades por ambiente pertence a M12 (DSO-015), os dados de produção fora de produção a M07 (DAT-015; dados de teste em M20/M16) e a segmentação de rede a M10.
- **Verificação:** ACT-1: ler o T03/ADR e a matriz ambiente × identidade × rede declarada (IaC, configuração) e confirmar que o desenho prevê cada separação; o resultado técnico da verificação é o de DSO-015 e DAT-015, sem repetir seus testes.
- **Evidência:** Seção de separação de ambientes no T03/ADR com matriz ambiente × identidade × rede (E1); referência aos resultados de DSO-015 e DAT-015 (E2).
- **PASS:** Separação de ambientes projetada e registrada no T03/ADR, com referência aos requisitos verificadores.
- **FAIL:** Desenho sem separação entre produção e demais ambientes (identidade, credencial ou rota comum prevista no desenho).
- **Gates:** G1, G4, G6
- **Referências:** NIST SP 800-218 (PO.5); NIST SP 800-53 Rev. 5 (SC-7, CM-2); OWASP ASVS 5.0 (Architecture)

#### TMA-011 — Derivação de requisitos e tratamento de cada ameaça priorizada
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo T03.
- **Requisito:** Classificar cada ameaça por impacto × probabilidade conforme [risco-excecoes](../core/risco-excecoes.md#2-método-de-pontuação) e vincular a mitigação a módulo e tema (e ID de requisito quando existir); proibido inventar ID; se o ID não existir, citar módulo e tema. Toda ameaça `Alto`/`Crítico` deve ter ao menos uma mitigação vinculada ou um risco `R-NNN` registrado no [T04](../templates/T04-registro-riscos.md) com dono e tratamento. As mitigações apenas planejadas permanecem `NOT_TESTED` (ver TMA-016).
- **Verificação:** ACT-1: filtrar ameaças Alto/Crítico do T03 e verificar mitigação vinculada ou `R-NNN` existente no T04; conferir que IDs citados existem.
- **Evidência:** T03 com coluna de mitigação preenchida (E1); T04 com riscos correspondentes (E1).
- **PASS:** 100% das ameaças Alto/Crítico têm mitigação vinculada ou risco registrado com dono; IDs de requisitos citados existem.
- **FAIL:** Ameaça Alto/Crítico sem mitigação nem risco; ID de requisito inexistente citado (citar apenas módulo e tema quando o ID ainda não existe é conforme).
- **Gates:** G1, G2
- **Referências:** NIST SP 800-30 Rev. 1; NIST SP 800-218 (PW.1); OWASP Threat Modeling Cheat Sheet

#### TMA-012 — Modelo vivo: gatilhos de atualização e revisão periódica
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com modelo de ameaças em vigor.
- **Requisito:** Definir no T03 os gatilhos de atualização e atualizar o modelo (com nova data e autor) quando ocorrer qualquer um: nova fronteira de confiança ou ponto de entrada; novo fluxo de dado sensível; nova integração de terceiro ou fornecedor com acesso; mudança de identidade/autenticação; mudança de modelo de tenancy; novo componente de IA/agente ou ferramenta; migração de cloud/região; incidente relevante; nova técnica ATT&CK aplicável a um ativo crítico; vulnerabilidade explorada ativamente em componente-chave. O PR (`G2`) que cumpre um gatilho deve referenciar a atualização do T03 ou justificar que não é necessária. A revisão periódica do T03 integra a reavaliação G7-9 ([gates.md](../core/gates.md) §11): `P1` anual, `P2` semestral, `P3` trimestral para sistemas críticos; em `P1` sem mudanças, a revisão anual continua obrigatória.
- **Verificação:** ACT-1: para 3 mudanças recentes de arquitetura (PRs, IaC, ADRs), verificar se o T03 foi atualizado ou se houve justificativa; conferir a data da última revisão periódica.
- **Evidência:** Histórico do T03 versionado e referências em PRs/ADRs (E1).
- **PASS:** Gatilhos definidos; as 3 mudanças amostradas têm atualização ou justificativa; a revisão periódica está dentro do prazo do perfil.
- **FAIL:** Mudança que cumpre gatilho sem atualização do modelo; revisão periódica vencida há mais de um ciclo; gatilhos não definidos. PARTIAL quando vencida por menos de um ciclo.
- **Gates:** G2, G7
- **Referências:** Threat Modeling Manifesto; NIST SP 800-218 (PW.1); OWASP SAMM (Threat Assessment)

#### TMA-013 — Isolamento multi-tenant projetado e verificável
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas que atendem mais de um cliente/organização sobre infraestrutura, aplicação ou dados compartilhados. `NOT_APPLICABLE` se cada cliente tem implantação dedicada sem componente compartilhado (ver seção 3).
- **Requisito:** Registrar o modelo de isolamento por camada (*silo*, *pool* ou *bridge* para computação, dados, rede, chaves e identidade) e o identificador de tenant que atravessa a arquitetura; exigir que a decisão de acesso use o tenant derivado da identidade autenticada, nunca de parâmetro controlado pelo cliente; projetar a recusa de acesso entre tenants como 404 (padrão do pacote; ver M03 IAM-014 e M06 API-005) e registro de evento (`authz.denied`) no ponto de aplicação; incluir "tenant A acessa tenant B" como ameaça de toda entidade que tem `tenant_id`. Este módulo é dono do desenho do isolamento por camada; o requisito de tenant derivado da identidade tem como dono M03 (IAM-014), a aplicação em *endpoints* é de M06 (API-005) e o armazenamento de M08. A evidência dos testes de IAM-014/API-005 pode ser reutilizada aqui.
- **Verificação:** ACT-1: revisar DFD e esquema para localizar toda entidade e consulta sem escopo de tenant; ACT-3 (com T12, em homologação, com dois tenants de teste): tentar ler, alterar e listar recursos do tenant B com credenciais do tenant A e confirmar recusa em cada operação.
- **Evidência:** Descrição do modelo de isolamento por camada no T03/ADR (E1); lista de entidades com escopo de tenant (E2); registro do teste negativo entre tenants (E3).
- **PASS:** Modelo de isolamento definido por camada; todas as entidades de tenant têm escopo imposto no servidor; teste entre tenants recusado em leitura, alteração e listagem.
- **FAIL:** Qualquer acesso entre tenants bem-sucedido (severidade pontuada pelo core; ver seção 9); tenant derivado de entrada do cliente; entidade com `tenant_id` sem imposição no servidor. Teste negativo não executado: `NOT_TESTED` (critério comportamental).
- **Gates:** G1, G5, G7
- **Referências:** AWS SaaS Lens (isolation models, silo/pool/bridge); OWASP ASVS 5.0 (Authorization); NIST SP 800-53 Rev. 5 (SC-4, AC-4); CSA Cloud Controls Matrix v4

#### TMA-014 — Reconstruir a arquitetura real (`AH`) a partir de fontes técnicas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Modo `AH`, ou `SB` que toca partes existentes, quando houver código, IaC ou configuração acessíveis para leitura.
- **Requisito:** Antes de confiar em diagramas ou documentação, derivar o DFD "como construído" a partir de evidência técnica: código e manifestos (rotas, clientes HTTP, consumidores de fila, jobs), IaC e configuração (redes, *ingress*, grupos de segurança, políticas de identidade, regras de DNS), pipeline (destinos de deploy) e, quando autorizado, inventário passivo de configuração de nuvem (ACT-2). Marcar cada elemento com a fonte (`arquivo:linha`, recurso, export) e a confiança (`Alta` quando a configuração ou o código lido é confirmado no ambiente por ACT-2 autorizado; `Média` quando lido apenas de config/código ou documentação, sem reprodução, conforme core §5; `Baixa` de relato). Elementos não verificáveis permanecem como hipótese (`NOT_TESTED`) e lacuna declarada.
- **Verificação:** ACT-1: para uma amostra de 10 elementos (componentes/fluxos) do DFD reconstruído, verificar que cada um possui fonte técnica citada; ACT-2 (somente leitura e com autorização do proprietário): confrontar o inventário de recursos da nuvem com o DFD.
- **Evidência:** DFD reconstruído com tabela elemento × fonte × confiança (E2); inventário exportado e redigido, quando autorizado (E2).
- **PASS:** Todo elemento da amostra cita fonte técnica; lacunas declaradas explicitamente.
- **FAIL:** DFD copiado da documentação sem confronto técnico; elementos sem fonte e tratados como fatos Sem acesso às fontes: `BLOCKED`, com o que o removeria.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-115; CIS Controls v8.1 (1, 2); OWASP Application Security Verification Standard 5.0 (Architecture)

#### TMA-015 — Divergências entre arquitetura documentada e real viram achados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Modo `AH` quando existir documentação de arquitetura ou DFD anterior.
- **Requisito:** Comparar o DFD reconstruído (TMA-014) com a documentação e registrar cada divergência como achado `F-NNN` ([T05](../templates/T05-relatorio-auditoria.md)) com severidade e confiança: componente ou fluxo real ausente da documentação, fronteira documentada que não existe, exposição pública não documentada, identidade ou conta de serviço não inventariada, dependência de terceiro não listada. Atualizar o T02 e o T03 com a arquitetura real. Divergência que envolva exposição de dado sensível é escalada ao responsável do sistema imediatamente quando houver exposição ativa ou severidade estimada Alto/Crítico (core §4), e nos demais casos em até 1 dia útil.
- **Verificação:** ACT-1: produzir a tabela de diferenças entre documentação e DFD reconstruído e conferir que cada linha tem `F-NNN`; verificar a atualização do T02/T03.
- **Evidência:** Tabela de divergências com `F-NNN` (E2); T02/T03 atualizados (E1).
- **PASS:** Toda divergência confirmada tem achado registrado; o modelo e o inventário refletem a arquitetura real.
- **FAIL:** Divergência confirmada sem achado; modelo mantém o desenho documentado que não corresponde ao real (PARTIAL quando a divergência foi registrada como hipótese de confiança `Baixa` pendente de verificação).
- **Gates:** G1, G7
- **Referências:** NIST SP 800-30 Rev. 1; NIST SP 800-53 Rev. 5 (CM-2, CM-8); CIS Controls v8.1 (1, 2)

#### TMA-016 — Estado honesto das mitigações e verificação por ameaça
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo T03 com mitigações listadas.
- **Requisito:** Registrar para cada mitigação de ameaça `Alto`/`Crítico` o estado canônico (`PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `BLOCKED`) e a força da evidência ([evidencias-estados](../core/evidencias-estados.md)); mitigação apenas planejada ou documentada é `NOT_TESTED`. Em `P2`/`P3`, controles de comportamento (autorização, isolamento de rede/tenant, negação sob falha) exigem evidência `E3` (teste positivo e negativo) para `PASS`. Verificações ativas seguem [autorizacao-mudancas](../core/autorizacao-mudancas.md) (`ACT-3` com T12).
- **Verificação:** ACT-1: percorrer as ameaças Alto/Crítico e verificar o estado e a evidência de cada mitigação; rejeitar `PASS` baseado em `E0`/`E1` para controle comportamental em `P2`/`P3`.
- **Evidência:** Colunas de estado e evidência no T03 e referências a EV-NNN no [T11](../templates/T11-relatorio-evidencias.md) (E1).
- **PASS:** Toda mitigação de ameaça Alto/Crítico tem estado e evidência compatíveis com a força exigida.
- **FAIL:** `PASS` atribuído sem evidência suficiente; mitigação planejada marcada como implementada.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-30 Rev. 1; NIST SP 800-115; OWASP ASVS 5.0 (Verification levels)

#### TMA-017 — Risco residual registrado com dono e prazo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda ameaça cuja mitigação seja parcial, ausente, ou cuja severidade residual permaneça `Médio` ou superior.
- **Requisito:** Registrar todo risco residual `Médio` ou superior (ameaças `Alto`/`Crítico` obrigatoriamente) no [T04](../templates/T04-registro-riscos.md) (`R-NNN`) com severidade após mitigação, dono nomeado, tratamento (mitigar, transferir, aceitar, evitar) e prazo de revisão. Aceitação de risco residual exige a autoridade da tabela de [risco-excecoes](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco) §8 (a partir de `Alto`, o aceite por aprovação nomeada) e, se violar requisito obrigatório, exceção [T10](../templates/T10-registro-excecoes.md). O agente nunca aceita risco em nome do proprietário.
- **Verificação:** ACT-1: comparar ameaças Alto/Crítico do T03 com `R-NNN` do T04; verificar dono, prazo e aprovador nas aceitações.
- **Evidência:** T04 com `R-NNN` correspondentes e aprovação registrada (E1).
- **PASS:** Toda ameaça Alto/Crítico com risco residual tem `R-NNN` com dono, prazo e tratamento; aceitações têm aprovador.
- **FAIL:** Risco residual sem registro, sem dono ou aceito sem aprovação; exceção ausente para requisito obrigatório não atendido.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-30 Rev. 1; NIST CSF 2.0 (GV.RM, ID.RA); ISO/IEC 27005 (tratamento de risco)

#### TMA-018 — Revisão de arquitetura e ADRs de segurança
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda decisão de desenho que altere fronteira de confiança, identidade, tratamento de dados sensíveis, isolamento, exposição externa ou dependência crítica.
- **Requisito:** `P1`: lista de decisões de segurança com data e justificativa; `P2`/`P3`: registrar cada decisão em ADR completo (contexto, alternativas, decisão, consequências de segurança, riscos aceitos, data, autor e revisor) vinculado às ameaças do T03. Em `P2`/`P3`, um revisor independente (diferente do autor) revisa o ADR e o T03 antes de `G1` e antes de `G2` quando a mudança altera o desenho; em `P3`, o revisor é um segundo especialista de segurança. Revisar a arquitetura por lista de verificação mínima: fronteiras e fluxos, pontos de decisão e falha, compartimentalização, ambientes, tenancy, dependências e terceiros.
- **Verificação:** ACT-1: para 3 decisões recentes de desenho, verificar ADR com os campos exigidos, vínculo ao T03 e revisor distinto do autor (`P2`/`P3`).
- **Evidência:** ADRs versionados e registro de revisão (E1).
- **PASS:** Decisões amostradas têm ADR completo, vinculado ao T03, revisado por pessoa distinta do autor em `P2`/`P3` (segundo especialista em `P3`).
- **FAIL:** Decisão relevante sem ADR; revisor igual ao autor em `P2`/`P3`; ADR sem consequências de segurança (PARTIAL quando o ADR existir sem vínculo ao T03).
- **Gates:** G1, G2, G7
- **Referências:** NIST SP 800-218 (PW.1, PW.2); OWASP SAMM (Security Architecture); ADR (Nygard)

## 5. Recomendações condicionais

#### TMA-C01 — Escolha e ADR do modelo de tenancy (*silo*, *pool*, *bridge*)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: sistema multi-tenant (TMA-013 aplicável) com dados regulados, clientes corporativos com exigência contratual de isolamento, ou tenants de risco muito diferente.
- **Requisito:** Recomenda-se decidir por camada (computação, dados, chaves, rede) entre *silo* (recursos dedicados), *pool* (recursos compartilhados com isolamento lógico) e *bridge* (híbrido), com ADR que compare custo, raio de explosão, risco de vizinho ruidoso e capacidade de verificar isolamento. Em `P3`, recomenda-se *silo* ou chaves por tenant para dados de maior criticidade.
- **Verificação:** ACT-1: ler o ADR e conferir se a decisão cobre todas as camadas e vincula ameaças entre tenants do T03.
- **Evidência:** ADR de tenancy (E1).
- **PASS:** ADR cobre as camadas e justifica a escolha; ou decisão registrada de não adotar.
- **FAIL:** Gatilho presente sem ADR nem decisão registrada.
- **Gates:** G1, G2
- **Referências:** AWS SaaS Lens (isolation models); Microsoft Azure multitenant architecture guidance; Google Cloud multi-tenancy guidance

#### TMA-C02 — Padrões seguros de borda: *gateway*, BFF e *token exchange*
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: clientes de navegador ou móveis consumindo múltiplos serviços, ou cadeias de serviços que propagam identidade do usuário.
- **Requisito:** Recomenda-se adotar: *gateway* como ponto único de aplicação de políticas de borda (autenticação, limitação de uso, validação), sem substituir a autorização no serviço; BFF para manter *tokens* de longa duração fora do navegador; *token exchange* com escopo e audiência restritos ao propagar identidade entre serviços, em vez de repassar o *token* original. Decisão registrada em ADR. A configuração dos controles pertence a M06 e a M03.
- **Verificação:** ACT-1: verificar no DFD e na configuração que a autorização também ocorre nos serviços internos e que *tokens* repassados têm audiência restrita.
- **Evidência:** ADR e DFD atualizado (E1); inspeção da configuração (E2).
- **PASS:** Padrão adotado conforme ADR, ou decisão registrada de não adotar.
- **FAIL:** Gatilho presente com repasse do *token* original entre serviços sem restrição de audiência, e sem decisão registrada.
- **Gates:** G1, G2
- **Referências:** NIST SP 800-207; RFC 8693 (OAuth 2.0 Token Exchange); IETF OAuth 2.0 for Browser-Based Applications

#### TMA-C03 — Atores e fronteiras de IA no modelo (ponteiro para M18)
- **Nível:** CONDICIONAL
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Gatilho: o sistema contém LLM, agente, RAG, ferramentas/MCP ou executa código gerado por IA.
- **Requisito:** Recomenda-se incluir no DFD o modelo, as fontes de contexto não confiáveis, as ferramentas e as credenciais do agente como elementos com fronteira de confiança própria, e o agente de IA como ator no T03. A análise de ameaças específicas (injeção de *prompt*, excesso de agência, exfiltração via ferramentas, cadeia de suprimentos de modelos) segue M18.
- **Verificação:** ACT-1: conferir presença das fronteiras de IA no DFD e do ponteiro para M18 no T03.
- **Evidência:** DFD e T03 atualizados (E1).
- **PASS:** Fronteiras e ator de IA representados e remissão a M18 registrada.
- **FAIL:** Componente de IA em produção ausente do DFD.
- **Gates:** G1, G2
- **Referências:** OWASP Top 10 for LLM Applications 2026; MITRE ATLAS; NIST AI RMF

#### TMA-C04 — Encaminhar ameaças de privacidade para modelagem LINDDUN (M16)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: tratamento de dados pessoais além do básico de login, dados sensíveis ou perfilamento.
- **Requisito:** Recomenda-se marcar no DFD os fluxos e repositórios com dados pessoais e encaminhar a análise de ameaças de privacidade (LINDDUN) e RIPD/DPIA a M16, mantendo no T03 o vínculo entre as ameaças de segurança e as de privacidade.
- **Verificação:** ACT-1: conferir marcação de dados pessoais no DFD e a remissão a M16.
- **Evidência:** DFD com marcação e referência cruzada (E1).
- **PASS:** Marcação e remissão presentes, ou decisão registrada.
- **FAIL:** Dados pessoais sensíveis no escopo sem marcação nem encaminhamento.
- **Gates:** G1
- **Referências:** LINDDUN (KU Leuven); NIST Privacy Framework 1.0; LGPD (Lei 13.709/2018)

#### TMA-C05 — Modelo como código e verificação automatizada de regras de arquitetura
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: sistema com mudanças frequentes de arquitetura (várias por mês) ou muitos serviços.
- **Requisito:** Recomenda-se manter o modelo e o DFD como código no mesmo repositório (por exemplo pytm, Threagile ou diagramas como código) e gerar o diagrama/relatório no pipeline, com verificação automatizada de regras simples (fluxo sem criptografia cruzando fronteira, repositório de dados sem autenticação) e falha de PR quando o código alterar fronteiras sem atualizar o modelo.
- **Verificação:** ACT-1: verificar o arquivo de modelo e a configuração do pipeline; ACT-1: ler o resultado da execução do pipeline fornecido pela equipe; o teste de alterar um fluxo em *branch* de teste é feito pela equipe responsável (pelo agente, só ACT-3 com T12).
- **Evidência:** Arquivo do modelo e execução do pipeline redigida (E2).
- **PASS:** Modelo versionado e regra executada no pipeline, ou decisão registrada.
- **FAIL:** Gatilho presente com modelo desatualizado em relação ao código por mais de um ciclo de revisão.
- **Gates:** G2, G7
- **Referências:** OWASP pytm; Threagile; OWASP Threat Dragon

#### TMA-C06 — Avaliação de maturidade Zero Trust por pilares
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Gatilho: ambiente corporativo, órgão público ou setor regulado que adota Zero Trust como programa.
- **Requisito:** Recomenda-se avaliar a maturidade por pilares (identidade, dispositivos, redes, aplicações e cargas de trabalho, dados; transversais: visibilidade, automação, governança) conforme o CISA Zero Trust Maturity Model v2.0, registrar o estágio atual e o alvo, e vincular lacunas a riscos no T04. A pontuação é indicativa e não implica conformidade.
- **Verificação:** ACT-1: verificar o registro da avaliação por pilar com evidências de apoio e lacunas vinculadas a `R-NNN`.
- **Evidência:** Relatório de maturidade por pilar (E1).
- **PASS:** Avaliação realizada, datada e com lacunas rastreadas; ou decisão registrada.
- **FAIL:** Programa Zero Trust declarado sem avaliação nem plano.
- **Gates:** G1, G7
- **Referências:** CISA Zero Trust Maturity Model v2.0; NIST SP 800-207; NIST SP 1800-35

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Escopo e perfil.** Confirmar perfil e escopo registrados no G0 ([T01](../templates/T01-intake-projeto.md)); registrar premissas. Classe: ACT-0/ACT-1. Artefato: T03 seção 1.
2. **Inventário.** Listar ativos, dados classificados, fluxos e identidades. Classe: ACT-1. Artefato: [T02](../templates/T02-inventario-ativos.md).
3. **DFD.** Desenhar o DFD (diagrama como código preferido) com fronteiras de confiança e fluxos classificados (TMA-003). Classe: ACT-1. Artefato: DFD versionado no T03.
4. **Atores e entradas.** Enumerar atores e pontos de entrada (TMA-004, TMA-005). Classe: ACT-1. Artefato: T03 seção 3.
5. **Escolher o método.** `P1`: STRIDE enxuto nas fronteiras principais. `P2`: STRIDE por elemento/fronteira + casos de abuso. `P3`: PASTA ou equivalente, árvores de ataque, mapeamento ATT&CK (TMA-002). Classe: ACT-1. Artefato: T03 seções 4–5.
6. **Princípios de desenho.** Para cada fronteira e ponto de decisão, aplicar e registrar TMA-006 a TMA-010 (Zero Trust, camadas, *fail secure*, *secure by default*, ambientes, tenancy quando aplicável). Classe: ACT-0/ACT-1. Artefato: ADRs.
7. **Derivar requisitos.** Vincular cada ameaça a módulo/tema/ID de requisito; registrar ameaças sem mitigação como risco ([T04](../templates/T04-registro-riscos.md)) (TMA-011, TMA-017). Classe: ACT-1.
8. **Revisão independente.** `P2`/`P3`: revisor distinto do autor (segundo especialista em `P3`) revisa T03 e ADRs (TMA-018). Classe: ACT-1.
9. **⛔ PARE — aprovação de G1.** Aguardar a aprovação do aceite de riscos residuais pela autoridade da tabela de [risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco) §8 (o arquiteto/líder técnico aprova o ADR, não o aceite de risco) e prosseguir; o agente não aceita risco em nome do proprietário.
10. **Manter vivo.** Em cada PR que cumprir gatilho (TMA-012), propor a atualização de T03/ADR; em `G5`, planejar testes de abuso e negativos por ameaça ([T09](../templates/T09-plano-testes.md)); em `G7`, revisão periódica (TMA-012). Classe: ACT-0/ACT-1 (a alteração no repositório é feita pela equipe responsável).
11. **⛔ PARE — testes ativos.** Testes de isolamento entre tenants, negação sob falha e acesso interno sem credencial (ACT-3) só com T12 aprovado, em não produção e com contas de teste.

### 6.2 Assess & Harden

1. **Escopo e autorização.** Registrar G0; confirmar o direito de leitura do código, IaC e configuração. Classe: ACT-1. ⛔ PARE: sem autorização do proprietário, não executar nenhuma consulta a ambientes em execução (ACT-2).
2. **Coletar fontes técnicas.** Ler repositórios, manifestos, IaC, pipelines, regras de rede, políticas de identidade e DNS exportados. Classe: ACT-1. Artefato: lista de fontes (E2).
3. **Reconstruir o DFD real.** Derivar componentes, fluxos, fronteiras e identidades com fonte e confiança (TMA-014). Classe: ACT-1; ACT-2 somente leitura para inventário de recursos, com autorização registrada. Não ler a documentação como prova. Artefato: DFD "como construído".
4. **Comparar com a documentação.** Registrar divergências como `F-NNN` ([T05](../templates/T05-relatorio-auditoria.md)) com severidade e confiança (TMA-015). Divergência com exposição de dado sensível: escalar imediatamente ao responsável quando houver exposição ativa ou severidade estimada Alto/Crítico, e em até 1 dia útil nos demais casos; se houver sinal de comprometimento em curso, tratar como incidente suspeito: ⛔ PARE e acionar [T13](../templates/T13-registro-incidente.md).
5. **Modelar ameaças sobre o estado real.** Aplicar o método do perfil (TMA-002), cobrindo insiders, fornecedores, agentes de IA e cadeia de suprimentos (TMA-004). Artefatos: T03, T02 atualizados.
6. **Avaliar princípios arquiteturais.** Verificar TMA-006 a TMA-010 e TMA-013 contra a arquitetura real; registrar PASS/FAIL/PARTIAL/NOT_TESTED/BLOCKED com a força de evidência (TMA-016).
7. **Priorizar.** Atribuir severidade conforme [risco-excecoes](../core/risco-excecoes.md); registrar riscos em T04 e itens de remediação em [T06](../templates/T06-plano-remediacao.md) (REM-). Remediações de desenho têm custo e risco de rollback (seção 11).
8. **⛔ PARE — aprovação do plano.** Aguardar aprovação do plano de remediação. Mudanças em homologação (ACT-5) e produção (ACT-6) exigem [T07](../templates/T07-aprovacao-mudanca.md) e [T08](../templates/T08-plano-rollback.md).
9. **Verificar após correções.** Reexecutar os testes negativos (ACT-3, com T12, em não produção) e atualizar o estado; remover do modelo ameaças só quando houver evidência `E2`/`E3` suficiente.
10. **Entregar e agendar.** Entregar T03, T02, achados e plano; agendar revisão em `G7` (TMA-012).

## 7. Ferramentas de verificação possíveis

Ferramentas são exemplos sem endosso; verificar disponibilidade, licença e autorização antes de usar. O agente não instala nem executa nada fora do escopo autorizado.

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Modelagem gráfica de ameaças | OWASP Threat Dragon; Microsoft Threat Modeling Tool; IriusRisk (comercial) | ACT-1 | Geram DFD e ameaças sugeridas; as sugestões automáticas exigem triagem humana; avaliar se o formato exportado é versionável |
| Modelo como código | OWASP pytm; Threagile; diagramas como código (Mermaid, PlantUML, Structurizr DSL, Diagrams) | ACT-1 | Facilitam revisão em PR; regras embutidas cobrem apenas padrões conhecidos |
| Catálogos de ataque | MITRE ATT&CK (Navigator), CAPEC, CWE, MITRE ATLAS (IA), MITRE D3FEND (contramedidas) | ACT-0 / ACT-1 | Mapear pelo nome da técnica; versão do catálogo registrada no modelo |
| Reconstrução de arquitetura | Leitura de IaC (Terraform, CloudFormation, Bicep, Pulumi), manifestos Kubernetes, *ingress*/regras de rede; grafos de recursos de CSPM; `grep` de rotas e clientes HTTP | ACT-1 / ACT-2 | Consultas somente leitura; export redigido; cobertura depende dos acessos concedidos |
| Análise de IaC e regras de arquitetura | Checkov, KICS, tfsec/Trivy config, OPA/Conftest, regras de arquitetura em código (ArchUnit, Semgrep) | ACT-2 | Detectam padrões inseguros (exposição pública, curingas), não validam a lógica do modelo |
| Testes negativos de isolamento | Contas de teste de dois tenants; coleções de testes de API automatizadas; testes de integração | ACT-3 | Somente com T12, em não produção e com dados fictícios |
| ADRs e revisão | Repositório de ADRs (MADR/Nygard), modelos de PR | ACT-1 | Registro obrigatório de revisor distinto em `P2`/`P3` |
| Maturidade Zero Trust | Planilhas/avaliações do CISA ZTMM v2.0 | ACT-1 | Pontuação indicativa; não implica conformidade |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| T03 versionado (escopo, DFD, atores, ameaças, mitigações) | E1 | Arquivo no repositório, com histórico e revisor | Sem *payloads*, segredos ou dados pessoais reais; cenários por intenção e sinal esperado |
| T02 com IDs cruzados ao T03 | E1 | Inventário versionado | Redigir nomes de hosts internos sensíveis se o relatório for externo |
| DFD "como construído" com fonte e confiança por elemento (`AH`) | E2 | Tabela elemento × fonte × confiança | Não colar configurações com segredos; citar `arquivo:linha` |
| Tabela de divergências com `F-NNN` | E2 | Comparação DFD real × documentação | Descrever a exposição sem expor valores de credenciais |
| Matriz recurso × ponto de decisão/aplicação (Zero Trust) | E2 | Leitura de políticas e configuração | Anonimizar identificadores de contas |
| Registro do teste negativo (interno sem credencial, fail secure, entre tenants) | E3 | Execução com T12, em não produção, com dois tenants/contas de teste | Dados fictícios; registrar data, ambiente, resultado e ID de EV |
| ADRs com revisor | E1 | Repositório de ADRs | Evitar detalhes que revelem vulnerabilidades não corrigidas em documentos amplamente compartilhados |
| T04 com riscos residuais | E1 | Registro de riscos com dono e prazo | Classificar a confidencialidade do registro |
| Registro de revisão periódica (`G7`) | E1 | Data, revisor, gatilhos avaliados | Nenhuma |

## 9. Critérios PASS/FAIL

**Regra de agregação do domínio TMA:** decisão do domínio e do gate somente nos termos de [evidencias-estados](../core/evidencias-estados.md) §9.3 e do algoritmo de [gates.md](../core/gates.md) §2; este módulo não os redefine. TMA-001, TMA-003, TMA-006, TMA-011 e TMA-013 são os requisitos de maior impacto para `G1` (orientação). Reportar a contagem por estado; `BLOCKED` exige o registro do desbloqueio necessário.

Falhas que **tipicamente** são `Crítico` ou `Alto` neste domínio (orientação, não substituto da pontuação de [risco-excecoes](../core/risco-excecoes.md)):
- Acesso entre tenants bem-sucedido em teste: pontuar pelo core; RC-7 impõe Impacto ≥ 3 (4 em escala); tipicamente Alto ou Crítico, conforme dado e escala.
- Serviço de decisão de acesso que libera sob falha (*fail open*) em sistema de produção (Alto).
- Console administrativo ou serviço interno que confia em origem de rede sem autenticar (Alto; Crítico se expõe dados sensíveis ou controle total).
- Identidade ou credencial compartilhada entre produção e demais ambientes (Alto).
- Ausência total de modelo de ameaças em `P2`/`P3` (Alto; não excepcionável em `G1`).
- Divergência real/documentada que oculta exposição pública de dado sensível (Alto ou Crítico, conforme o dado).
- Ameaça `Crítico` sem mitigação nem risco registrado (Alto, por falha de processo).

## 10. Exceções e escalonamento

**Pode ser excepcionado (T10, com controle compensatório e prazo):**
- Componente legado sem autenticação interna (TMA-006) até a migração: compensar com isolamento de rede/segmentação estrita, monitoração, e prazo de remoção.
- *Fail open* por requisito de disponibilidade (TMA-008): ADR com análise de impacto, alerta imediato, janela de tempo limitada e aprovação do dono do risco.
- Segunda camada de controle ausente (TMA-007): compensar com monitoramento e detecção do evento de falha da primeira camada.
- Revisão independente em `P2` por equipe de uma pessoa (TMA-018): revisão externa ou assíncrona por par de outro time, com registro.

**Não pode ser excepcionado:** ausência total de modelo de ameaças em `P2`/`P3` ([gates](../core/gates.md) G1); acesso entre tenants confirmado sem plano de correção imediato; credenciais de produção em ambientes inferiores com acesso de terceiros; teste ativo sem autorização (T12); agente aceitar risco em nome do proprietário.

**Quem aprova (papéis):** autoridade mínima de aceite e de exceção: tabela de [risco-excecoes.md](../core/risco-excecoes.md#8-opções-de-tratamento-de-risco) §8 (por severidade residual e perfil). Este módulo acrescenta: arquiteto/líder técnico aprova ADRs e o T03, não o aceite de risco; *fail open* (TMA-008) exige, além do ADR, a autoridade do §8 para a severidade residual; exceções que afetem fronteiras de confiança em `P3` exigem também a liderança de segurança.

**Escalonar** ao responsável do sistema imediatamente quando houver exposição ativa ou severidade estimada Alto/Crítico, e em até 1 dia útil nos demais casos de divergência real/documentada com exposição de dado sensível; **imediatamente** (⛔ PARE e [T13](../templates/T13-registro-incidente.md)) diante de sinais de comprometimento em curso encontrados durante a reconstrução.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Passar a exigir autenticação entre serviços internos (Zero Trust) | Quebra de chamadas legítimas; latência | Modo de monitoramento antes de aplicar; migrar serviço a serviço; lista de chamadores observada | Reverter a política para o modo anterior por serviço, com T08, mantendo o registro do alerta |
| Mudar *fail open* para *fail secure* | Indisponibilidade quando o serviço de decisão falha | Testar degradação em homologação; definir modo restrito de leitura; alerta | Reativar comportamento anterior só com exceção aprovada e prazo |
| Separar credenciais e identidades por ambiente/serviço | Falhas de deploy por permissões ausentes | Mapear permissões usadas antes; criar a nova identidade em paralelo; trocar gradualmente | Voltar à identidade anterior até concluir, depois revogar |
| Introduzir escopo de tenant em consultas e *cache* | Resultado incorreto, regressão de desempenho, perda de dados visíveis | Testes com dois tenants; implantação progressiva; revisão de índices | Desligar a camada nova por *feature flag*; restaurar versão anterior |
| Migrar de *pool* para *silo* (ou chaves por tenant) | Migração de dados; custo; janela longa | Plano de migração por tenant; verificação pós-migração; T07/T08 | Manter origem até validação; reverter roteamento do tenant |
| Remover/desligar pontos de entrada sem uso | Uso oculto por integração desconhecida | Observar tráfego antes; aviso a donos; desligar por etapas | Reativar o ponto desligado a partir do registro de configuração |
| Segmentar e remover acesso amplo decorrente do desenho | Perda de acesso de equipes; incidentes de suporte | Janela acordada; contato de plantão; verificação de dependências | Restaurar regra anterior temporária com prazo e aprovação |
| Atualizar o modelo como código no pipeline | Falsos positivos bloqueiam PRs | Iniciar em modo de aviso; calibrar regras | Desativar a regra bloqueante e manter como aviso |

Toda mudança em homologação ou produção segue [autorizacao-mudancas](../core/autorizacao-mudancas.md) (ACT-5/ACT-6).

## 12. Exemplos seguros e anti-padrões

| Faça | Não faça |
|---|---|
| Derivar o tenant da identidade autenticada no servidor e recusar com 404 + evento `authz.denied` | Aceitar `tenant_id` enviado pelo cliente no corpo ou na URL como fonte de verdade |
| Negar acesso quando o serviço de autorização falha (*fail secure*) | `try { authorize() } catch { allow }` ou valor padrão "permitido" em tempo esgotado |
| Autenticar e autorizar cada chamada serviço-a-serviço, mesmo na rede interna | "Está na VPN/rede interna, então é confiável" |
| Uma identidade de workload por serviço, com permissões mínimas, por ambiente | Uma conta de serviço compartilhada com permissão de administrador em todos os ambientes |
| Reconstruir o DFD a partir de IaC/configuração e comparar com a documentação | Copiar o diagrama oficial para o T03 sem verificar |
| Marcar mitigação planejada como `NOT_TESTED` | Marcar `PASS` porque "o desenho prevê" |
| Registrar risco residual com dono e prazo | "Risco aceito" em conversa sem registro |

Exemplo de DFD como código (Mermaid, fictício) com fronteiras:

```mermaid
flowchart LR
  U[Usuário] -->|HTTPS FD-1 dado: credencial| GW[Gateway]
  subgraph FT1[Fronteira FT-1: internet/aplicação]
    GW
  end
  GW -->|mTLS FD-2 dado: pedido| API[API de pedidos]
  subgraph FT2[Fronteira FT-2: aplicação/dados]
    API -->|TLS FD-3 escopo tenant_id| DB[(Banco de pedidos)]
  end
  API -->|HTTPS FD-4 dado: pagamento via token| PSP[Provedor de pagamento example.com]
```

Exemplo de linha de ameaça no T03 (fictícia):

```text
TH-007 | Information Disclosure / ATT&CK: Valid Accounts | Usuário do tenant A lista pedidos do tenant B alterando o identificador na requisição | A-004 | Impacto 4 | Prob. 2 | Alto | M02 TMA-013; M06 autorização por objeto (tema) | NOT_TESTED | R-012
```

Exemplo de decisão `fail secure` em pseudo-configuração:

```yaml
authz:
  on_decision_error: deny       # nunca "allow"
  on_timeout: deny
  log_event: authz.denied
```

## 13. Exemplo de atuação do agente

Contexto: pedido de revisão de um SaaS existente (`AH`), perfil assumido `P2`, com autorização de leitura de repositório e IaC (G0 registrado); sem autorização para consultar a nuvem.

> **Usuário:** Revise a arquitetura do nosso SaaS de pedidos. O diagrama está na wiki.
>
> **Agente:** Triagem: `AH`, perfil `P2` (premissa: clientes B2B, dados pessoais básicos; confirmar). Escopo: leitura (ACT-1) do repositório e IaC. Não consultarei ambientes em execução sem autorização. Vou reconstruir o DFD pelo código e IaC e usar o diagrama da wiki apenas como hipótese (confiança Média).
>
> **Agente (resultado parcial):** Reconstruí 14 elementos e 11 fluxos com fonte (`arquivo:linha`). Divergências: (1) `F-001` (Alto, confiança Média: lido do IaC, sem reprodução; confirmar no ambiente com ACT-2 autorizado): o IaC expõe um serviço de relatórios com *ingress* público e sem autenticação; ele não consta no diagrama. (2) `F-002` (Médio, Alta): fila de eventos consumida por um serviço de terceiro, ausente no inventário. (3) `F-003` (Médio, Média): a mesma conta de serviço aparece em dev e produção no pipeline.
>
> | Requisito | Estado | Evidência |
> |---|---|---|
> | TMA-003 DFD com fronteiras | `FAIL` | E2 (o diagrama oficial omite serviço real, `F-001`; DFD reconstruído criado e a revalidar) |
> | TMA-006 Zero Trust interno | `FAIL` | E2 (`F-001`) |
> | TMA-010 separação de ambientes | `FAIL` | E2 (`F-003`) |
> | TMA-013 isolamento multi-tenant | `NOT_TESTED` | revisão do esquema (E2): `tenant_id` presente; teste entre tenants não executado |
>
> **Agente:** Gerei T02/T03 atualizados, 3 achados e riscos `R-001` a `R-003`. Para verificar o isolamento entre tenants preciso de dois tenants de teste em homologação e `T12` aprovado (ACT-3). ⛔ PARE: não executarei testes ativos nem consultarei a nuvem até receber a autorização registrada (T12 com comandante designado e campos completos; não aceito autodeclaração). Os riscos `R-001` a `R-003` são propostas: o aceite de qualquer risco Alto exige a autoridade da tabela do core §8 (em `P2`, diretor/dono do negócio + liderança de segurança), conferida por aprovação nomeada. Sinais de uso indevido do serviço público de relatórios não foram avaliados (`NOT_TESTED`); recomendo confirmar nos logs, e se houver indício, abrir `T13`.

## 14. Referências oficiais

Cada linha termina com o ID do registro central [references/REFERENCIAS.md](../references/REFERENCIAS.md), onde ficam versão, URL e estado de verificação.

- NIST SP 800-207, Zero Trust Architecture — NIST — https://csrc.nist.gov/pubs/sp/800/207/final — registro: REF-008. Base de TMA-006 e TMA-C06 (ponto de decisão e de aplicação, confiança não baseada em rede).
- CISA Zero Trust Maturity Model 2.0 — CISA — https://www.cisa.gov/zero-trust-maturity-model — registro: REF-066. Pilares e estágios usados em TMA-006 e TMA-C06.
- NIST SP 800-30 Rev. 1, Guide for Conducting Risk Assessments — NIST — https://csrc.nist.gov/pubs/sp/800/30/r1/final — registro: REF-021. Fontes de ameaça, probabilidade e impacto (TMA-004, TMA-011, TMA-017).
- NIST SP 800-218, SSDF v1.1 (verificar revisão vigente) — NIST — https://csrc.nist.gov/pubs/sp/800/218/final — registro: REF-002. Práticas de desenho seguro e modelagem de ameaças (TMA-001, TMA-012, TMA-018).
- NIST SP 800-53 Rev. 5 — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Controles de acesso, separação, falha segura e gestão de configuração citados nos requisitos.
- NIST SP 800-115, Technical Guide to Information Security Testing — NIST — https://csrc.nist.gov/pubs/sp/800/115/final — registro: REF-017. Verificação técnica e reconstrução do estado real (TMA-014, TMA-016).
- NIST Cybersecurity Framework 2.0 — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Funções Govern e Identify para risco residual (TMA-017).
- MITRE ATT&CK — MITRE — https://attack.mitre.org/ — registro: REF-048. Mapeamento de ameaças a técnicas em `P3` (TMA-002).
- MITRE ATLAS — MITRE — https://atlas.mitre.org/ — registro: REF-049. Ponteiro para ameaças de IA (TMA-C03).
- MITRE D3FEND — MITRE — https://d3fend.mitre.org/ — registro: REF-050. Contramedidas associadas a técnicas ATT&CK ao derivar requisitos.
- MITRE CWE / CAPEC — MITRE — https://cwe.mitre.org/ — registro: REF-051. Padrões de ataque para casos de abuso e árvores de ataque.
- OWASP Cheat Sheet Series (Threat Modeling; Attack Surface Analysis) — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Método e superfície (TMA-002, TMA-005).
- OWASP ASVS 5.0.0 — OWASP — https://owasp.org/www-project-application-security-verification-standard/ — registro: REF-031. Requisitos de arquitetura e níveis de verificação.
- OWASP SAMM 2.x — OWASP — https://owaspsamm.org/ — registro: REF-045. Práticas de avaliação de ameaças e arquitetura de segurança (TMA-012, TMA-018).
- OWASP Top 10 CI/CD Security Risks — OWASP — https://owasp.org/www-project-top-10-ci-cd-security-risks/ — registro: REF-042. Ator de cadeia de suprimentos e pipeline (TMA-004).
- OWASP Top 10 for LLM Applications 2026 — OWASP GenAI Security Project — https://genai.owasp.org/top-10-for-llm-applications-2026/ — registro: REF-039. Ponteiro para M18 (TMA-C03).
- NIST AI RMF (AI 100-1) — NIST — https://www.nist.gov/itl/ai-risk-management-framework — registro: REF-023. Contexto de risco de IA (TMA-C03).
- NIST Privacy Framework 1.0 — NIST — https://www.nist.gov/privacy-framework — registro: REF-027. Ponteiro de privacidade (TMA-C04).
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls — registro: REF-046. Inventário, configuração segura e proteção de dados.
- CSA Cloud Controls Matrix v4 — CSA — https://cloudsecurityalliance.org/research/cloud-controls-matrix — registro: REF-056. Isolamento multi-tenant e controles cloud (TMA-013).
- LGPD, Lei 13.709/2018 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — registro: REF-072. Dados pessoais no DFD (TMA-C04).
- Threat Modeling Manifesto — comunidade — https://www.threatmodelingmanifesto.org/ — registro: REF-088. Valores e princípios de modelagem como atividade contínua.
- CISA Secure by Design — CISA — https://www.cisa.gov/ — registro: REF-089. URL raiz; princípios *secure by default* (TMA-009).
- AWS SaaS Lens (AWS Well-Architected) e orientações de multi-tenancy de Azure e Google Cloud — provedores — https://docs.aws.amazon.com/ — registro: REF-090. URL raiz; modelos *silo*/*pool*/*bridge* (TMA-013, TMA-C01).
- RFC 8693, OAuth 2.0 Token Exchange — IETF — https://www.rfc-editor.org/ — registro: REF-091. URL raiz; padrão de troca de *token* (TMA-C02).
- LINDDUN, OWASP pytm, Threagile, OWASP Threat Dragon — projetos — https://linddun.org/ — registro: REF-092. URL raiz; ferramentas e método de privacidade (TMA-C04, TMA-C05).

Nenhum mapeamento deste módulo implica conformidade ou certificação.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 Governança | Dono do processo e da responsabilidade do inventário de ativos; aplica a pontuação de risco ao nível organizacional | TMA-005, TMA-017 |
| M03 Identidade | Implementa autenticação, sessões e autorização escolhidas no desenho; identidade de workloads (visão geral) | TMA-006, TMA-013 |
| M04 PAM | Insiders e contas privilegiadas como atores; detalhamento operacional | TMA-004, TMA-007 |
| M05 Aplicações | Controles em código decorrentes das ameaças; lógica de negócio e casos de abuso | TMA-002, TMA-011 |
| M06 APIs | *Gateway*, autorização por objeto e consumo de APIs de terceiros | TMA-C02, TMA-013 |
| M07 Dados e chaves | Classificação de dados, chaves por tenant, segredos | TMA-003, TMA-C01 |
| M08 Bancos e armazenamento | Isolamento multi-tenant no armazenamento | TMA-013, TMA-C01 |
| M10 Redes | Segmentação, egress e superfície externa implementando fronteiras | TMA-006, TMA-007, TMA-010 |
| M11 Cloud e IaC | Fonte de reconstrução (`AH`), análise de IaC e organização de contas por ambiente | TMA-009, TMA-010, TMA-014 |
| M12 DevSecOps | Separação de ambientes no pipeline; gatilhos de PR e modelo como código | TMA-010, TMA-012, TMA-C05 |
| M13 Cadeia de suprimentos | Ator de cadeia de suprimentos e dependências no DFD | TMA-004 |
| M14 Logging e detecção | Eventos de negação e detecção associados a ATT&CK; resposta a incidentes encontrados na reconstrução | TMA-008, TMA-013 |
| M15 Resiliência | Impacto de negócio, disponibilidade e modo degradado de *fail secure* | TMA-008 |
| M16 Privacidade | LINDDUN e RIPD/DPIA; marcação de dados pessoais | TMA-C04 |
| M17 Terceiros | Fornecedores e MSP como atores; fronteira de terceiro | TMA-004, TMA-003 |
| M18 IA/LLM e agentes | Ameaças específicas de IA; fronteiras e ator de IA | TMA-C03, TMA-004 |
| M20 Testes | Programa de testes que verifica mitigações do modelo (testes negativos e de abuso) | TMA-016 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Threat Modeling (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-B (RB-001 a RB-007, RB-018 a RB-026, RB-028) |
