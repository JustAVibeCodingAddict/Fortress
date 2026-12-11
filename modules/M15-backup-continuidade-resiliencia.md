# M15 — Backup, continuidade, resiliência e recuperação

| Campo | Valor |
|---|---|
| ID | M15 |
| Código de requisitos | RES |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Detection, Incident Response & Resilience |
| Autor | Subagente Detection, Incident Response & Resilience (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | BIA, RTO/RPO/MTPD, backup 3-2-1-1-0, proteção e isolamento de backups, testes de restauração, DR e failover, alta disponibilidade, resiliência a ransomware, BCP, dependências de terceiros, exercícios e eliminação de dados pessoais em backups |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), [T07](../templates/T07-aprovacao-mudanca.md), [T08](../templates/T08-plano-rollback.md), [T12](../templates/T12-autorizacao-regras-engajamento.md), [T13](../templates/T13-registro-incidente.md), [M07](M07-dados-criptografia-chaves-segredos.md), [M08](M08-bancos-caches-filas-armazenamento.md), [M10](M10-redes-dns-tls-segmentacao.md), [M11](M11-cloud-containers-kubernetes-iac.md), [M14](M14-logging-deteccao-resposta.md), [M16](M16-privacidade-protecao-dados.md), [M17](M17-terceiros-fornecedores.md) |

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

---

## 1. Objetivo e escopo

**Objetivo.** Garantir que a organização consiga recuperar dados, configurações e serviços críticos dentro de metas explícitas (RTO, RPO, MTPD) após falha, erro humano, desastre ou ataque (em especial ransomware que visa também os backups), e que essa capacidade seja **comprovada por restauração**, não presumida pelo sucesso de jobs.

**Cobre:** análise de impacto no negócio (BIA); metas de recuperação; escopo e estratégia de backup (3-2-1-1-0); criptografia e isolamento de backups; monitoramento de jobs; testes de restauração; DR com runbooks e failover; alta disponibilidade; capacidade; resiliência a ransomware e recuperação em ambiente limpo; BCP (pessoas, processos, comunicação alternativa); dependências de terceiros críticos; exercícios; chaos engineering condicional; validação da recuperação; documentação offline; eliminação de dados pessoais em relação aos backups.

**Não cobre (módulo dono):**
- Algoritmos, KMS/HSM e ciclo de vida de chaves e segredos — M07 (aqui exige-se a separação e o *escrow* das chaves de backup).
- *Hardening* de bancos, filas e armazenamento, e replicação específica de motor — M08.
- Mitigação de DDoS e capacidade de borda — M10.
- Habilitação e organização de contas cloud e IaC — M11.
- Resposta a incidentes, forense e comunicação — M14 (RES coordena a recuperação com o comandante do incidente).
- Base legal, retenção e direitos dos titulares sobre dados pessoais — M16.
- Due diligence e contratos de fornecedores — M17. Segurança física de instalações — M19.

**Tipos de sistema abrangidos:** aplicações e bancos de dados, infraestrutura cloud e *on-premises*, SaaS corporativo (suítes de escritório, repositórios de código, tíquetes), endpoints com dados críticos, pipelines e configurações.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Ransomware com destruição de backups (ATT&CK: *Inhibit System Recovery*, *Data Encrypted for Impact*) | Invasor com credencial administrativa apaga *snapshots* e repositórios de backup | Perda total de dados; pagamento de resgate | RES-004, RES-006, RES-011 |
| Backup nunca restaurado | Jobs "verdes" mas arquivos corrompidos ou incompletos | Falha na hora do desastre | RES-007, RES-008, RES-009, RES-010 |
| Metas irreais | RTO de 1 hora prometido, restauração real leva 3 dias | Indisponibilidade acima do tolerável | RES-001, RES-002, RES-009 |
| Escopo incompleto | IaC, segredos, SaaS e configurações fora do backup | Impossibilidade de reconstruir | RES-003 |
| Perda das chaves de backup | Chave só no ambiente comprometido | Backups ilegíveis | RES-005 |
| Falha regional ou de provedor | Região indisponível; fornecedor crítico fora do ar | Interrupção prolongada | RES-012 a RES-014, RES-017 |
| Erro humano ou exclusão acidental | Tabela apagada por *script* | Perda de dados | RES-004, RES-008 |
| Restauração reintroduz o ataque | Backup contém persistência do invasor | Reinfecção | RES-010, RES-011 |
| Falta de pessoas ou meios de comunicação | Sem e-mail e sem contatos durante a crise | Resposta descoordenada | RES-016, RES-018, RES-019 |
| Dado pessoal eliminado reaparece | Restauração recoloca registro excluído a pedido do titular | Violação de direitos | RES-020 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo sistema cuja indisponibilidade ou perda de dados cause dano ao negócio, a clientes ou a obrigações legais.

**`NOT_APPLICABLE`** só com justificativa factual: por exemplo, RES-013 (failover de região) quando o BIA registra que o serviço tolera RTO de vários dias e a restauração a partir de backup atende ao MTPD; RES-014 (HA sem ponto único de falha) para sistemas classificados como não críticos no BIA. Dados efêmeros e totalmente reconstruíveis (cache, artefatos de *build* reproduzíveis) ficam fora do escopo de backup com a reprodutibilidade evidenciada.

| Perfil | Profundidade |
|---|---|
| `P1` | BIA simples (lista de dados e serviços críticos com RTO/RPO declarados); backup automático com cópia em outra conta ou local e *versionamento*/proteção contra exclusão; restauração testada ao menos anualmente com amostra; documentação mínima offline |
| `P2` | BIA formal; 3-2-1-1-0 para sistemas críticos; backups criptografados com chaves separadas e conta isolada; monitoramento de jobs; restauração periódica e restauração completa anual dos críticos com RTO medido; DR com runbooks; exercício anual |
| `P3` | Tudo de `P2` com HA sem ponto único de falha para críticos, failover de região/site exercitado, testes de restauração trimestrais por amostra e restauração completa semestral dos mais críticos, exercícios semestrais incluindo falha de terceiros críticos e recuperação a partir de cenário de ransomware; ver DET-023 para integração com a resposta |

Sem informação, assumir `P2` e registrar a premissa ([triagem-perfis.md](../core/triagem-perfis.md)).

## 4. Requisitos obrigatórios

#### RES-001 — Análise de impacto no negócio (BIA)
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Toda organização ou sistema com dados ou serviços relevantes.
- **Requisito:** Realizar e manter uma BIA que liste processos e sistemas críticos, suas dependências (internas, de terceiros, de dados), o impacto da indisponibilidade ao longo do tempo (financeiro, legal, operacional, reputacional) e, por processo crítico, o **MTPD** (tempo máximo tolerável de interrupção), o **RTO** (tempo alvo de recuperação) e o **RPO** (perda máxima tolerável de dados), sempre com RTO < MTPD; revisar a BIA ao menos anualmente e a cada mudança relevante de arquitetura ou de negócio. Em `P1`, uma tabela de uma página aprovada pelo dono do negócio atende.
- **Verificação:** ACT-1: ler a BIA, conferir que cada sistema crítico do inventário (T02) tem dono, MTPD, RTO, RPO, dependências e data de revisão; ACT-1: comparar 3 dependências declaradas com a arquitetura real.
- **Evidência:** BIA aprovada com data (E1); comparação com o inventário (E2).
- **PASS:** Todos os sistemas críticos têm MTPD, RTO < MTPD, RPO, dono e dependências, revisão em até 12 meses.
- **FAIL:** Sistema crítico sem metas, RTO maior que MTPD, ou BIA sem aprovação do dono do negócio. PARTIAL quando a BIA existe mas está vencida ou sem dependências.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-34 Rev. 1 (BIA); ISO 22301; NIST CSF 2.0 (ID.AM, GV.OC); ISO/IEC 27002:2022 (5.29, 5.30)

#### RES-002 — Metas de RTO/RPO traduzidas em arquitetura e frequência de backup
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas críticos da BIA.
- **Requisito:** Para cada sistema crítico, demonstrar que a frequência de backup ou replicação é menor ou igual ao RPO, e que a estratégia de recuperação (restauração, *warm standby*, ativo-ativo) cumpre o RTO com margem registrada; registrar a lacuna formal (exceção) quando a arquitetura não atende às metas.
- **Verificação:** ACT-1: comparar RPO/RTO da BIA com a agenda de backup/replicação e com os tempos medidos de restauração (RES-008, RES-009).
- **Evidência:** Matriz meta-versus-capacidade (E2).
- **PASS:** Frequência ≤ RPO e RTO medido ≤ RTO alvo para todos os críticos, ou exceção vigente para cada lacuna.
- **FAIL:** Frequência maior que o RPO sem exceção, ou RTO medido maior que o alvo sem plano. PARTIAL quando não há medição de RTO.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-34 Rev. 1; NIST SP 800-53 Rev. 5 (CP-2, CP-9, CP-10); CIS Controls v8.1 (11)

#### RES-003 — Escopo completo de backup
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema crítico e todos os repositórios de dados da BIA.
- **Requisito:** Manter inventário do que é copiado, contemplando: bancos e armazenamentos de objetos (conforme M08); configurações de sistemas e de plataformas; código de IaC, repositórios de código e estado da IaC (M11, M12); material de recuperação de chaves e segredos (*escrow* sob M07, nunca em texto claro no mesmo local dos dados); documentação e runbooks; dados de SaaS (suíte de escritório e e-mail, repositórios de código hospedados, gestor de tíquetes, IdP), tratando a redundância do provedor como não equivalente a backup sob controle da organização; cada item tem dono, método, frequência e retenção. Itens fora do escopo são justificados por reprodutibilidade ou por irrelevância.
- **Verificação:** ACT-1: comparar o inventário de ativos e de dados (T02, M07) com a lista de objetos de backup e apontar lacunas; ACT-1: conferir para 3 sistemas SaaS a existência de cópia exportada ou serviço de backup sob controle da organização.
- **Evidência:** Inventário de backup versus ativos (E2); configuração dos serviços de backup de SaaS (E2).
- **PASS:** Todo ativo crítico, configuração, IaC, *escrow* de chaves e SaaS crítico está no escopo ou com justificativa registrada.
- **FAIL:** Item crítico sem cópia (ex.: dados de SaaS crítico sem backup independente, estado de IaC ausente). PARTIAL quando o inventário cobre parte dos itens.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-9); CIS Controls v8.1 (11); ISO/IEC 27002:2022 (8.13); NIST CSF 2.0 (PR.DS)

#### RES-004 — Estratégia 3-2-1-1-0
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Dados e configurações críticos. Em `P1`, aplicam-se ao menos 3 cópias com 1 em local/conta separado e protegida contra exclusão.
- **Requisito:** Manter, para dados críticos, ao menos 3 cópias dos dados (produção + 2 backups), em 2 tipos ou serviços de armazenamento distintos, com 1 cópia fora do local/conta/região de produção, 1 cópia imutável ou offline (object lock, WORM ou mídia desconectada) e 0 erros após verificação automática de integridade e testes de restauração (RES-008). O modo `governance` de *object lock* só conta como imutável para esta verificação se nenhuma identidade do domínio de produção tiver permissão de *bypass* (RES-006); caso contrário, exigir modo `compliance`/*vault lock*. Em `P2`/`P3`, a cópia imutável tem retenção de bloqueio maior ou igual à janela de detecção de comprometimento definida no plano (mínimo de 30 dias, salvo decisão registrada).
- **Verificação:** ACT-1: inspecionar a configuração de cópias, locais, tipo de armazenamento, modo de imutabilidade e retenção; ACT-1: confirmar o relatório de verificação de integridade mais recente.
- **Evidência:** Diagrama e configuração das cópias (E2); relatório de integridade (E2).
- **PASS:** As cinco condições (3, 2, 1, 1, 0) comprovadas por sistema crítico.
- **FAIL:** Menos de 3 cópias, todas na mesma conta ou domínio de administração, ausência de cópia imutável/offline, ou erro de integridade não resolvido. PARTIAL quando faltam 1 ou 2 das condições para parte dos sistemas.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-6, CP-9); CIS Controls v8.1 (11); NIST CSF 2.0 (PR.DS-11); CISA (orientações de resiliência a ransomware)

#### RES-005 — Criptografia de backups e separação de chaves
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todos os backups, inclusive fitas, mídias e exportações de SaaS.
- **Requisito:** Criptografar backups em repouso e em trânsito conforme a política de M07; usar chaves distintas das de produção e armazenadas em cofre/KMS sob administração diferente da dos dados de origem; manter cópia de recuperação (*escrow*) das chaves e senhas dos repositórios de backup fora do ambiente de produção e fora do alcance do mesmo conjunto de credenciais administrativas, com procedimento de custódia dupla; a perda da chave é tratada como perda do backup.
- **Verificação:** ACT-1: inspecionar a configuração de criptografia, o local das chaves e as políticas de acesso ao cofre; ACT-3 (com T12, HML): restaurar um backup de teste em ambiente isolado usando somente o material de *escrow*.
- **Evidência:** Configuração de criptografia e de chaves (E2); registro de restauração com o material de *escrow* (E3 em `P2`/`P3`).
- **PASS:** Backups cifrados, chaves separadas, *escrow* funcional comprovado por restauração.
- **FAIL:** Backup sem criptografia, chave de backup no mesmo domínio administrativo dos dados de origem, ou *escrow* inexistente/não testado. PARTIAL quando a criptografia existe e o *escrow* não foi testado.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-57 Part 1 Rev. 5; NIST SP 800-53 Rev. 5 (CP-9(8), SC-28); ISO/IEC 27002:2022 (8.13, 8.24)

#### RES-006 — Isolamento do acesso aos backups
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas de backup, repositórios e consoles de gerenciamento.
- **Requisito:** Separar credenciais e conta/projeto/domínio administrativo dos backups do domínio de produção (nenhuma conta de administração de produção pode apagar backups); exigir MFA resistente a phishing nos consoles de backup (em `P2`/`P3`); aplicar proteção contra exclusão (object lock, retenção bloqueada, aprovação de dois operadores para exclusão ou redução de retenção); restringir rede de acesso ao repositório; alertar (DET-012) exclusão, alteração de retenção e desativação de jobs.
- **Verificação:** ACT-1: inspecionar identidades com permissão de exclusão e de alteração de retenção, política de objeto e alertas; ACT-3 (com T12, somente HML/ambiente de teste): com credencial de produção de teste, tentar apagar objeto de backup de teste e reduzir retenção, confirmando recusa e alerta.
- **Evidência:** Lista de permissões (E2); teste negativo de exclusão e de redução de retenção (E3).
- **PASS:** Nenhuma identidade de produção apaga backups; testes recusados e alertados.
- **FAIL:** Conta de produção consegue apagar backups ou reduzir retenção, ou console sem MFA. PARTIAL quando há isolamento mas sem alerta.
- **Gates:** G1, G5, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-9, AC-6, AU-9); CIS Controls v8.1 (11); NIST CSF 2.0 (PR.AA, PR.DS); ATT&CK (Inhibit System Recovery)

#### RES-007 — Monitoramento de jobs de backup
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todos os jobs e replicações.
- **Requisito:** Monitorar o resultado e a duração de cada job, alertando falha, atraso, ausência de execução, queda abrupta de tamanho ou de quantidade de objetos e verificação de integridade com erro; o alerta chega ao responsável com prazo de tratamento (falha de job crítico tratada em até 1 dia útil); o monitor de ausência de execução independe do próprio agente de backup (ver DET-009).
- **Verificação:** ACT-1: ler as regras, o histórico de alertas e tratativas dos últimos 30 dias; ACT-3 (com T12, ambiente de teste): desativar um job de teste e confirmar alerta de ausência.
- **Evidência:** Regras e histórico de tratativas (E2); teste de ausência (E3 em `P2`/`P3`).
- **PASS:** Todos os jobs críticos monitorados, falhas tratadas no prazo e teste de ausência gera alerta.
- **FAIL:** Job crítico sem monitor ou falhas sem tratativa por mais de 1 dia útil. PARTIAL quando falta alerta de ausência ou de anomalia de tamanho.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-9, SI-4); CIS Controls v8.1 (11); NIST CSF 2.0 (PR.DS-11, DE.CM)

#### RES-008 — Testes periódicos de restauração
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todos os backups de dados críticos.
- **Requisito:** Restaurar periodicamente amostras de cada classe de dado crítico (banco, objetos, configuração, SaaS) em ambiente isolado, com frequência mínima anual (`P1`), semestral (`P2`) ou trimestral (`P3`), medindo o tempo e verificando a integridade (contagens, somas de verificação, consulta de negócio); restauração que sobrescreve dados em produção **nunca** é teste: é executada apenas em ambiente separado ou com T07 aprovado.
- **Verificação:** ACT-1: ler os registros dos testes (data, amostra, tempo, resultado, ambiente); ACT-3 (com T12, ambiente isolado): repetir 1 restauração por amostragem e comparar com o registro.
- **Evidência:** Registro de restauração com *hash*/contagens e tempo (E3).
- **PASS:** Testes no ciclo, em ambiente isolado, com integridade verificada e falhas registradas e corrigidas.
- **FAIL:** Nenhuma restauração testada no ciclo, teste que sobrescreveu dados de produção sem T07, ou falha sem correção. PARTIAL quando só parte das classes foi testada.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-34 Rev. 1; NIST SP 800-53 Rev. 5 (CP-4, CP-9(1)); CIS Controls v8.1 (11)

#### RES-009 — Restauração completa de sistemas críticos e RTO real
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas críticos da BIA.
- **Requisito:** Executar ao menos anualmente (`P2`) e semestralmente (`P3`, para os de maior criticidade) a restauração completa de cada sistema crítico (infraestrutura, dados, configurações, segredos e dependências) em ambiente isolado ou de DR, a partir somente de backups e documentação disponíveis offline, medindo o RTO e o RPO reais e comparando com a BIA; atrasos e falhas geram plano de ação com dono e prazo; ⛔ PARE: qualquer teste que sobrescreva dados reais ou desvie tráfego de produção exige T07 aprovado e janela.
- **Verificação:** ACT-1: ler o relatório do último exercício completo; ACT-3 (com T12, ambiente isolado): acompanhar ou repetir parte da restauração com cronômetro.
- **Evidência:** Relatório com RTO/RPO medidos por sistema, comparação com a BIA e ações (E3).
- **PASS:** Restauração completa no ciclo, RTO/RPO medidos dentro das metas ou com plano e exceção vigentes.
- **FAIL:** Nenhuma restauração completa no ciclo, ou RTO medido acima do MTPD. PARTIAL quando a restauração foi parcial ou o RTO excede o alvo mas não o MTPD.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-34 Rev. 1; NIST SP 800-53 Rev. 5 (CP-4, CP-10); ISO 22301

#### RES-010 — Validação da recuperação (integridade e varredura)
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Qualquer restauração para uso real e testes completos (RES-009).
- **Requisito:** Antes de recolocar dados restaurados em produção, validar integridade (somas de verificação, consistência referencial, contagens contra o último estado conhecido) e executar varredura de *malware* e de indicadores de comprometimento nos dados e imagens restaurados em segmento isolado; documentar o ponto de restauração escolhido (último ponto comprovadamente limpo, definido com o comandante do incidente em caso de ataque) e a aprovação de retorno ao serviço.
- **Verificação:** ACT-1: ler o roteiro de validação e o registro da última restauração; ACT-3 (com T12, ambiente isolado): restaurar amostra com arquivo de teste inócuo reconhecido por antimalware (tipo de arquivo de teste padrão da indústria) e confirmar detecção.
- **Evidência:** Registro de validação com resultados (E2); teste de detecção na restauração (E3).
- **PASS:** Validação e varredura executadas e registradas antes do retorno; detecção comprovada.
- **FAIL:** Retorno ao serviço sem validação, ou ponto de restauração sem critério. PARTIAL quando só a integridade, sem varredura, é validada.
- **Gates:** G5, G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST SP 800-34 Rev. 1; NIST CSF 2.0 (RC.RP)

#### RES-011 — Resiliência a ransomware e recuperação em ambiente limpo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema; em `P1`, atende a combinação de RES-004 e RES-006 e um plano curto de recuperação.
- **Requisito:** Manter plano de recuperação de ransomware, coordenado com o playbook de M14 (DET-019), que defina: critérios para decidir restaurar versus reconstruir; reconstrução a partir de IaC e imagens confiáveis em conta/rede limpas (não sobre o ambiente comprometido); credenciais e segredos novos antes do retorno (M07); preservação de evidências antes de recriar (DET-020); ordem de recuperação por dependência (identidade, rede, dados, aplicações); e a autoridade do comandante do incidente para liberar cada etapa. Os backups imutáveis e fora do domínio administrativo comprometido são a fonte primária; ⛔ PARE antes de qualquer ação em produção do incidente: depende de ordem do comandante.
- **Verificação:** ACT-1: ler o plano, a ordem de recuperação e as dependências; ACT-3 (com T12, exercício em ambiente isolado): simular a reconstrução de um serviço crítico em conta limpa a partir de IaC e backups.
- **Evidência:** Plano aprovado (E1); relatório do exercício de reconstrução com tempo (E3 em `P2`/`P3`).
- **PASS:** Plano vigente, reconstrução exercitada no ciclo anual (`P2`/`P3`) e dentro do MTPD.
- **FAIL:** Plano ausente, recuperação dependente de credenciais ou conta do ambiente comprometido, ou ordem de recuperação indefinida. PARTIAL quando o plano existe mas sem exercício.
- **Gates:** G1, G5, G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST CSF 2.0 (RC.RP, RC.CO); CISA (orientações de ransomware); NIST SP 800-34 Rev. 1

#### RES-012 — Planos de DR e runbooks
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistemas críticos. Em `P1`, um runbook de uma página por sistema crítico atende.
- **Requisito:** Manter plano de recuperação de desastres com runbook executável por sistema crítico: pré-requisitos, acessos de emergência, ordem de passos, dependências, comandos ou automações, validação, critérios de retorno ao serviço e *rollback* (T08); cada runbook tem dono, data de revisão (anual) e é atualizado após cada mudança relevante de arquitetura e após cada teste.
- **Verificação:** ACT-1: ler os runbooks e conferir os campos; seguir um deles em leitura, sem executar, apontando passos ambíguos ou dependentes de acesso inexistente.
- **Evidência:** Runbooks versionados (E1); registro de revisão (E1).
- **PASS:** Todo sistema crítico tem runbook completo e revisado em 12 meses, executável sem conhecimento tácito.
- **FAIL:** Sistema crítico sem runbook, ou runbook que depende de pessoa única ou de sistema que cai junto. PARTIAL quando há runbook desatualizado.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-34 Rev. 1; NIST SP 800-53 Rev. 5 (CP-2, CP-10); ISO 22301

#### RES-013 — Failover de região ou site
- **Nível:** OBRIGATÓRIO
- **Perfis:** P3
- **Aplicabilidade:** Sistemas cujo RTO ou MTPD é menor que o tempo medido de restauração a partir de backup, ou classificados como críticos em `P3`.
- **Requisito:** Definir e exercitar o failover para região, zona ou site alternativo, incluindo dados replicados dentro do RPO, DNS e tráfego (M10), identidade, segredos e chaves disponíveis na região alternativa, e o procedimento de retorno (*failback*); realizar o exercício ao menos anualmente. ⛔ PARE: failover real em produção exige T07 aprovado, janela, comunicação e critérios de parada; sem isso o teste é em ambiente de DR.
- **Verificação:** ACT-1: ler a arquitetura e os registros de exercício; ACT-3 (com T12 e T07 quando em produção): acompanhar o exercício e medir o RTO.
- **Evidência:** Relatório do exercício de failover com RTO/RPO medidos (E3).
- **PASS:** Failover e failback exercitados no ciclo, dentro do RTO.
- **FAIL:** Failover nunca exercitado ou dependência de componente existente apenas na região primária. PARTIAL quando o failover cobre dados mas não identidade, segredos ou DNS.
- **Gates:** G5, G6, G7
- **Referências:** NIST SP 800-34 Rev. 1; NIST SP 800-53 Rev. 5 (CP-6, CP-7, CP-10); ISO 22301; NIST CSF 2.0 (RC.RP)

#### RES-014 — Alta disponibilidade sem ponto único de falha
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas críticos com RTO inferior a 4 horas.
- **Requisito:** Eliminar pontos únicos de falha dos sistemas críticos em camadas de computação, dados, rede, DNS, identidade e energia/provedor (por zonas ou instâncias redundantes), documentando por sistema os pontos únicos remanescentes com exceção ou plano; validar com teste de falha de componente em ambiente de teste ou durante exercício.
- **Verificação:** ACT-1: revisar o diagrama de arquitetura e a configuração (múltiplas zonas, réplicas, balanceamento) por sistema crítico; ACT-3 (com T12, HML): desligar um componente redundante de teste e confirmar continuidade do serviço.
- **Evidência:** Diagrama e configuração com análise de ponto único de falha (E2); teste de falha de componente (E3).
- **PASS:** Nenhum ponto único de falha sem exceção e o teste mantém o serviço.
- **FAIL:** Ponto único de falha não documentado em sistema crítico, ou teste que causa indisponibilidade. PARTIAL quando a redundância existe só em parte das camadas.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-2, SC-6); NIST CSF 2.0 (PR.IR); NIST SP 800-34 Rev. 1

#### RES-015 — Capacidade e resiliência a picos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas críticos de produção e ambientes de DR.
- **Requisito:** Dimensionar produção e DR para a carga prevista com margem registrada (ex.: 30% acima do pico medido) e para a carga de recuperação (reprocessamento, sincronização); monitorar utilização e cotas de recursos (inclusive limites de contas cloud) com alerta antes de 80% do limite; a mitigação de DDoS é de M10. Testes de carga seguem o programa de M20. O agente nunca executa carga ou estresse em produção (PRH-01); a equipe responsável pode conduzir testes de capacidade com salvaguardas próprias; o agente planeja (ACT-0).
- **Verificação:** ACT-1: ler o planejamento de capacidade, cotas, tendências e a configuração de DR.
- **Evidência:** Relatório de capacidade com margem e cotas (E2).
- **PASS:** Margem e alertas de limite configurados, DR dimensionado para a carga de recuperação.
- **FAIL:** Cotas insuficientes no ambiente de DR, ou sem monitoramento de capacidade em sistema crítico. PARTIAL quando falta dimensionamento para recuperação.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-2, SC-5); NIST CSF 2.0 (PR.IR)

#### RES-016 — Plano de continuidade de negócios (BCP): pessoas, processos e comunicação alternativa
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo processo crítico da BIA. Em `P1`, um plano curto atende.
- **Requisito:** Manter BCP que defina, para cada processo crítico: papéis e substitutos (inclusive para indisponibilidade de pessoas-chave), procedimentos manuais ou de contorno suportados pelo MTPD, locais e meios alternativos de trabalho, canal de comunicação alternativo e independente da infraestrutura afetada (com contatos de equipe, clientes, fornecedores e autoridades), e critérios de ativação e de encerramento com autoridade nomeada; revisar ao menos anualmente e após cada exercício ou ativação.
- **Verificação:** ACT-1: ler o plano; testar por amostra 5 contatos e a ativação do canal alternativo.
- **Evidência:** BCP aprovado com data (E1); registro do teste de contatos e do canal (E1).
- **PASS:** BCP vigente com papéis e substitutos, procedimentos de contorno e canal alternativo testado em 12 meses.
- **FAIL:** Ausência de BCP, ou dependência de uma única pessoa ou do canal que cai com o ambiente. PARTIAL quando faltam procedimentos de contorno ou teste do canal.
- **Gates:** G1, G7
- **Referências:** ISO 22301; NIST SP 800-34 Rev. 1; ISO/IEC 27002:2022 (5.29, 5.30); NIST CSF 2.0 (RC.CO)

#### RES-017 — Dependências de terceiros na continuidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas que dependem de provedores cloud, SaaS, MSP, DNS, pagamentos ou outros terceiros listados na BIA (due diligence em M17).
- **Requisito:** Mapear, na BIA, os terceiros críticos e seus RTO/RPO contratados; confirmar que os compromissos do fornecedor cobrem o RTO/RPO do processo, que há alternativa (contorno manual, segundo fornecedor ou plano de saída) e meios de exportar dados em formato utilizável; incluir a indisponibilidade de um terceiro crítico em pelo menos um exercício por ano (`P2`) ou por semestre (`P3`).
- **Verificação:** ACT-1: comparar a lista de terceiros da BIA com SLAs/contratos e com o plano de saída; ler o registro do exercício.
- **Evidência:** Matriz terceiro versus RTO/RPO (E1); evidência de exportação de dados (E2).
- **PASS:** Todo terceiro crítico tem compromisso compatível, alternativa e exportação testada ou lacuna sob exceção.
- **FAIL:** Terceiro crítico sem alternativa nem exportação, ou RTO do fornecedor maior que o do processo sem exceção. PARTIAL quando a exportação nunca foi testada.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-161 Rev. 1; ISO 22301; NIST CSF 2.0 (GV.SC); Resolução CMN nº 4.893/2021 (setor financeiro; validar no BCB)

#### RES-018 — Exercícios de continuidade e recuperação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo plano de BCP/DR.
- **Requisito:** Realizar exercícios de mesa e técnicos conforme o perfil — `P1`: um exercício de mesa a cada 12 meses; `P2`: anual, com ao menos um cenário de perda de dados ou ransomware; `P3`: semestral, alternando mesa e técnico e incluindo falha de região e de terceiro crítico — com objetivos, participantes, cronômetro, falhas encontradas e ações com dono e prazo; os resultados atualizam BIA, runbooks e BCP. Exercícios que toquem produção seguem as regras de ⛔ PARE e T07.
- **Verificação:** ACT-1: ler os relatórios dos exercícios e o acompanhamento das ações.
- **Evidência:** Relatórios de exercício (E1; E3 para exercícios técnicos).
- **PASS:** Exercícios no ciclo e ≥ 80% das ações dentro do prazo.
- **FAIL:** Nenhum exercício no ciclo, ou ações críticas vencidas sem exceção. PARTIAL quando o exercício ocorre sem registro de ações.
- **Gates:** G7
- **Referências:** NIST SP 800-34 Rev. 1; NIST SP 800-53 Rev. 5 (CP-3, CP-4); ISO 22301; NIST CSF 2.0 (ID.IM)

#### RES-019 — Documentação de recuperação disponível offline
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Planos, runbooks, diagramas, inventário de sistemas, contatos e procedimentos de acesso de emergência.
- **Requisito:** Manter cópias atualizadas dessa documentação em local acessível sem os sistemas de produção e de identidade (impressa, mídia cifrada ou conta independente), com custódia definida e revisão a cada 6 meses; as cópias que contêm segredos seguem o *escrow* de RES-005 e M07, e as credenciais *break-glass* são reguladas por M04.
- **Verificação:** ACT-1: localizar as cópias, conferir data e conteúdo mínimo; ACT-1: confirmar que o acesso à cópia não depende da identidade corporativa.
- **Evidência:** Registro de cópia offline com data e custodiante (E1).
- **PASS:** Cópia offline completa, revisada em 6 meses e acessível sem a produção.
- **FAIL:** Documentação de recuperação apenas em sistema que depende da infraestrutura afetada. PARTIAL quando a cópia está desatualizada.
- **Gates:** G7
- **Referências:** NIST SP 800-34 Rev. 1; NIST SP 800-61 Rev. 3; ISO 22301

#### RES-020 — Retenção de backups e eliminação de dados pessoais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Backups que contenham dados pessoais.
- **Requisito:** Definir a retenção de cada classe de backup com base na necessidade de recuperação e na obrigação legal (a decisão de retenção de dados pessoais é de M16), limitar o prazo ao necessário e, ao restaurar dados, reaplicar as eliminações pendentes (registro de pedidos de eliminação mantido sem dados pessoais desnecessários) antes de recolocar os dados em uso; backups expiram automaticamente ao fim do prazo, exceto sob *legal hold* registrado; a destruição de mídia segue M07.
- **Verificação:** ACT-1: ler a tabela de retenção, a configuração de expiração e o procedimento de reaplicação de eliminações; ACT-3 (com T12, ambiente isolado): restaurar amostra e confirmar a reaplicação da eliminação de um registro de teste.
- **Evidência:** Tabela de retenção e configuração (E2); teste de reaplicação (E3 em `P2`/`P3`).
- **PASS:** Retenção definida e aplicada, e eliminações reaplicadas na restauração.
- **FAIL:** Backups mantidos sem prazo, ou restauração que reintroduz dados eliminados sem tratamento. PARTIAL quando o procedimento existe sem teste.
- **Gates:** G1, G7
- **Referências:** LGPD (arts. 15, 16 e 18); NIST SP 800-88; NIST SP 800-53 Rev. 5 (CP-9, SI-12); ISO/IEC 27002:2022 (8.10, 8.13)

#### RES-021 — Coordenação da recuperação com a resposta a incidentes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer recuperação decorrente de incidente de segurança.
- **Requisito:** Condicionar o início da restauração ou reconstrução à autorização do comandante do incidente (M14, DET-021), à preservação prévia de evidências (DET-020) e à escolha do ponto de restauração limpo; o agente de IA pode preparar runbooks e comandos, mas não executa restauração ou exclusão em produção sem ordem explícita e escopo; registrar no T13 as decisões, os horários (UTC) e as medições de RTO/RPO reais.
- **Verificação:** ACT-1: ler o T13 de um incidente ou exercício com recuperação e conferir ordem do comandante, preservação prévia e medições.
- **Evidência:** T13 com a sequência de decisões (E1).
- **PASS:** Recuperação precedida de autorização e preservação, medições registradas.
- **FAIL:** Restauração sobre sistema comprometido sem preservação ou sem ordem do comandante. PARTIAL quando faltam medições.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; NIST CSF 2.0 (RC.RP, RS.MA); ISO/IEC 27002:2022 (5.26)

## 5. Recomendações condicionais

#### RES-C01 — Chaos engineering e injeção de falhas
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Gatilho: `P3` com HA e failover implantados, equipe com observabilidade madura e RES-014 em `PASS`.
- **Requisito:** Executar experimentos de injeção de falhas primeiro em ambiente de não produção, com hipótese, métrica de estado estável, limite de raio de impacto e critério de parada automática; em produção, o experimento é conduzido pela equipe responsável, com autorização própria (T07 + T12), aprovação do dono do negócio, orçamento de erro, janela, plantão ciente, parada automática e *rollback* pronto; o agente apenas planeja (ACT-0) e acompanha (ACT-1) e nunca executa a injeção em produção (PRH-01). ⛔ PARE antes de qualquer experimento em produção. Estresse ou DoS em produção continuam proibidos ao agente.
- **Verificação:** ACT-1: ler o plano e os resultados; ACT-3 (com T12): acompanhar um experimento fora de produção (execução pela equipe responsável).
- **Evidência:** Plano e relatório do experimento (E3).
- **PASS:** Experimentos com hipótese, limites e parada, primeiro fora de produção; produção somente pela equipe responsável com autorização própria.
- **FAIL:** Experimento em produção sem autorização, sem aprovação do dono do negócio ou sem critério de parada.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-4); NIST CSF 2.0 (ID.IM)

#### RES-C02 — Cópia offline em mídia desconectada (air gap)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: dados com RPO baixo e alto valor para extorsão, ou impossibilidade de object lock no provedor.
- **Requisito:** Manter cópia periódica em mídia ou domínio fisicamente ou logicamente desconectado, com custódia registrada, rotação definida, criptografia (RES-005), transporte seguro e teste de leitura periódico.
- **Verificação:** ACT-1: inspecionar o procedimento de rotação e custódia e o último teste de leitura.
- **Evidência:** Registro de rotação e de testes (E1/E2).
- **PASS:** Cópia desconectada rotacionada no prazo e legível no último teste.
- **FAIL:** Mídia permanentemente conectada ou nunca testada.
- **Gates:** G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-6, CP-9); CIS Controls v8.1 (11)

#### RES-C03 — Restauração automatizada contínua
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: volume de backups ou frequência de mudança que inviabilize a verificação manual.
- **Requisito:** Automatizar restaurações de amostra em ambiente isolado com validação de integridade e relatório, falhando de forma visível e alertando; o ambiente isolado não tem acesso à produção.
- **Verificação:** ACT-1: ler a automação, o isolamento de rede e os relatórios dos últimos 30 dias.
- **Evidência:** Relatórios automatizados com verificação positiva e negativa de integridade (E3); sem essa verificação, no máximo PARTIAL.
- **PASS:** Execuções regulares com validação e alerta em falha.
- **FAIL:** Automação com acesso à produção ou relatórios ignorados.
- **Gates:** G7
- **Referências:** NIST SP 800-53 Rev. 5 (CP-4, CP-9(1))

#### RES-C04 — Replicação contínua e recuperação por ponto no tempo
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Gatilho: RPO inferior a 15 minutos.
- **Requisito:** Combinar replicação contínua com retenção de pontos anteriores (*point-in-time recovery*), pois a replicação propaga corrupção e exclusão; testar a recuperação a um ponto anterior ao erro; proteger o canal de replicação contra uso para propagar ransomware.
- **Verificação:** ACT-3 (com T12, ambiente isolado): recuperar a um ponto específico e conferir o estado.
- **Evidência:** Registro do teste de ponto no tempo (E3).
- **PASS:** Recuperação ao ponto desejado comprovada.
- **FAIL:** Apenas replicação síncrona sem pontos de recuperação.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-34 Rev. 1; NIST SP 800-53 Rev. 5 (CP-9, CP-10)

#### RES-C05 — Imutabilidade em modo de conformidade
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Gatilho: exigência regulatória de retenção inviolável, ou risco de insider com privilégio máximo.
- **Requisito:** Usar o modo de retenção que impede inclusive a exclusão pela conta raiz, após decisão registrada sobre o custo, a irreversibilidade e a incompatibilidade com eliminação de dados pessoais (RES-020; M16), e testar primeiro com dados e prazos curtos.
- **Verificação:** ACT-1: ler a decisão e a configuração; ACT-3 (com T12, bucket de teste): confirmar impossibilidade de exclusão antes do prazo.
- **Evidência:** Decisão registrada (E1); teste (E3).
- **PASS:** Modo definido com decisão e teste prévio.
- **FAIL:** Ativação irreversível sem decisão registrada.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AU-9, CP-9); NIST CSF 2.0 (PR.DS)

## 6. Procedimentos passo a passo

### 6.1 Secure Build
1. Conduzir a BIA e definir MTPD/RTO/RPO (RES-001, RES-002) com o dono do negócio (ACT-0/ACT-1). Artefato: BIA, T01/T02.
2. Projetar HA, DR e escopo de backup no desenho (RES-003, RES-014); incluir IaC, configurações e SaaS (ACT-4).
3. Provisionar backup 3-2-1-1-0, criptografia, conta isolada e alertas como código (RES-004 a RES-007) em DEV/HML (ACT-4/ACT-5); produção só com T07 (ACT-6) — ⛔ PARE antes de alterar produção.
4. Executar restauração em ambiente isolado antes do `G5` e medir tempos (RES-008, RES-009); em `P2`/`P3`, executar teste negativo de exclusão (ACT-3, T12, HML).
5. Escrever runbooks de DR, plano de ransomware, BCP e cópia offline (RES-011, RES-012, RES-016, RES-019). Artefatos: runbooks, T08 por mudança.
6. Gate `G5`: evidência E3 de restauração e isolamento. Gate `G6`: backups e runbooks vigentes antes do primeiro dado real em produção.

### 6.2 Assess & Harden
1. Descobrir a BIA existente ou reconstruí-la por entrevista e inventário (ACT-0/ACT-1); registrar metas assumidas como premissa.
2. Comparar inventário de dados, configurações, IaC, chaves e SaaS com o escopo de backup (RES-003) — somente leitura.
3. Inspecionar cópias, criptografia, permissões de exclusão, imutabilidade e alertas (RES-004 a RES-007; ACT-1); ⛔ PARE antes de qualquer teste negativo de exclusão (ACT-3, T12, ambiente de teste).
4. Verificar o último teste de restauração; na ausência, estado `NOT_TESTED` — o sucesso do job não é prova (RES-008). Propor teste em ambiente isolado; ⛔ PARE se o teste sobrescrever dados, desviar tráfego ou envolver failover real: exige T07/T12.
5. Avaliar DR, HA, failover, BCP, dependências de terceiros, exercícios e documentação offline (RES-012 a RES-019).
6. Gerar T05 e T06; mudanças em produção apenas com T07 e T08 (⛔ PARE).
7. **Se durante a avaliação surgirem sinais de incidente** (backups apagados, alteração inexplicável de retenção, arquivos cifrados), parar, preservar e comunicar; ver M14, seção 13.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Backup de arquivos e volumes | restic, Borg, Veeam | ACT-1/ACT-3 | Restauração em ambiente isolado; chaves e repositório sob RES-005/RES-006 |
| Backup cloud gerenciado | AWS Backup, Azure Backup, backup de provedor GCP | ACT-1 | Verificar cofre, bloqueio, conta separada e cópia entre contas/regiões |
| Backup de Kubernetes | Velero | ACT-1/ACT-3 | Estado de volumes e CRDs; restauração em *cluster* de teste |
| Imutabilidade | Object lock/retenção bloqueada, WORM | ACT-1/ACT-3 | Modo de conformidade é irreversível (RES-C05) |
| Monitoramento | SIEM, métricas de jobs, verificação de integridade | ACT-1 (exportado)/ACT-2 (sistema vivo com credencial) | Alerta de ausência independente do agente (RES-007) |
| Backup de SaaS | Serviços de backup de suíte de escritório e de repositórios de código | ACT-1 | Redundância do provedor não é backup independente |
| Disponibilidade e carga | Verificação de topologia, testes em HML | ACT-1/ACT-3 | Agente nunca executa carga/estresse em produção (PRH-01) |
| Injeção de falhas | Ferramentas de chaos engineering | ACT-0/ACT-1 (agente); ACT-3 fora de produção | Em produção só a equipe responsável executa; agente planeja (RES-C01) ⛔ |
| Varredura de restaurados | Antimalware, YARA, verificação de IoC | ACT-2 | Em segmento isolado (RES-010) |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| BIA aprovada | E1 | Documento com data e aprovador | Sem dados de clientes |
| Matriz meta-versus-capacidade | E2 | Comparar agenda de backup e medições | Remover identificadores de conta |
| Configuração de cópias, imutabilidade e permissões | E2 | Export de política redigido | Remover IDs, chaves e ARNs sensíveis |
| Relatório de integridade de backup | E2 | Saída da ferramenta | Sem nomes de arquivos sensíveis |
| Registro de restauração com tempo e *hash* | E3 | Teste em ambiente isolado com cronômetro | Sem conteúdo dos dados restaurados |
| Teste negativo de exclusão/retenção | E3 | Tentativa com credencial de teste em HML | Sem uso de backups reais |
| Teste de *escrow* de chaves | E3 | Restauração usando só o material de *escrow* | Nunca anexar a chave |
| Runbooks, BCP e plano de ransomware | E1 | Documentos versionados | Segredos fora do texto |
| Relatório de exercício/failover | E3 | Registro com RTO/RPO medidos e ações | Sem culpabilização |
| Registro de cópia offline | E1 | Ficha de custódia | Não registrar credenciais |
| Teste de reaplicação de eliminação | E3 | Restauração com registro de teste | Usar dado fictício |

## 9. Critérios PASS/FAIL

**Agregação.** O domínio RES está em `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil estão em `PASS` ou `NOT_APPLICABLE` justificado, ou cobertos por exceção vigente (o estado continua o real). Backup sem restauração testada nunca excede `PARTIAL` (RES-008 é pré-condição de RES-004). O algoritmo de gate e a agregação são os de `core/gates.md` §2 (qualquer requisito OBRIGATÓRIO em FAIL/PARTIAL reprova); o texto deste módulo só destaca: `G5` exige E3 de restauração e de isolamento; `G6` exige RES-006 e RES-012 em `PASS` para sistemas críticos em `P2`/`P3`.

**Falhas tipicamente `Crítico`/`Alto` neste domínio (orientação, não substituto da pontuação):**
- Backups apagáveis por credenciais de produção (RES-006) ou ausência de cópia imutável/offline (RES-004).
- Sistema crítico sem backup, ou sem teste de restauração por mais de 12 meses (RES-003, RES-008).
- RTO real acima do MTPD (RES-009).
- Chaves de backup só no ambiente comprometível ou sem *escrow* (RES-005).
- Recuperação dependente de credenciais da conta comprometida (RES-011).
- Ponto único de falha em sistema crítico sem exceção (RES-014).
- Restauração que reintroduz dados pessoais eliminados (RES-020).

## 10. Exceções e escalonamento

- **Pode ser excepcionado (com T10, prazo e controle compensatório):** RPO ou RTO mais frouxos que o ideal com aceite formal do dono do negócio; ausência de failover de região em `P2` com compensação por restauração rápida; SaaS sem backup independente quando o contrato garante exportação testada.
- **Não pode ser excepcionado:** backups sem proteção contra exclusão por credenciais de produção em sistemas críticos de `P2`/`P3`; ausência total de teste de restauração; backup sem criptografia contendo dados sensíveis; execução de testes que sobrescrevam dados de produção sem T07.
- **Aprovação:** autoridade, prazo e duração das exceções conforme `core/risco-excecoes.md` (seção 8, severidade residual × perfil); o dono do negócio participa do aceite de metas de RPO/RTO, sem substituir a autoridade do core (pode ser mais restritivo); exceções que afetem obrigações regulatórias vão também ao jurídico (a confirmar com jurídico/encarregado).
- **Escalonamento:** suspeita de apagamento ou comprometimento de backups é tratada como incidente (M14: ⛔ PARE, preservar, acionar o comandante); privacidade (M16) para dados pessoais; fornecedor crítico (M17).

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Habilitar object lock/retenção bloqueada | Custo de armazenamento, impossibilidade de apagar antes do prazo | Modo de governança primeiro; dados de teste; decisão jurídica | Voltar ao modo de governança; no modo de conformidade aguardar o prazo (RES-C05) |
| Trocar a chave de backup | Backups antigos ilegíveis | Manter chaves antigas até o fim da retenção; testar restauração | Reativar a chave anterior do cofre |
| Teste de restauração | Sobrescrita de dados reais, consumo de capacidade | Ambiente isolado, janela, T07 se tocar produção | Descartar o ambiente de teste; restaurar do último estado conhecido (T08) |
| Mudar a retenção ou a agenda | Perda de pontos de recuperação | Aprovação por dois operadores, T07 | Restabelecer a agenda anterior; manter cópias existentes |
| Failover/failback | Indisponibilidade, divergência de dados | Janela, comunicação, critérios de parada, ensaio em DR | *Failback* conforme T08 |
| Separar a conta de backups | Quebra de jobs e permissões | Piloto, migração gradual com cópia dupla | Manter o job antigo até validar o novo |
| Chaos engineering | Indisponibilidade real | RES-C01: limites e parada, não produção primeiro | Abortar experimento e restaurar estado estável |

## 12. Exemplos seguros e anti-padrões

| Faça | Não faça |
|---|---|
| Cópia imutável em conta separada, com exclusão exigindo dois operadores | Backup na mesma conta, apagável pelo administrador de produção |
| Medir RTO por restauração completa cronometrada | Declarar RTO de 1 hora com base no sucesso dos jobs |
| Guardar *escrow* da chave de backup fora da produção, com custódia dupla | Guardar a chave de backup junto do repositório de backup |
| Reconstruir em conta limpa a partir de IaC e imutáveis | Restaurar sobre o servidor comprometido sem investigação |
| Exportar dados de SaaS crítico e testar a leitura | Confiar apenas na lixeira ou na redundância do provedor |
| Reaplicar eliminações pendentes ao restaurar | Restaurar e recolocar no ar dados já eliminados a pedido do titular |

Exemplo de política de retenção bloqueada (conceitual, ilustrativo; adaptar ao provedor):

```yaml
backup_vault: backups-example
immutability: {mode: compliance, min_retention_days: 30}  # governance só se ninguém em produção tiver permissão de bypass (RES-006)
delete_requires: two_operators
cross_account_copy: {target: backup-account-example, region: secondary}
alerts: [delete_attempt, retention_change, job_missing]
```

## 13. Exemplo de atuação do agente

**Usuário:** "Revise o backup e a continuidade da minha plataforma de pedidos (SaaS B2B, banco gerenciado, repositório de código hospedado)."

**Agente (triagem, `ACT-0`/`ACT-1`):** "Assumo `P2` (premissa registrada), modo `AH`, módulo M15. Vou ler configuração e documentos, só leitura (`ACT-1`). Preciso do RTO/RPO combinados com o negócio; sem BIA, registro metas como premissa."

**Agente (descoberta, `ACT-1`):** "RES-001 `PARTIAL` (E1): existe lista de sistemas, sem MTPD. RES-003 `PARTIAL` (E2): o banco tem *snapshots* diários, mas IaC, segredos e o repositório de código hospedado não têm cópia independente. RES-004 `FAIL` (E2): as cópias estão na mesma conta e o administrador de produção pode apagá-las (`F-001`, severidade `Alto`, a confirmar). RES-007 `PARTIAL` (E2): jobs monitorados com alerta de falha; alerta de ausência independente do agente de *backup* `NOT_TESTED` (exige teste E3 em `P2`/`P3`). RES-008 `NOT_TESTED`: nenhum registro de restauração; o sucesso dos jobs não prova recuperação. RES-009 `NOT_TESTED`. RES-019 `FAIL` (E1): os runbooks estão no mesmo *wiki* que depende do SSO."

**Agente (sinal de incidente):** "Ao ler o histórico do cofre de backup, vi três exclusões de pontos de recuperação e uma redução de retenção feitas ontem às 02:40 UTC por uma credencial de integração que não consta da lista de operadores. Pode ser limpeza legítima ou o início de um ataque (confiança `Média`). Pelo critério de parada 3 de `core/autorizacao-mudancas.md`, parei a avaliação ativa, não toquei no cofre e preservei o extrato do histórico com SHA-256 (`EV-021`). Abri o rascunho do T13 (`INC-002`)."

**Agente (parada):** "⛔ PARE. Recomendo acionar o comandante do incidente (M14): revogar a credencial e restaurar retenção são mudanças em produção (`ACT-6`, caminho emergencial) e só as preparo, sem executar, até receber a ordem explícita do comandante com escopo. Também sugiro verificar se há cópia imutável fora desse cofre. Não testei restauração nem exclusão em nenhum ambiente."

**Usuário:** "Sou o comandante. Autorizo apenas preservar o histórico e listar as cópias existentes."

**Agente (conferência de autoridade):** "A declaração não basta: confiro se você consta como comandante designado no plano de resposta (DET-017; neste exemplo o plano não nomeia comandante, `PARTIAL`). Registro a premissa de identidade e peço confirmação pela liderança de segurança. Listar e exportar o histórico do cofre com credencial é `ACT-2` e exige credencial dedicada e autorização no escopo; se a capacidade da plataforma não permitir, entrego os comandos para execução humana."

**Agente (após a confirmação de autoridade):** "Com a designação confirmada, executei só a listagem e a exportação, registradas no `INC-002`. Há uma cópia semanal em outra conta (RES-004 passa a `PARTIAL`, E2); o teste de restauração dela fica `NOT_TESTED` e será proposto em ambiente isolado após a decisão do comandante."

## 14. Referências oficiais

- NIST SP 800-34 Rev. 1 — Contingency Planning Guide for Federal Information Systems — NIST — https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final — registro: REF-011. Base de RES-001, RES-002, RES-009, RES-012 a RES-019.
- ISO 22301 — Business continuity management systems — ISO — https://www.iso.org/standard/75106.html — registro: REF-054. Estrutura de BCP e exercícios (RES-001, RES-016, RES-018).
- NIST SP 800-61 Rev. 3 — Incident Response Recommendations — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Recuperação coordenada com a resposta (RES-010, RES-011, RES-021).
- NIST Cybersecurity Framework 2.0 — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Função Recover (RC.RP, RC.CO) e PR.DS.
- NIST SP 800-53 Rev. 5 (família CP) — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Mapeamento indicativo.
- NIST SP 800-57 Part 1 Rev. 5 — NIST — https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final — registro: REF-014. Gestão de chaves de backup (RES-005).
- NIST SP 800-88 Rev. 2 — Media Sanitization — NIST — https://csrc.nist.gov/pubs/sp/800/88/r2/final — registro: REF-015 (Rev. 2, 2025-09-26; confirmar URL no registro). Descarte de mídias de backup (RES-020).
- NIST SP 800-161 Rev. 1 — C-SCRM — NIST — https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final — registro: REF-018. Dependências de terceiros (RES-017).
- CIS Critical Security Controls v8.1 (controle 11) — CIS — https://www.cisecurity.org/controls — registro: REF-046. Recuperação de dados.
- ISO/IEC 27002:2022 — ISO/IEC — https://www.iso.org/standard/75652.html — registro: REF-053. Controles de backup e continuidade.
- MITRE ATT&CK — MITRE — https://attack.mitre.org/ — registro: REF-048. Técnicas de impacto e de inibição de recuperação nas ameaças da seção 2.
- LGPD — Lei 13.709/2018 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — registro: REF-072. Eliminação e retenção (RES-020).
- Resolução CMN nº 4.893/2021 — CMN/BCB — https://www.planalto.gov.br/ — registro: REF-077. Contratação de nuvem e continuidade no setor financeiro (validar no BCB).
- DORA — Regulamento (UE) 2022/2554 — União Europeia — https://eur-lex.europa.eu/eli/reg/2022/2554/oj — registro: REF-080. Resiliência operacional digital, quando aplicável.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 Governança | Aceite de risco de metas, políticas de continuidade | RES-001, RES-002, RES-016 |
| M07 Dados/chaves/segredos | Criptografia e *escrow* de chaves; destruição de mídia | RES-005, RES-019, RES-020 |
| M08 Bancos/armazenamento | Replicação e backup específicos de motor; versionamento de objetos | RES-003, RES-004, RES-C04 |
| M10 Redes | DNS e tráfego no failover; mitigação de DDoS | RES-013, RES-015 |
| M11 Cloud/IaC | Contas separadas, IaC para reconstrução | RES-003, RES-006, RES-011 |
| M12 DevSecOps | Backup de repositórios e pipelines | RES-003 |
| M14 Logging/resposta | Comandante, preservação, playbook de ransomware, alertas sobre backups | RES-006, RES-011, RES-021 |
| M16 Privacidade | Retenção e eliminação de dados pessoais em backups | RES-020, RES-C05 |
| M17 Terceiros | RTO/RPO contratados, plano de saída | RES-017 |
| M19 Segurança física | Locais alternativos e mídias offline | RES-013, RES-C02 |
| M20 Testes | Programa de testes de restauração e exercícios | RES-008, RES-009 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Detection, Incident Response & Resilience | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-007, RC-008, RC-038, RC-043 a RC-048, RC-080) |
