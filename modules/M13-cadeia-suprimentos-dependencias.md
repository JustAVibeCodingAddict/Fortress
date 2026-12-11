# M13 — Cadeia de suprimentos de software e dependências

| Campo | Valor |
|---|---|
| ID | M13 |
| Código de requisitos | SCM |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: DevSecOps & Supply Chain |
| Autor | Subagente DevSecOps & Supply Chain (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Seleção, inventário, atualização e verificação de dependências OSS e de terceiros, SBOM, VEX, proveniência, assinatura e verificação de artefatos, imagens base e contexto regulatório da cadeia de suprimentos de software. |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), M11, M12, M14, M17, M18, M20 |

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

**Objetivo.** Definir controles verificáveis para que o código de terceiros e os artefatos que o sistema consome e produz sejam escolhidos com critério, reproduzíveis, inventariados, monitorados e verificáveis de ponta a ponta, desde o pacote baixado até o artefato implantado. A decisão de usar um componente é uma decisão de risco: este módulo a torna explícita e rastreável.

**Cobre:**
- Seleção e avaliação de dependências (manutenção, OpenSSF Scorecard, licença, histórico de vulnerabilidades), inventário direto e transitivo, SCA contínuo, *lockfiles* com hashes, versões fixadas, política de atualização e dependências em fim de vida.
- Registry privado/*proxy*; defesa contra *dependency confusion*, *typosquatting* e *slopsquatting* (inclusive pacotes sugeridos por IA); scripts de instalação; detecção de pacotes maliciosos; *vendoring*.
- SBOM (CycloneDX/SPDX) por *release*, VEX, consumo de SBOM de fornecedores.
- Proveniência (SLSA), assinatura (Sigstore/cosign), verificação no *deploy*, *builds* reproduzíveis (condicional), imagens base por *digest*.
- Prazos de correção de vulnerabilidades em dependências e resposta a comprometimento de componente.
- Contexto regulatório: EU Cyber Resilience Act (fabricantes), NIST SP 800-161 Rev. 1 e NIST SP 800-204D.

**Não cobre (módulo dono):**
- Repositórios, pipelines, *runners*, segredos de CI e registries (acesso, imutabilidade): M12. Este módulo define *o que* é verificado e assinado; M12 define o pipeline que o executa.
- Enforcement em cluster (admission control, políticas de verificação de assinatura em Kubernetes) e varredura de imagens em runtime: M11.
- Due diligence de fornecedores comerciais, cláusulas e subprocessadores: M17. Aqui apenas o consumo técnico de SBOM/VEX do fornecedor.
- Cadeia de suprimentos de modelos de IA e segurança de código gerado: M18. Aqui o tratamento de pacotes sugeridos por IA.
- Estratégia de testes e programa de varredura contínua: M20. Política geral de incidentes: M14. Política de segredos: M07.
- Parecer jurídico sobre licenças: fora do escopo (a FORTRESS apenas sinaliza e encaminha).

**Sistemas abrangidos:** aplicações em qualquer linguagem (npm, PyPI, Maven/Gradle, NuGet, Go, Cargo, RubyGems, Composer etc.), imagens de container, pacotes de SO, binários e bibliotecas nativas, plugins e extensões, *firmware* e componentes embarcados quando entregues pela organização.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Componente com vulnerabilidade conhecida | Biblioteca com CVE explorável em produção (OWASP Top 10: Vulnerable and Outdated Components, na edição 2025 sob a categoria de cadeia de suprimentos) | Execução remota, vazamento | SCM-002, SCM-003, SCM-010, SCM-017 |
| *Dependency confusion* | Nome de pacote interno publicado no registry público com versão maior; o build baixa a versão pública | Execução de código no build e no ambiente | SCM-006 |
| *Typosquatting* | Pacote com nome semelhante ao legítimo contém *malware* de roubo de credenciais (ATT&CK: Supply Chain Compromise) | Roubo de segredos, backdoor | SCM-007, SCM-009 |
| *Slopsquatting* | Assistente de IA sugere pacote inexistente; atacante registra o nome e o pacote malicioso é instalado | Execução de código arbitrário | SCM-007 |
| Script de instalação malicioso | `postinstall` de dependência exfiltra variáveis de ambiente do CI | Vazamento de segredos do pipeline | SCM-008, SCM-009 |
| Comprometimento de mantenedor ou conta | Versão nova de pacote popular publicada com código malicioso após sequestro de conta | Propagação em larga escala | SCM-004, SCM-005, SCM-010, SCM-C02, SCM-018 |
| Adulteração de artefato | Binário ou imagem substituído entre build e deploy; *mutable tags* | Código não verificado em produção | SCM-014, SCM-015, SCM-016 |
| Imagem base não confiável | Imagem de registry público não mantida, com malware ou sem correções | Ambiente comprometido | SCM-016 |
| Componente sem manutenção | Biblioteca abandonada sem correções de segurança | Vulnerabilidades sem correção | SCM-001, SCM-011 |
| Falta de visibilidade | Nenhum SBOM; impossível responder "usamos o componente X?" em horas | Resposta lenta a vulnerabilidade crítica | SCM-002, SCM-013, SCM-C04 |
| Código copiado sem rastreio | Biblioteca copiada para `vendor/` sem versão ou revisão | Vulnerabilidades invisíveis ao SCA | SCM-012 |
| Risco legal de licença | Dependência copyleft incorporada em produto proprietário (risco jurídico; ver SCM-C05) | Obrigação legal, litígio | SCM-C05 |

## 3. Critérios de aplicabilidade

**Aplica-se** quando o sistema consome qualquer pacote, biblioteca, imagem, plugin ou binário de terceiros, ou produz artefatos entregues a outros ambientes ou a clientes.

**`NOT_APPLICABLE`** (exige justificativa factual verificável):
- SCM-006 (registry privado/*proxy*): `P1` sem dependências internas e com registro de uso de um único ecossistema público; ainda assim aplicar escopo de nomes e *lockfile* (SCM-004). Em `P2`/`P3`, o *proxy* é esperado.
- SCM-012 (*vendoring*): nenhum diretório `vendor`/código de terceiros copiado (confirmado por busca).
- SCM-016 (imagens base): o sistema não usa containers nem imagens de VM.
- Requisitos de SBOM para um artefato: nenhum artefato é implantado ou distribuído (ex.: *script* interno executado do VCS); registrar premissa.
- Não existe `NOT_APPLICABLE` por "só usamos bibliotecas populares".

**Profundidade por perfil:**

| Perfil | Profundidade |
|---|---|
| `P1` | Controles fundamentais: *lockfile* versionado, instalação a partir do *lockfile*, SCA no PR e agendado, verificação de nome/existência de pacotes novos, scripts de instalação revisados, SBOM por release gerado no build, prazos de `risco-excecoes.md`. Assinatura e proveniência SLSA Build L1 (proveniência gerada). Verificação por inspeção (E2). |
| `P2` | Tudo de `P1` com *proxy*/registry privado, hashes no *lockfile*, proveniência SLSA Build L2 (build hospedado e proveniência assinada), assinatura de artefatos e verificação no deploy, SBOM armazenado e consultável, imagens base por *digest*, testes negativos (E3). |
| `P3` | Tudo de `P2` com SLSA Build L3 para artefatos críticos (pipeline isolado, proveniência não falsificável), política de admissão que exige assinatura e proveniência, SBOM/VEX consumidos e validados, período de espera para atualizações, revisão de dependências críticas por pessoa de segurança, builds reproduzíveis para componentes críticos (condicional), reverificação trimestral por E3. |

Premissa de partida sem informação: `P2`. Níveis SLSA acompanham o registro central (v1.2: trilha Build L0–L3 e trilha Source L1–L4); a trilha de fonte (Source) é coberta por M12 (DSO-003, DSO-004).

## 4. Requisitos obrigatórios

#### SCM-001 — Avaliação de uma dependência antes de adicioná-la
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda dependência direta nova ou troca de dependência (bibliotecas, imagens, plugins, ações de CI conforme M12).
- **Requisito:** Antes de adicionar uma dependência direta, registrar no PR uma avaliação mínima com: necessidade (não é possível usar biblioteca padrão ou dependência já presente), nome exato no registry oficial, mantenedores e data da última *release* e do último commit (sinal de manutenção; sem *release* em 12 meses exige justificativa), histórico de vulnerabilidades e de *advisories*, pontuação do OpenSSF Scorecard quando disponível (valores baixos em Maintained, Code-Review, Branch-Protection ou Vulnerabilities exigem justificativa e não são, sozinhos, critério de reprovação), licença compatível com o uso (SCM-C05) e número de dependências transitivas introduzidas. Em `P3`, a aprovação de dependência de risco alto (acesso à rede, execução de código, criptografia, autenticação) exige revisão de uma pessoa da equipe de segurança.
- **Verificação:** ACT-1: amostrar 5 PRs com dependência nova (ou todos se menos de 5) e conferir a avaliação; ACT-2: executar o Scorecard e o consulta de *advisories* (OSV) para as dependências diretas (somente leitura).
- **Evidência:** Registro da avaliação no PR ou em arquivo de decisão (E1); saída do Scorecard/OSV com data (E2).
- **PASS:** 100% das dependências novas amostradas têm avaliação completa; dependências de risco alto em `P3` têm aprovação de segurança.
- **FAIL:** Dependência adicionada sem avaliação, de nome não confirmado ou abandonada sem justificativa. PARTIAL quando a avaliação existe mas omite licença ou manutenção.
- **Gates:** G2, G3
- **Referências:** NIST SSDF SP 800-218 (PW.4); NIST SP 800-161 Rev. 1 (cadeia de suprimentos de software); OpenSSF Scorecard; OWASP SAMM v2

#### SCM-002 — Inventário completo de dependências diretas e transitivas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema que consome dependências de terceiros.
- **Requisito:** Manter inventário gerado automaticamente a partir dos manifestos e *lockfiles* (e das imagens construídas), incluindo dependências transitivas, versões, ecossistema, origem (registry) e dono do componente no sistema; o inventário DEVE ser atualizado a cada alteração de dependência e permitir a consulta "quais sistemas usam o componente X na versão Y" em até 4 horas em `P2`/`P3` (valor de referência FORTRESS, o mesmo de SCM-018). Incluir bibliotecas nativas, pacotes de SO das imagens e componentes copiados (SCM-012).
- **Verificação:** ACT-1: conferir a existência e a data do inventário e sua origem automática; ACT-2: gerar o inventário local (somente leitura) e comparar o número de componentes com o registrado; ACT-1: executar uma consulta de exemplo para um componente conhecido e medir o tempo.
- **Evidência:** Inventário/SBOM com data e commit (E2); resultado da consulta de exemplo (E2).
- **PASS:** O inventário coincide com a geração local (cada divergência explicada e justificada), inclui transitivas e imagens, e a consulta responde dentro do prazo.
- **FAIL:** Inventário manual, ausente, sem transitivas ou desatualizado em mais de uma *release*. PARTIAL quando cobre código mas não imagens/pacotes de SO.
- **Gates:** G1, G3, G7
- **Referências:** NIST SSDF SP 800-218 (PS.3, PW.4); NIST SP 800-161 Rev. 1; CycloneDX 1.7 (ECMA-424); CIS Controls v8.1 (2)

#### SCM-003 — SCA contínuo no PR, no build e em agendamento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo repositório com dependências de terceiros.
- **Requisito:** Executar SCA (análise de composição) em cada PR que altere manifestos ou *lockfiles*, em cada build promovível e em varredura agendada ao menos diária (semanal em `P1`) sobre o inventário/SBOM das *releases* implantadas, de modo que uma vulnerabilidade divulgada depois do build seja detectada sem novo commit; bloquear o PR/build com vulnerabilidade Crítica ou Alta explorável, salvo mitigação verificada ou `EXC-NNN` aprovada (correção apenas "planejada" não é tratamento; G3-3 de `core/gates.md`); SCM-003 é dono do limiar e da cadência de varredura de pacotes e imagens (M11 CLD-014 e M12 DSO-016 referenciam este requisito); tratar falha da ferramenta como falha do *check*; registrar versão da ferramenta e das bases de vulnerabilidades. Priorizar com CISA KEV e EPSS (insumos), não só com CVSS. A análise de acessibilidade (*reachability*) é condicional (SCM-C01).
- **Verificação:** ACT-1: ler a configuração do SCA e dos *checks* obrigatórios (ver M12); ACT-2: executar a ferramenta localmente sobre o último commit e comparar achados com o CI; ACT-3 (com T12, repositório de teste): introduzir dependência com vulnerabilidade conhecida sintética/pública em ramo descartável e confirmar o bloqueio.
- **Evidência:** Configuração e relatório com versão da base (E2); PR de teste bloqueado (E3, `P2`/`P3`).
- **PASS:** SCA em PR, build e agendado; limiar bloqueia; reexecução local coincide.
- **FAIL:** SCA ausente, informativo apenas ou sem varredura agendada das releases implantadas. PARTIAL quando só roda no PR.
- **Gates:** G2, G3, G7
- **Referências:** NIST SSDF SP 800-218 (PW.4, RV.1); CISA KEV; FIRST EPSS; OWASP SAMM v2 (Security Testing)

#### SCM-004 — Lockfiles com hashes e instalação estrita
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo projeto cujo ecossistema suporte *lockfile* (npm, pip/uv/poetry, Maven/Gradle com verificação, Go `go.sum`, Cargo, Bundler, NuGet etc.).
- **Requisito:** Versionar o *lockfile* no repositório, instalar em CI/build/imagem exclusivamente a partir do *lockfile* em modo estrito (ex.: `npm ci`, `pip install --require-hashes`, `uv sync --locked`, `cargo build --locked`, `go mod verify`), falhar o build se o *lockfile* divergir do manifesto, e usar hashes de integridade de cada artefato no *lockfile* (em `P2`/`P3` obrigatório; em `P1` quando a ferramenta suportar sem custo adicional relevante). Revisar mudanças de *lockfile* no PR como código (CODEOWNERS, ver M12) e alertar quando o *lockfile* mudar sem mudança no manifesto ou quando o registry de origem de um pacote mudar.
- **Verificação:** ACT-1: confirmar a presença do *lockfile* e os comandos de instalação no build; ACT-2: executar o build em ambiente limpo e confirmar que a modificação do manifesto sem atualizar o *lockfile* falha; ACT-3 (com T12, ramo descartável): alterar um hash no *lockfile* e confirmar a recusa na instalação.
- **Evidência:** Lockfile e scripts de build (E2); saída das execuções negativas (E3, `P2`/`P3`).
- **PASS:** Instalação estrita a partir do *lockfile* com hashes, divergência falha o build.
- **FAIL:** Ausência de *lockfile*, instalação resolvendo versões em tempo de build ou hash não verificado em `P2`/`P3`. PARTIAL quando há *lockfile* mas o build não usa modo estrito.
- **Gates:** G2, G3
- **Referências:** NIST SSDF SP 800-218 (PW.4, PS.1); NIST SP 800-204D; OpenSSF Scorecard (Pinned-Dependencies)

#### SCM-005 — Versões fixadas e sem referências flutuantes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Manifestos, Dockerfiles, templates de pipeline, módulos de IaC e instaladores de ferramentas de build.
- **Requisito:** Fixar versões exatas (ou intervalos estreitos resolvidos por *lockfile*) das dependências de produção; proibir `latest`, `*`, ramos (`main`) e intervalos abertos (`>=1.0`) para dependências de produção e ferramentas de build; ferramentas baixadas por `curl | sh` ou equivalentes DEVEM ter versão e verificação de hash/assinatura; referências a ações, imagens e módulos seguem o requisito de fixação por identificador imutável de M12 (DSO-011) e de SCM-016.
- **Verificação:** ACT-1: buscar nos manifestos, Dockerfiles e scripts por `latest`, `*`, ranges abertos e `curl ... | sh`; ACT-2: executar o linter/analisador do ecossistema (ex.: Scorecard Pinned-Dependencies).
- **Evidência:** Saída da busca/analisador com contagem (E2).
- **PASS:** 0 referências flutuantes em produção e em ferramentas de build.
- **FAIL:** Dependência de produção ou ferramenta de build em `latest`/intervalo aberto sem verificação. PARTIAL quando restam referências flutuantes apenas em ferramentas de desenvolvimento local.
- **Gates:** G2, G3
- **Referências:** OpenSSF Scorecard (Pinned-Dependencies); NIST SSDF SP 800-218 (PW.4); NIST SP 800-204D

#### SCM-006 — Registry privado ou proxy e defesa contra dependency confusion
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas com pacotes internos (mesmo que poucos) ou que baixam de registries públicos no build; *proxy* obrigatório em `P2`/`P3`.
- **Requisito:** Impedir *dependency confusion* configurando que nomes de pacotes internos (e o *namespace*/escopo da organização) resolvam somente do registry privado: reservar o *namespace* nos registries públicos quando possível, usar escopos/prefixos da organização, configurar o gerenciador de pacotes com prioridade ou *index* único (`--index-url` em vez de `--extra-index-url`, escopos em `.npmrc`, `<packageSourceMapping>` do NuGet, regras de *include/exclude* de repositório no Maven) e, em `P2`/`P3`, rotear todo o tráfego de dependências por um *proxy*/registry privado (ex.: Artifactory, Nexus, GitLab/GitHub Packages, CodeArtifact, Azure Artifacts) com bloqueio de pacotes internos vindos do upstream público e cache dos artefatos usados. Os runners de build só alcançam o *proxy* e o VCS (egress, ver M12/M10).
- **Verificação:** ACT-1: ler a configuração dos gerenciadores de pacotes e do *proxy* para cada ecossistema; ACT-2: listar pacotes internos e consultar (somente leitura) se o mesmo nome existe no registry público; ACT-3 (com T12, ambiente de build de teste): solicitar um nome interno fictício reservado ao registry privado e confirmar que o *proxy* recusa a resolução pelo upstream público.
- **Evidência:** Arquivos de configuração e regras do *proxy* (E2); relatório de colisões de nomes (E2); teste negativo (E3, `P2`/`P3`).
- **PASS:** Nomes internos resolvem apenas do registry privado, sem colisões ativas e (em `P2`/`P3`) todo o tráfego de build passa pelo *proxy*.
- **FAIL:** Configuração com índice extra sem prioridade fixa, nome interno existente no registry público não controlado pela organização, ou build com acesso direto ao upstream em `P2`/`P3`. PARTIAL quando o *proxy* existe mas parte dos ecossistemas o contorna.
- **Gates:** G3
- **Referências:** NIST SP 800-204D; NIST SSDF SP 800-218 (PW.4); NIST SP 800-161 Rev. 1; ATT&CK v20 (Supply Chain Compromise)

#### SCM-007 — Validação de nome, existência, reputação e idade de pacotes (typosquatting e slopsquatting)
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda inclusão de pacote novo, em especial quando o nome foi sugerido por assistente de IA, tutorial ou resposta de fórum.
- **Requisito:** Antes de instalar um pacote novo, verificar no registry oficial que o nome existe exatamente como escrito, comparar com o pacote legítimo esperado (site e repositório oficiais do projeto referenciam esse nome de pacote), conferir reputação e sinais de risco (idade do pacote e da conta do mantenedor, número de versões e de downloads, repositório de origem ligado ao pacote, nomes parecidos a pacotes populares, *release* recente após longo período sem atividade) e rejeitar o pacote se algum sinal for inconclusivo até validação humana. Pacote sugerido por IA NÃO é confiável por ter sido sugerido: nome inexistente ou criado há menos de 30 dias (valor de referência, ajustável por política) sem histórico exige aprovação manual. Automatizar com política no *proxy* (bloqueio de pacotes com menos de N dias, lista de permitidos) ou em ferramenta de reputação, quando disponível. Regras de IA para agentes ficam em M18 e em `modo-secure-build.md`, seção 10.
- **Verificação:** ACT-1: amostrar 5 pacotes adicionados nos últimos 90 dias (ou todos) e conferir o registro da verificação de existência/reputação; ACT-2: executar a ferramenta de reputação ou consultar a API pública do registry (somente leitura) para os pacotes amostrados; ACT-3 (com T12, ambiente de teste): tentar instalar pelo *proxy* um pacote fictício com nome parecido a um interno ou menos de N dias e confirmar o bloqueio ou o alerta (quando a política automática existir).
- **Evidência:** Registro da verificação nos PRs (E1); saída da consulta de reputação (E2); teste de política do *proxy* (E3, `P2`/`P3`).
- **PASS:** Todos os pacotes novos amostrados têm verificação registrada e nenhum tem sinal de risco não resolvido.
- **FAIL:** Pacote instalado sem confirmar a existência e a origem, ou nome com sinal de *typosquatting* mantido. PARTIAL quando a verificação existe mas é manual e não registrada.
- **Gates:** G2, G3
- **Referências:** NIST SSDF SP 800-218 (PW.4); NIST SP 800-161 Rev. 1; OpenSSF Scorecard; OWASP Top 10 for LLM Applications 2026 (cadeia de suprimentos)

#### SCM-008 — Scripts de instalação e de ciclo de vida desativados ou revisados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Ecossistemas com execução de código na instalação (npm `preinstall`/`postinstall`, `setup.py`, *build scripts* de Cargo, gems nativas, hooks do Maven etc.) e imagens que instalam pacotes.
- **Requisito:** Desativar a execução de scripts de ciclo de vida de dependências por padrão no CI e no build (ex.: `npm ci --ignore-scripts`, `pnpm` com lista de permitidos de scripts, `pip install --only-binary :all:` quando possível), permitir exceções por pacote em lista versionada revisada (nome, versão, motivo, revisor), instalar dependências em passo sem segredos e sem credenciais de publicação, e executar os scripts permitidos em ambiente sem acesso à rede além do *proxy*. Reavaliar a lista a cada atualização major do pacote permitido.
- **Verificação:** ACT-1: inspecionar comandos de instalação, `.npmrc` e a lista de scripts permitidos; ACT-2: executar a instalação em ambiente limpo e listar scripts executados; ACT-1: confirmar que o passo de instalação não tem acesso a segredos de CI (ver M12).
- **Evidência:** Configuração e lista de exceções (E2); saída da instalação (E2).
- **PASS:** Scripts desativados por padrão ou exceções revisadas e instalação sem segredos.
- **FAIL:** Scripts de terceiros executando com segredos do CI ou sem revisão. PARTIAL quando desativados só no CI e não na imagem de build.
- **Gates:** G3
- **Referências:** NIST SSDF SP 800-218 (PW.4); NIST SP 800-204D; OWASP Top 10 CI/CD Security Risks (CICD-SEC-3, CICD-SEC-6)

#### SCM-009 — Detecção de pacotes maliciosos e resposta
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema que instala dependências de registries públicos.
- **Requisito:** Verificar dependências novas e atualizadas contra fontes de pacotes maliciosos conhecidos (ex.: OSV com identificadores `MAL-`, *feeds* do registry, Socket, ferramentas de análise comportamental) no PR e no *proxy* (quando houver), e monitorar o inventário (SCM-002) contra novas publicações de pacotes maliciosos; ao identificar pacote malicioso instalado, aplicar SCM-018. Sinais a tratar como suspeitos: scripts ofuscados, acesso inesperado a rede ou ao sistema de arquivos na instalação, *binaries* não explicados, mudança súbita de mantenedor.
- **Verificação:** ACT-1: conferir a fonte de dados de pacotes maliciosos usada e seu local de execução; ACT-2: consultar o inventário (somente leitura) contra a base e relatar correspondências; ACT-3 (com T12, repositório de teste): usar um identificador de pacote malicioso sintético/inofensivo da ferramenta, quando disponível, e confirmar o alerta.
- **Evidência:** Configuração da verificação e relatório da consulta (E2); teste de alerta (E3, `P2`/`P3`).
- **PASS:** Verificação ativa em PR e monitoramento do inventário, sem correspondência não tratada.
- **FAIL:** Nenhuma verificação de pacotes maliciosos, ou correspondência não tratada no prazo de SCM-017. PARTIAL quando a verificação cobre apenas um ecossistema.
- **Gates:** G2, G3, G7
- **Referências:** NIST SSDF SP 800-218 (PW.4, RV.1); NIST SP 800-161 Rev. 1; OSV (OpenSSF); OWASP Top 10 CI/CD Security Risks (CICD-SEC-3)

#### SCM-010 — Política de atualização de dependências com revisão
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com dependências de terceiros.
- **Requisito:** Automatizar a abertura de PRs de atualização (Renovate, Dependabot ou equivalente) para dependências, imagens base, ações de CI e módulos de IaC, com política documentada de frequência (correções de segurança de imediato; demais agrupadas semanalmente ou mensalmente), revisão obrigatória pelo mesmo fluxo de DSO-004, execução dos testes e do SCA no PR, leitura do *changelog* e do *diff* para atualizações major e para dependências de risco alto (SCM-001), e proibição de *auto-merge* de atualizações major ou de dependências de risco alto sem revisão; o *auto-merge* de patch/minor é permitido só com testes verdes e (em `P2`/`P3`) após o período de espera de SCM-C02, quando adotado.
- **Verificação:** ACT-1: ler a configuração (`renovate.json`, `dependabot.yml`) e a política; ACT-1: amostrar 10 PRs de atualização e conferir testes, revisão e *changelog*; ACT-1: listar atualizações de segurança abertas há mais que os prazos de SCM-017.
- **Evidência:** Configuração e política (E2); amostra de PRs (E2).
- **PASS:** Automação ativa, revisão e testes aplicados, sem atualização de segurança vencida.
- **FAIL:** Sem automação ou atualização, *auto-merge* de major sem revisão, ou atualização de segurança vencida sem EXC. PARTIAL quando a automação existe mas PRs ficam acumulados sem triagem.
- **Gates:** G2, G3, G7
- **Referências:** NIST SSDF SP 800-218 (PW.4, RV.2); OpenSSF Scorecard (Dependency-Update-Tool); NIST SP 800-40 Rev. 4 (princípios de gestão de patches)

#### SCM-011 — Dependências em fim de vida, abandonadas ou sem mantenedor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda dependência, runtime, framework, imagem base e pacote de SO em uso.
- **Requisito:** Identificar componentes em fim de vida (EOL), arquivados, sem *release* por mais de 24 meses ou sem mantenedor ativo, registrar para cada um o responsável e um plano com data (substituir, assumir manutenção por *fork* controlado ou isolar com controles compensatórios), e impedir novo uso. Componente EOL com vulnerabilidade Crítica/Alta sem correção segue o fluxo de exceção (`EXC-NNN`) com controles compensatórios e prazo máximo conforme `risco-excecoes.md`.
- **Verificação:** ACT-1: revisar a lista de componentes EOL/abandonados e seus planos; ACT-2: executar ferramenta de ciclo de vida (ex.: consulta a endoflife.date ou à base de advisories) sobre o inventário.
- **Evidência:** Lista de EOL com plano e datas (E1/E2); saída da consulta sobre o inventário (E2).
- **PASS:** Todo componente EOL tem dono, plano datado e, quando vulnerável, EXC vigente.
- **FAIL:** Componente EOL sem plano ou vulnerável sem EXC. PARTIAL quando o plano existe mas sem data.
- **Gates:** G1, G3, G7
- **Referências:** NIST SSDF SP 800-218 (PW.4, RV.2); NIST SP 800-161 Rev. 1; OWASP Top 10:2025 (componentes vulneráveis e desatualizados / cadeia de suprimentos)

#### SCM-012 — Vendoring e código de terceiros copiado
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Repositórios que mantêm cópias de bibliotecas de terceiros (`vendor/`, `third_party/`, trechos copiados, binários versionados, submódulos).
- **Requisito:** Registrar cada componente copiado (nome, versão, origem, hash do original, licença, data, responsável) em manifesto no repositório, incluí-lo no inventário e no SCA (SCM-002, SCM-003), tratar atualizações como dependências (SCM-010) e revisar *diffs* de atualização do diretório *vendored*; proibir binários opacos no repositório sem origem e hash verificáveis (preferir compilar a partir do código-fonte); submódulos Git fixados por commit e do mesmo domínio de confiança do projeto.
- **Verificação:** ACT-1: buscar diretórios `vendor`, `third_party`, binários versionados (`.jar`, `.dll`, `.so`, `.exe`) e submódulos; ACT-1: comparar o manifesto com o conteúdo; ACT-2: calcular o hash dos itens e comparar com o original publicado.
- **Evidência:** Manifesto de *vendoring* e resultado da comparação (E2).
- **PASS:** Todo componente copiado tem manifesto, hash conferido e entra no SCA.
- **FAIL:** Binário ou biblioteca copiada sem origem rastreável ou fora do SCA. PARTIAL quando há manifesto sem hash verificado.
- **Gates:** G2, G3
- **Referências:** NIST SSDF SP 800-218 (PW.4); OpenSSF Scorecard (Binary-Artifacts); NIST SP 800-161 Rev. 1

#### SCM-013 — SBOM por release, armazenado e consultável
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo artefato implantado ou distribuído (aplicação, imagem, pacote).
- **Requisito:** Gerar, no pipeline de build, um SBOM do artefato final (incluindo pacotes de SO e camadas de imagem) em CycloneDX (versão vigente no registro central) ou SPDX, vinculado ao *digest* do artefato, contendo no mínimo: nome e versão do componente, identificador (PURL/CPE), fornecedor/origem, hashes, licença, relações de dependência e metadados do build; armazenar o SBOM com retenção igual à do artefato (e conforme a obrigação legal aplicável; para produtos sob o CRA, no mínimo 10 anos ou o período de suporte, o que for maior, a confirmar com o jurídico, REF-083; a retenção legal não é excepcionável), indexado por artefato e consultável (ex.: Dependency-Track, GUAC ou repositório do registry); em `P2`/`P3`, assinar o SBOM ou anexá-lo ao artefato como atestação (SCM-015). O SBOM não é prova de ausência de vulnerabilidades e DEVE ser reavaliado continuamente (SCM-003).
- **Verificação:** ACT-1: conferir o passo de geração no pipeline e o local de armazenamento; ACT-1: obter o SBOM da última release de produção por *digest* e validar o esquema; ACT-2: comparar uma amostra de 10 componentes do SBOM com o *lockfile* e com a imagem (somente leitura).
- **Evidência:** SBOM da última release com data e *digest* (E2); resultado da validação de esquema e da comparação (E2).
- **PASS:** SBOM válido por release, ligado ao *digest*, armazenado e consultável, coerente com a amostra.
- **FAIL:** Release sem SBOM, SBOM sem relação com o artefato, ou inconsistente com o conteúdo. PARTIAL quando o SBOM cobre dependências da aplicação mas não a imagem/pacotes de SO.
- **Gates:** G3, G6, G7
- **Referências:** NIST SSDF SP 800-218 (PS.3); CycloneDX 1.7 (ECMA-424); SPDX; NIST SP 800-161 Rev. 1; NIST SP 800-204D

#### SCM-014 — Proveniência de build (SLSA) com nível proporcional ao perfil
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo artefato produzido por pipeline e implantado (ou distribuído).
- **Requisito:** Gerar proveniência de build para cada artefato (quem construiu, a partir de qual commit e *workflow*, com quais parâmetros e *digest* do resultado, no formato de atestação SLSA/in-toto) e atingir o nível mínimo da trilha Build do SLSA v1.2 conforme o perfil: `P1`, Build L1 (proveniência existe); `P2`, Build L2 (build em plataforma hospedada que gera e assina a proveniência); `P3`, Build L3 para artefatos críticos (execução isolada e efêmera, chaves de assinatura inacessíveis aos passos do build, proveniência não falsificável por jobs do usuário). A proveniência DEVE referenciar o *digest*, o repositório e o commit revisado (ver M12, DSO-019); declarar o nível alcançado com base nas condições verificadas, e não pelo nome da ferramenta.
- **Verificação:** ACT-1: obter a proveniência de um artefato de produção e conferir campos (builder, fonte, commit, parâmetros, digest); ACT-2: verificar a proveniência com ferramenta (ex.: slsa-verifier, `gh attestation verify`, cosign) contra a identidade do *workflow* esperado; ACT-3 (com T12, ambiente de teste): tentar verificar um artefato construído fora do pipeline autorizado e confirmar a falha.
- **Evidência:** Proveniência do artefato e saída da verificação (E2); teste negativo (E3, `P2`/`P3`).
- **PASS:** Proveniência válida e verificada no nível exigido pelo perfil e com identidade do *workflow* esperada.
- **FAIL:** Artefato sem proveniência, proveniência que não verifica, nível declarado superior ao suportado pelas condições. PARTIAL quando a proveniência existe mas não é assinada em `P2`/`P3`.
- **Gates:** G3, G6
- **Referências:** SLSA v1.2 (Build L1–L3); NIST SSDF SP 800-218 (PS.2, PS.3); NIST SP 800-204D; in-toto

#### SCM-015 — Assinatura de artefatos e verificação antes do deploy
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Artefatos e imagens implantados em staging ou produção e artefatos distribuídos a terceiros.
- **Requisito:** Assinar cada artefato promovível (imagem, pacote, binário) e seus atestados (SBOM, proveniência) no pipeline com identidade do *workflow* (Sigstore/cosign sem chaves com OIDC e registro de transparência, ou chave em KMS/HSM com acesso restrito ao passo de release, ver M07; o registro público de transparência expõe identidade e nomes de repositórios: quando esses metadados forem sensíveis, usar instância Sigstore privada ou chave em KMS), publicar as assinaturas junto ao registry e exigir a verificação da assinatura (e da proveniência em `P3`) antes do deploy, comparando a identidade do assinante e o emissor OIDC esperados, não apenas a presença de assinatura; em Kubernetes, a aplicação ocorre por admission control (M11, CLD-C03, que implementa SCM-015 em *clusters* e é obrigatória sempre que SCM-015 se aplica). Deploy de artefato sem assinatura válida é bloqueado; *bypass* só com `T07` e EXC.
- **Verificação:** ACT-1: ler a etapa de assinatura e a política de verificação; ACT-2: verificar a assinatura de um artefato de produção com a identidade esperada (somente leitura); ACT-3 (com T12, staging): tentar implantar artefato não assinado e artefato assinado por identidade diferente e confirmar a recusa.
- **Evidência:** Saída da verificação com identidade e emissor (E2); registros dos testes negativos (E3).
- **PASS:** Artefatos assinados e verificados por identidade; os dois testes negativos recusados.
- **FAIL:** Deploy aceita artefato sem assinatura ou com identidade não esperada. PARTIAL quando a assinatura existe mas a verificação no deploy é opcional ou só verifica presença.
- **Gates:** G3, G6
- **Referências:** Sigstore; SLSA v1.2; NIST SP 800-204D; NIST SSDF SP 800-218 (PS.2)

#### SCM-016 — Imagens base confiáveis, mínimas e fixadas por digest
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo Dockerfile/Containerfile e imagem de VM construída pela organização.
- **Requisito:** Usar imagens base de fontes confiáveis e mantidas (imagens oficiais verificadas, do fornecedor do runtime ou da própria organização) em versão mínima (*distroless*, *slim* ou equivalente), referenciadas por *digest* `sha256` (com a tag de versão como comentário), reconstruir periodicamente (no mínimo mensalmente e a cada correção Crítica/Alta) e atualizar o *digest* por PR (SCM-010), puxar imagens de um registry privado/espelho em `P2`/`P3`, varrer a imagem final (SCA de SO e de aplicação) e manter o SBOM da imagem (SCM-013). Hardening de runtime e Kubernetes ficam em M11.
- **Verificação:** ACT-1: ler os Dockerfiles e conferir o `FROM` por *digest* e a origem; ACT-2: varrer as imagens com scanner (somente leitura) e contar vulnerabilidades Crítica/Alta; ACT-1: verificar a data da última reconstrução.
- **Evidência:** Dockerfiles e saída do scanner (E2); histórico de reconstruções (E2).
- **PASS:** 100% dos `FROM` por *digest* de fonte aprovada, reconstrução em dia e sem Crítica/Alta explorável fora do prazo.
- **FAIL:** `FROM` por tag mutável (`latest`), imagem de origem desconhecida ou sem reconstrução há mais de 90 dias, ou acima do prazo da política sem EXC. PARTIAL quando por *digest* mas sem reconstrução periódica (reconstrução fora do prazo da política, até 90 dias, sem `EXC-NNN`); reconstrução acima do prazo da política sem EXC é FAIL.
- **Gates:** G3, G6, G7
- **Referências:** NIST SP 800-190; SLSA v1.2; NIST SSDF SP 800-218 (PW.4); CIS Controls v8.1 (7, 16)

#### SCM-017 — Prazos de correção para vulnerabilidades em dependências
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo achado de vulnerabilidade em dependências, imagens e componentes de terceiros.
- **Requisito:** Tratar cada achado conforme a severidade e os prazos de contenção/mitigação e de correção definitiva da seção 6 de `core/risco-excecoes.md` (as duas colunas, a contar da confirmação; este módulo não os redefine), incluindo a regra do CISA KEV em ativo exposto. Ajustar a severidade pelo contexto (acessibilidade do código vulnerável, exposição, EPSS, existência de exploração, VEX) e registrar a justificativa de rebaixamento; quando não houver correção disponível, aplicar mitigação ou substituição e abrir EXC; registrar mitigação por VEX. Prazos mais longos exigem aceite de risco registrado.
- **Verificação:** ACT-1: exportar achados abertos com data de confirmação e severidade; ACT-1: calcular o tempo de vida de cada achado e comparar com o prazo; ACT-1: verificar justificativas de rebaixamento e EXC vigentes.
- **Evidência:** Relatório de achados com datas e prazos (E2); EXC e justificativas (E1).
- **PASS:** Nenhum achado Crítico/Alto fora do prazo sem EXC vigente e rebaixamentos justificados.
- **FAIL:** Achado Crítico/Alto vencido sem EXC, ou rebaixamento sem justificativa. PARTIAL quando há prazo mas sem monitoramento do vencimento.
- **Gates:** G3, G5, G7
- **Referências:** NIST SSDF SP 800-218 (RV.2, RV.3); CISA KEV; FIRST EPSS; NIST SP 800-40 Rev. 4

#### SCM-018 — Resposta a componente ou pacote comprometido
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer indício de dependência maliciosa, conta de mantenedor comprometida, artefato adulterado ou imagem base comprometida.
- **Requisito:** Manter e testar (exercício de mesa anual) procedimento de resposta: (1) confirmar a ocorrência e abrir `INC-NNN` (M14); (2) usar o inventário/SBOM (SCM-002, SCM-013) para localizar sistemas, builds e releases afetados em até 4 horas; (3) conter bloqueando a versão no *proxy* e no CI; (4) tratar todo segredo exposto aos jobs que instalaram o componente como comprometido e rotacioná-lo (M07, M12); (5) reconstruir a partir de versão segura conhecida e redeployar; (6) registrar a linha do tempo. ⛔ PARE antes de revogar tokens de CI em uso, redeployar produção ou reescrever histórico (ACT-6, `T07`/`T08`); em incidente ativo confirmado por humano, seguir o caminho emergencial de `core/autorizacao-mudancas.md` §8 (comandante designado pelo plano de resposta ou pelo responsável, `T07` retroativo, PRH vigentes; o agente não apaga nem reinstala) e DET-021 (M14); fora de incidente, `T07`/`T08`. Confirmar o prazo regulatório de notificação com o jurídico/encarregado quando houver dados pessoais ou obrigação legal.
- **Verificação:** ACT-1: ler o procedimento, o registro do último exercício ou incidente; ACT-1: executar uma consulta de exemplo (componente fictício) no inventário e medir o tempo para listar sistemas afetados.
- **Evidência:** Procedimento (E1); registro do exercício ou do incidente com tempos (E2).
- **PASS:** Procedimento existe, foi exercitado nos últimos 12 meses e a localização de afetados ocorre dentro do prazo.
- **FAIL:** Ausência de procedimento, impossibilidade de localizar afetados, ou segredos não rotacionados após comprometimento. PARTIAL quando o procedimento existe mas não foi exercitado.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST SP 800-161 Rev. 1; NIST SSDF SP 800-218 (RV.1, RV.2, RV.3)

#### SCM-019 — Publicação segura em registries públicos (contas, tokens e proveniência)
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organização que publica pacotes, imagens ou módulos em registries públicos (npm, PyPI, Maven Central, crates.io, Docker Hub etc.).
- **Requisito:** Proteger o lado de publicação: (1) contas e organizações da empresa nos registries públicos com 2FA resistente a *phishing* (FIDO2/WebAuthn) obrigatório para todos os mantenedores e pelo menos dois proprietários nomeados; (2) preferir *trusted publishing* por OIDC a *tokens* de longa duração; quando houver *token*, ele DEVE ser granular (um pacote, só publicação), com expiração e guardado no cofre de segredos (M07), nunca em arquivo do repositório; (3) publicar com proveniência/atestação quando o registry suportar (SCM-014); (4) revisar e remover mantenedores e *tokens* inativos ao menos a cada trimestre; (5) monitorar publicações inesperadas dos próprios pacotes. A gestão geral de registries internos e do pipeline fica em M12 (DSO-014).
- **Verificação:** ACT-1: ler as configurações exportadas de contas e *tokens* e o *workflow* de publicação; ACT-2 (autorização escrita, consulta com credencial): listar mantenedores e *tokens* ativos nos registries; sem credencial, ACT-1 sobre exportação fornecida.
- **Evidência:** Exportação de mantenedores, 2FA e *tokens* (E2); *workflow* de publicação (E2).
- **PASS:** 2FA resistente a *phishing* para todos os mantenedores, *trusted publishing* ou *tokens* granulares com expiração, e lista de mantenedores revisada no trimestre.
- **FAIL:** Mantenedor sem 2FA, *token* de publicação amplo e sem expiração, ou *token* versionado. PARTIAL quando há 2FA mas persistem *tokens* de longa duração sem justificativa.
- **Gates:** G3, G6
- **Referências:** SLSA v1.2; NIST SP 800-161 Rev. 1; NIST SSDF SP 800-218 (PS.1, PS.2); documentação de *trusted publishing* dos registries (npm, PyPI)

## 5. Recomendações condicionais

#### SCM-C01 — Análise de acessibilidade (reachability) para priorização
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Mais de 50 vulnerabilidades de dependências abertas, ou ruído que atrasa correções de alto impacto, e existência de ferramenta de acessibilidade para a linguagem.
- **Requisito:** Usar análise de acessibilidade (chamada ao código vulnerável) como insumo de priorização, nunca como motivo de ignorar o achado: registrar o resultado como VEX (`not_affected` com justificativa) ou ajuste de severidade, revisar a decisão a cada nova versão e manter o prazo original para códigos acessíveis ou desconhecidos; achados sem resultado de acessibilidade seguem a severidade padrão.
- **Verificação:** ACT-2: executar a ferramenta sobre uma amostra de 10 achados e comparar com as decisões registradas; ACT-1: conferir justificativas VEX.
- **Evidência:** Relatório de acessibilidade e VEX (E2).
- **PASS:** Decisões de rebaixamento têm justificativa técnica e são revisadas.
- **FAIL:** Achado descartado por "inacessível" sem evidência.
- **Gates:** G3, G7
- **Referências:** NIST SSDF SP 800-218 (RV.2); FIRST EPSS; CISA KEV

#### SCM-C02 — Período de espera para novas versões
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** `P3`, ou sistemas que atualizam automaticamente dependências de ecossistemas com histórico de pacotes comprometidos (npm, PyPI) e não têm revisão manual de cada versão.
- **Requisito:** Aplicar período de espera (valor de referência: 3 a 7 dias, ajustável por política) entre a publicação de uma versão e sua adoção por atualização automática (ex.: `minimumReleaseAge` no Renovate, `cooldown` no Dependabot ou regra no *proxy*), com exceção imediata, revisada e registrada, para correções de segurança Críticas/Altas conhecidas (nesses casos, revisar o *diff* antes). O período de espera reduz, mas não elimina, o risco de versão maliciosa não detectada.
- **Verificação:** ACT-1: ler a configuração de espera e as exceções; ACT-1: amostrar 5 PRs de atualização e conferir a idade da versão.
- **Evidência:** Configuração (E2); amostra de PRs (E2).
- **PASS:** Nenhuma versão adotada automaticamente antes do período, exceto exceções registradas.
- **FAIL:** Versão adotada automaticamente antes do período sem exceção.
- **Gates:** G2, G3
- **Referências:** NIST SP 800-161 Rev. 1; NIST SP 800-204D; OpenSSF Scorecard (Dependency-Update-Tool)

#### SCM-C03 — Builds reproduzíveis
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Componentes críticos de `P3`, software distribuído a terceiros, ou onde a verificação independente do binário seja exigida contratual ou regulatoriamente.
- **Requisito:** Tornar o build determinístico (versões e hashes fixos, ambiente de build fixado por *digest*, carimbos de data fixados por `SOURCE_DATE_EPOCH`, ordenação estável) e verificar periodicamente, em segundo ambiente independente, que o mesmo commit produz o mesmo hash; registrar diferenças e investigar. Reprodutibilidade complementa e não substitui a proveniência (SCM-014).
- **Verificação:** ACT-2: reconstruir o commit de uma release em ambiente isolado e comparar o hash com o artefato publicado.
- **Evidência:** Hashes comparados com data e ambientes (E2).
- **PASS:** Hashes idênticos para a amostra de releases.
- **FAIL:** Hashes diferentes sem causa explicada no prazo.
- **Gates:** G3, G6
- **Referências:** SLSA v1.2; NIST SP 800-204D; NIST SSDF SP 800-218 (PS.2)

#### SCM-C04 — VEX (Vulnerability Exploitability eXchange)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Produtos distribuídos a clientes que recebem SBOM, ou quando houver necessidade de documentar vulnerabilidades não exploráveis (ex.: SCM-C01).
- **Requisito:** Emitir documentos VEX (CycloneDX VEX, OpenVEX ou CSAF) ligados ao *digest* da release, com estados `not_affected` (e justificativa padronizada), `affected`, `fixed` ou `under_investigation`, assinar o documento e atualizá-lo quando a situação mudar; não usar VEX para esconder achado sem análise.
- **Verificação:** ACT-1: obter o VEX da última release e conferir a justificativa de cada `not_affected`; ACT-2: validar o esquema.
- **Evidência:** Documento VEX validado (E2).
- **PASS:** VEX válido, ligado ao artefato, com justificativas.
- **FAIL:** `not_affected` sem justificativa ou VEX desatualizado em relação ao SCA.
- **Gates:** G3, G7
- **Referências:** CycloneDX 1.7 (ECMA-424); SPDX; NIST SP 800-161 Rev. 1

#### SCM-C05 — Conformidade de licenças OSS
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Software distribuído a terceiros, produto comercial ou compromisso contratual de licenciamento.
- **Requisito:** Inventariar as licenças (SPDX identifiers) do SBOM, aplicar política de licenças permitidas, em revisão e proibidas, sinalizar licenças *copyleft* e de uso restrito e encaminhar casos ambíguos à validação jurídica; a FORTRESS não emite parecer jurídico. Preservar avisos de atribuição exigidos.
- **Verificação:** ACT-2: gerar relatório de licenças do SBOM (somente leitura); ACT-1: conferir decisões jurídicas registradas para os casos em revisão.
- **Evidência:** Relatório de licenças e decisões (E2).
- **PASS:** Nenhuma licença proibida sem decisão jurídica registrada.
- **FAIL:** Licença proibida ou em revisão sem decisão no prazo da política.
- **Gates:** G3, G6
- **Referências:** SPDX; NIST SP 800-161 Rev. 1; NIST SSDF SP 800-218 (PW.4)

#### SCM-C06 — Consumo de SBOM e VEX de fornecedores
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Uso de software comercial ou de componentes críticos de fornecedores que fornecem SBOM, ou exigência contratual de SBOM.
- **Requisito:** Receber SBOM/VEX de fornecedores críticos, validar o esquema e a assinatura, ingerir no inventário/Dependency-Track, monitorar vulnerabilidades e solicitar correções ou VEX; a avaliação do fornecedor, cláusulas e plano de saída ficam em M17.
- **Verificação:** ACT-1: listar fornecedores críticos e SBOMs recebidos; ACT-2: validar um SBOM recebido contra o esquema (somente leitura).
- **Evidência:** Lista de SBOMs recebidos e validação (E2).
- **PASS:** SBOMs de fornecedores críticos recebidos, validados e monitorados.
- **FAIL:** Fornecedor crítico sem SBOM e sem justificativa registrada.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-161 Rev. 1; NIST SP 800-218 (PO.1, PW.4); CycloneDX 1.7 (ECMA-424)

#### SCM-C07 — Requisitos de fabricante sob o EU Cyber Resilience Act
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** A organização é fabricante, importadora ou distribuidora de produtos com elementos digitais colocados no mercado da União Europeia (confirmar com o jurídico; as obrigações principais se aplicam a partir de 2027-12-11, e as de notificação de vulnerabilidades explorada e incidentes desde 2026-09-11, conforme o registro central).
- **Requisito:** Mapear os requisitos do CRA que dependem da cadeia de suprimentos de software: SBOM em formato legível por máquina e mantido, processo de tratamento de vulnerabilidades com atualizações de segurança pelo período de suporte, diligência com componentes de terceiros e procedimento de notificação de vulnerabilidades ativamente exploradas; registrar o mapeamento como indicativo, sem alegar conformidade, e validar com assessoria jurídica.
- **Verificação:** ACT-1: ler o mapeamento CRA e conferir que cada obrigação aponta para um requisito SCM/DSO e uma evidência.
- **Evidência:** Mapeamento e validação jurídica (E1).
- **PASS:** Mapeamento completo e validado pelo jurídico.
- **FAIL:** Produto na UE sem mapeamento ou sem processo de notificação.
- **Gates:** G1, G6, G7
- **Referências:** EU Cyber Resilience Act (Regulamento (UE) 2024/2847); NIST SP 800-161 Rev. 1; NIST SSDF SP 800-218

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Triagem** (ACT-0): registrar perfil, ecossistemas, registries, artefatos implantados e se o produto é distribuído a terceiros ou ao mercado da UE. Artefato: `T01`, `T02`.
2. **Política de dependências** (ACT-0): definir critérios de SCM-001, política de atualização (SCM-010, SCM-C02), lista de licenças (SCM-C05) e prazos de SCM-017. Artefato: política anexa ao `T01`.
3. **Fundação do repositório** (ACT-4): criar manifestos com versões fixadas, *lockfile* com hashes e instalação estrita (SCM-004, SCM-005), scripts de instalação desativados (SCM-008). Artefato: PR revisado.
4. **Registry/proxy** (ACT-4): configurar escopos e prioridade de índices e, em `P2`/`P3`, o *proxy* com bloqueio de nomes internos e de pacotes muito novos (SCM-006, SCM-007). ⛔ PARE antes de alterar o registry compartilhado da organização (impacto em outros times).
5. **Adicionar dependências com avaliação** (ACT-4): para cada pacote novo, verificar existência, reputação e idade e registrar a avaliação no PR (SCM-001, SCM-007), inclusive quando sugerido por IA. Artefato: registro no PR.
6. **SCA e pacotes maliciosos no pipeline** (ACT-4/ACT-2): integrar SCA, verificação de pacotes maliciosos e varredura agendada (SCM-003, SCM-009) com limiares versionados (M12, DSO-016).
7. **Build com SBOM, proveniência e assinatura** (ACT-4): gerar SBOM, proveniência no nível do perfil e assinatura (SCM-013, SCM-014, SCM-015); imagens base por *digest* (SCM-016). Artefato: `EV-NNN`.
8. **Verificação no deploy** (ACT-5): configurar a verificação de identidade do assinante e da proveniência (admission control em M11) e testar com artefato não assinado em homologação (ACT-3, `T12`). ⛔ PARE antes de ativar a política em modo de bloqueio em produção (ACT-6, `T07`/`T08`).
9. **Resposta** (ACT-0): documentar e exercitar SCM-018. Artefato: `T09`, `T11`.
10. **Gate** (G2/G3/G6): preparar o pacote de evidências; em `P2`/`P3` a decisão de G6 é humana.

### 6.2 Assess & Harden

1. **Escopo e autorização** (ACT-1): confirmar escopo e acesso somente leitura a repositórios, registries e pipelines. Artefato: `T01` (G0).
2. **Inventariar** (ACT-2): gerar SBOM/inventário de cada sistema e imagem a partir de manifestos, *lockfiles* e artefatos (somente leitura); localizar `vendor/`, binários e submódulos. Artefato: `T02`.
3. **Avaliar** (ACT-2): executar SCA, verificação de pacotes maliciosos, Scorecard das dependências diretas críticas, verificação de colisão de nomes internos, análise de `FROM` e de configuração de índices; verificar proveniência e assinatura de artefatos existentes. O que não puder ser verificado fica `NOT_TESTED`.
4. **Achados** (ACT-0): registrar `F-NNN`; priorizar: pacote malicioso instalado, exposição a *dependency confusion*, vulnerabilidade Crítica/Alta no KEV, deploy sem verificação de assinatura, componentes EOL. Pacote malicioso confirmado aciona SCM-018 imediatamente. Artefato: `T05`, `T04`.
5. **Plano** (ACT-0): montar `T06` com dono e prazos de SCM-017 e plano de adoção gradual (lockfile e SBOM primeiro, depois assinatura e verificação).
6. **⛔ PARE — aprovação:** obter aprovação explícita antes de: ativar bloqueio de pacotes no *proxy* compartilhado, tornar a verificação de assinatura bloqueante em produção, atualizar dependências major em produção, reescrever histórico ou revogar tokens de CI. Mudanças em produção exigem `T07` e `T08`.
7. **Corrigir em etapas** (ACT-4 em dev/ACT-5 em homologação): modo de aviso antes do bloqueio; atualizações em lotes pequenos com testes; manter caminho de reversão.
8. **Revalidar** (ACT-2/ACT-3 com `T12` em homologação): repetir verificações e testes negativos; atualizar achados e SBOM. Artefato: `T11`.
9. **Operação contínua** (G7): SCA agendado, revisão trimestral de EOL e de exceções, exercício anual de SCM-018.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| SCA e advisories | OSV-Scanner, Grype, Trivy, Dependabot alerts, `npm audit`, `pip-audit` | ACT-2 | Bases divergem; registrar versão e data. Ausência de achado não prova ausência de vulnerabilidade. |
| Geração de SBOM | Syft, Trivy, cdxgen, ferramentas nativas do ecossistema | ACT-2 | Qualidade varia por ecossistema; comparar com *lockfile* e imagem. |
| Gestão de SBOM/VEX | Dependency-Track, GUAC | ACT-2 | Exigem armazenamento seguro de SBOMs; informações do inventário são sensíveis. |
| Reputação e pacotes maliciosos | OpenSSF Scorecard, OSV (`MAL-`), Socket, feeds do registry | ACT-2 | Detecção é probabilística; falso negativo possível. Consultas a APIs públicas enviam nomes de pacotes a terceiros: evitar nomes internos. |
| Atualização automática | Renovate, Dependabot | ACT-4 | Sem revisão, torna-se vetor de entrada; combinar com SCM-010 e SCM-C02. |
| Assinatura e proveniência | cosign, Sigstore, slsa-verifier, `gh attestation`, in-toto | ACT-2 | Verificar identidade e emissor, não apenas presença. Registro de transparência público expõe metadados de identidade. |
| Proxy/registry | Artifactory, Nexus, GitLab/GitHub Packages, CodeArtifact, Azure Artifacts | ACT-1/ACT-4 | Alteração de registry compartilhado exige aprovação. |
| Licenças | ScanCode, `license-checker`, relatório do Dependency-Track | ACT-2 | Resultado é triagem; decisão é jurídica. |
| Ciclo de vida | endoflife.date, advisories do fornecedor | ACT-2 | Dados externos; confirmar com o fornecedor. |
| Imagens | Trivy, Grype, Hadolint, crane/skopeo (digest) | ACT-2 | Escopo de runtime em M11. |

Verificar disponibilidade e autorização antes de usar; não instalar nem executar nada fora do escopo.

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Avaliação de dependências novas | E1 | Registro no PR/decisão | Sem dados pessoais de mantenedores além do identificador público. |
| Inventário/SBOM por release | E2 | Geração no build, armazenamento por *digest* | SBOM revela superfície de ataque: restringir acesso conforme política. |
| Relatório de SCA com versão de base | E2 | Execução da ferramenta | Sem credenciais de registry. |
| Configuração de índices, escopos e *proxy* | E2 | Arquivos e export de regras | Remover tokens de `.npmrc`/`pip.conf`. |
| Teste negativo (lockfile, nome interno, pacote novo, assinatura) | E3 | Execução com `T12` em ambiente de teste | Usar nomes fictícios; sem pacotes maliciosos reais. |
| Proveniência e verificação | E2 | `slsa-verifier`/`cosign verify` com identidade | Manter identidade e emissor esperados. |
| Assinatura rejeitada no deploy | E3 | Tentativa de deploy de artefato não assinado em homologação | Registrar ambiente e data. |
| Achados com datas e prazos | E2 | Export da ferramenta/ticket | Sem detalhes exploráveis em relatórios amplos. |
| VEX e relatório de licenças | E2 | Geração e validação de esquema | Revisão jurídica registrada à parte. |
| Procedimento e exercício de SCM-018 | E1/E2 | Documento e registro do exercício | Sem segredos. |

## 9. Critérios PASS/FAIL

**Agregação.** O domínio SCM é `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil estão `PASS` ou `NOT_APPLICABLE` justificado. A agregação e a decisão de gate seguem a regra 1 de `core/gates.md` §2 (qualquer requisito obrigatório em FAIL/PARTIAL reprova o gate, em qualquer perfil e severidade, salvo exceção vigente) e as regras de severidade de G5/G6; `NOT_TESTED` impede `PASS` e leva a `BLOQUEADO`. A lista abaixo é apenas destaque. O nível SLSA reportado é o menor nível comprovado, nunca o pretendido.

**Falhas que tipicamente são Crítico/Alto** (orientação; a severidade segue `risco-excecoes.md`):
- Pacote malicioso instalado em build ou ambiente com acesso a segredos (Crítico).
- Nome de pacote interno resolvível do registry público por terceiros (Alto/Crítico).
- Vulnerabilidade Crítica/Alta em dependência explorável, no KEV ou exposta à internet fora dos prazos de SCM-017.
- Deploy de produção aceita artefato sem assinatura ou com identidade não esperada (Alto em `P2`/`P3`).
- Build que resolve dependências em tempo de execução sem *lockfile* em produção (Alto).
- Imagem base por tag mutável de origem desconhecida em produção (Alto).
- Scripts de instalação de terceiros executando com segredos de CI (Alto).
- Ausência de capacidade de localizar sistemas afetados por componente comprometido (Alto).

## 10. Exceções e escalonamento

- **Podem ser excepcionados** (`EXC-NNN`, com prazo conforme `risco-excecoes.md`): componente EOL ou sem correção, com mitigação e isolamento; SLSA Build L3 para artefatos não críticos de `P3`; hashes no *lockfile* em ecossistemas sem suporte (compensar com *proxy* e fixação de versão); período de espera de SCM-C02 para correção Crítica (com revisão do *diff*); scripts de instalação necessários por pacote (lista revisada).
- **Não podem ser excepcionados:** manter pacote malicioso confirmado; confiar em assinatura sem verificar identidade; instalação com scripts de terceiros em job com segredos de produção; expor nome interno a *dependency confusion* sem mitigação; desativar o SCA para fazer o build passar.
- **Aprovação:** conforme a tabela da seção 8 de `core/risco-excecoes.md` (severidade residual × perfil); este módulo não a redefine.
- **Escalonar imediatamente** à segurança e abrir fluxo de incidente (M14): pacote malicioso instalado, componente crítico com exploração ativa (KEV), adulteração de artefato, suspeita de comprometimento de conta de publicação.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Instalação estrita por *lockfile* com hashes | Builds quebram por divergência ou hash desatualizado | Introduzir em ramo, regenerar *lockfile* com revisão | Reverter o *commit* de configuração e o *lockfile* anterior |
| Desativar scripts de instalação | Pacotes nativos deixam de compilar | Lista de exceções revisada; testar em CI | Permitir temporariamente o pacote específico, registrando o motivo |
| *Proxy* com bloqueio de pacotes novos | Atraso em correções legítimas | Exceção rápida com revisão para correções de segurança | Desativar a regra por pacote e registrar |
| Mudança de índice/escopo de pacotes | Falha de resolução em todos os projetos | Teste em um projeto piloto, depois ampliação; ⛔ PARE antes de alterar registry compartilhado | Restaurar a configuração anterior do gerenciador |
| Verificação de assinatura bloqueante no deploy | Deploys bloqueados por falha de verificação ou de serviço de transparência | Modo de auditoria antes do bloqueio; lista de identidades revisada; plano para indisponibilidade do serviço | Voltar ao modo de auditoria por `T07` e EXC com prazo |
| Fixar imagem por *digest* | Perda de correções automáticas da base | Renovate/Dependabot para *digest* e reconstrução mensal | Voltar ao *digest* anterior conhecido |
| Atualização em lote de dependências | Regressões funcionais | PRs pequenos, testes, *canary* | Reverter o PR e o *lockfile*; reimplantar o *digest* anterior |
| Remover/substituir componente EOL | Mudança de comportamento | Testes de regressão e *feature flag* | Reativar a versão anterior isolada, com EXC |

## 12. Exemplos seguros e anti-padrões

**Faça (exemplos):**

```text
# npm: instalação estrita e sem scripts de terceiros
npm ci --ignore-scripts

# pip: apenas hashes do lockfile e um único índice
pip install --require-hashes --index-url https://pypi.example.com/simple -r requirements.txt

# Dockerfile: base por digest, tag de versão como comentário
FROM registry.example.com/base/runtime@sha256:<DIGEST_EXAMPLE_ONLY>  # runtime 1.2.3

# Verificação de assinatura por identidade (não só presença)
cosign verify registry.example.com/app@sha256:<DIGEST_EXAMPLE_ONLY> \
  --certificate-identity-regexp '^https://github.com/ORG/REPO/.github/workflows/release.yml@refs/tags/v' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com
```

**Faça:** antes de aceitar uma sugestão de IA com `pip install <nome>`, confirmar o nome no registry, o repositório oficial, a idade e o número de versões do pacote.

**Não faça (anti-padrões):**
- `pip install --extra-index-url` com pacote interno de mesmo nome no índice público.
- `npm install` no CI sem *lockfile* ou com `^`/`latest` em produção.
- Instalar pacote sugerido por assistente de IA sem confirmar que existe e é o esperado.
- `curl https://example.com/install.sh | sh` no build sem versão e hash.
- Assinar artefatos e verificar apenas se "existe alguma assinatura".
- `FROM image:latest` em produção; copiar binários de terceiros para `vendor/` sem origem.
- Considerar a vulnerabilidade "inacessível" sem evidência e fechar o achado.
- Gerar SBOM uma vez e nunca reavaliá-lo contra novas vulnerabilidades.

## 13. Exemplo de atuação do agente

**Usuário:** "Vamos adicionar uma biblioteca de relatórios que o Copilot sugeriu. Pode instalar e subir?"

**Agente (modo `SB`, perfil assumido `P2`; premissa registrada):**
> Antes de instalar, verifiquei o nome sugerido (`ACT-2`, consulta pública somente leitura ao registry oficial, sem credencial, `E2`):
> - SCM-007: o pacote `report-lib-pro` **não existe** no registry; há um `reportlib-pro` criado há 6 dias, 1 versão, 40 downloads e sem repositório de origem. Sinais de *slopsquatting*/*typosquatting*: **não instalo**.
> - Alternativa: `reportlab` (mantido, última release recente, Scorecard 6,1/10; baixo em Code-Review). Registrei a avaliação (SCM-001) no PR; licença a confirmar com o jurídico (SCM-C05): `NOT_TESTED`; sem a licença confirmada, a avaliação está incompleta.
> - Preparei o PR com versão fixada, *lockfile* com hashes e instalação com `--ignore-scripts` (SCM-004, SCM-005, SCM-008), sem mesclar.
>
> Estados: SCM-001 `PARTIAL` até a confirmação da licença (E1/E2); SCM-007 `PASS` para a alternativa; SCM-003 `PARTIAL` (SCA do PR passa, varredura agendada ainda não configurada); SCM-013/SCM-014/SCM-015 `NOT_TESTED` (pipeline fora do meu acesso).
> Artefatos: avaliação no PR, `T05` com 1 achado informativo.
>
> ⛔ **PARE:** a mesclagem e qualquer deploy passam por G2 (revisão humana) e G6. Confirma a troca para `reportlab`, ou prefere outra biblioteca?

## 14. Referências oficiais

- NIST SP 800-218 — Secure Software Development Framework (SSDF) v1.1 (v1.2 em draft) — NIST — https://csrc.nist.gov/pubs/sp/800/218/final — registro: REF-002. Práticas PS, PW e RV aplicadas a dependências, artefatos e vulnerabilidades.
- NIST SP 800-161 Rev. 1 Update 1 — Cybersecurity Supply Chain Risk Management Practices — NIST — https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final — registro: REF-018. Contexto de C-SCRM (SCM-001, SCM-C06, SCM-C07).
- NIST SP 800-204D — Software Supply Chain Security in DevSecOps CI/CD Pipelines — NIST — https://csrc.nist.gov/pubs/sp/800/204/d/final — registro: REF-020. Estratégias de integridade do build e dos artefatos.
- SLSA v1.2 (Build L0–L3 e Source L1–L4) — OpenSSF — https://slsa.dev/spec/v1.2/ — registro: REF-058. Níveis de proveniência (SCM-014).
- CycloneDX 1.7 (ECMA-424, 2ª edição) — OWASP CycloneDX / Ecma International — https://cyclonedx.org/specification/overview/ — registro: REF-059. Formato de SBOM e VEX (SCM-013, SCM-C04).
- SPDX — Linux Foundation — https://spdx.dev/ — registro: REF-060. Formato alternativo de SBOM e identificadores de licença.
- Sigstore — OpenSSF — https://www.sigstore.dev/ — registro: REF-061. Assinatura e verificação por identidade (SCM-015).
- OpenSSF Scorecard — OpenSSF — https://scorecard.dev/ — registro: REF-062. Sinais de manutenção e postura (SCM-001, SCM-005).
- CISA Known Exploited Vulnerabilities (KEV) Catalog — CISA — https://www.cisa.gov/known-exploited-vulnerabilities — registro: REF-063. Priorização em SCM-017.
- FIRST EPSS — FIRST — https://www.first.org/epss/ — registro: REF-068. Probabilidade de exploração como insumo de priorização.
- NIST SP 800-61 Rev. 3 — Incident Response Recommendations — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Resposta a componente comprometido (SCM-018).
- NIST SP 800-190 — Application Container Security Guide — NIST — https://csrc.nist.gov/pubs/sp/800/190/final — registro: REF-019. Imagens base (SCM-016).
- NIST SP 800-40 Rev. 4 — Enterprise Patch Management Planning — NIST — https://csrc.nist.gov/pubs/sp/800/40/r4/final — registro: REF-012. Princípios de priorização de correções.
- OWASP Top 10 CI/CD Security Risks — OWASP — https://owasp.org/www-project-top-10-ci-cd-security-risks/ — registro: REF-042. Riscos de dependências e pipeline.
- OWASP Top 10 for LLM Applications 2026 — OWASP GenAI Security Project — https://genai.owasp.org/top-10-for-llm-applications-2026/ — registro: REF-039. Pacotes sugeridos por IA e cadeia de suprimentos.
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Inventário e gestão de software de terceiros.
- OWASP SAMM v2 — OWASP — https://owaspsamm.org/ — registro: REF-045. Maturidade de práticas de dependências.
- MITRE ATT&CK v20 — MITRE — https://attack.mitre.org/ — registro: REF-048. Técnica Supply Chain Compromise.
- EU Cyber Resilience Act — Regulamento (UE) 2024/2847 — União Europeia — https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act — registro: REF-083. Obrigações de fabricantes (SCM-C07).
- OSV (Open Source Vulnerabilities) e in-toto — OpenSSF / CNCF — https://osv.dev/ ; https://in-toto.io/ — registro: REF-125. Base de advisories e formato de atestações.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M11 — Cloud, containers e IaC | Enforcement de assinatura/proveniência por admission control; varredura de runtime e de IaC | SCM-015, SCM-016 |
| M12 — DevSecOps e CI/CD | Pipeline, *runners*, registries, ações fixadas e *checks* obrigatórios que executam os controles de SCM | SCM-003, SCM-004, SCM-005, SCM-014, SCM-019 |
| M14 — Logging e resposta | Fluxo de incidente para pacote malicioso e comprometimento | SCM-018 |
| M17 — Terceiros e fornecedores | *Due diligence* e cláusulas; M13 consome o SBOM/VEX técnico | SCM-C06 |
| M18 — IA/LLM e agentes | Pacotes sugeridos por IA e cadeia de suprimentos de modelos | SCM-007 |
| M20 — Testes e auditoria | Programa de varredura contínua e verificação de correções | SCM-003, SCM-017 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente DevSecOps & Supply Chain (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-005, RC-007, RC-008, RC-021, RC-027 a RC-036, RC-081) |
