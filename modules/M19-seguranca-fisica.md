# M19 — Segurança física relevante à infraestrutura

| Campo | Valor |
|---|---|
| ID | M19 |
| Código de requisitos | PHY |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Enterprise & Insider Risk |
| Autor | Subagente Enterprise & Insider Risk — Terceiros e Física (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Segurança física de data centers próprios, salas técnicas, escritórios com equipamentos de rede, colocation e sites de borda: acesso, visitantes, CFTV, controles ambientais, equipamentos, cadeia de custódia, descarte, resposta a incidentes físicos e testes físicos |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md); módulos M07, M09, M14, M15, M16, M17 |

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

**Objetivo.** Impedir que acesso, dano ou perda física comprometam a confidencialidade, a integridade ou a disponibilidade de sistemas e dados. Quem alcança fisicamente um servidor, um *switch* ou uma mídia pode contornar muitos controles lógicos. O módulo é enxuto de propósito: exige o necessário onde existe infraestrutura física sob responsabilidade da organização e delega à atestação do provedor onde ela é de terceiros.

**Cobre:**
- Determinação de aplicabilidade por instalação (data center próprio, sala técnica, escritório com rede, colocation, site de borda) e justificativa de `NOT_APPLICABLE` para ambientes 100% cloud/SaaS.
- Perímetro, controle de acesso (crachás, MFA em `P3`), registro e escolta de visitantes, CFTV e retenção compatível com privacidade.
- Controles ambientais (energia, UPS, geradores, refrigeração, detecção e supressão de incêndio, detecção de água, monitoramento).
- Segurança de equipamentos (racks, cabeamento, portas), manuseio e cadeia de custódia de ativos, descarte (decisão e prova), garantia de colocation.
- Resposta a incidentes físicos, proteção contra adulteração em dispositivos de borda, mesa limpa e bloqueio de tela, e regras para testes físicos.

**Não cobre (módulo dono):**
- Hardening, cifra de disco e gestão de laptops, celulares e demais *endpoints*: M09.
- Técnica de sanitização e destruição de mídia (método, verificação): M07. Aqui só a exigência de decisão, custódia e prova.
- Backup, continuidade e recuperação de desastres: M15. Logs, detecção e resposta (mecanismo): M14.
- Avaliação geral de fornecedores e contratos: M17 (aqui só a garantia específica de colocation e instalações).
- Base legal do tratamento de imagens de CFTV e dados de crachá: M16.

**Sistemas abrangidos:** salas de servidores, armários de rede, sites de borda e filiais, *colocation*, escritórios com equipamentos de rede ou de telefonia, infraestrutura de OT/IoT instalada fisicamente e unidades de armazenamento de mídias.

**Aviso de limite.** Esta FORTRESS não oferece parecer jurídico. Instalações físicas envolvem leis de trabalho, privacidade (CFTV, biometria), prevenção de incêndio e contratos com administração predial. Testes físicos reais não são executados pelo agente sem T12 e aprovação jurídica e predial.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Acesso físico não autorizado (ATT&CK: Replication Through Removable Media, Hardware Additions) | Visitante entra na sala de rede e conecta um dispositivo a porta de *switch* livre | Acesso à rede interna, interceptação, exfiltração | PHY-002, PHY-003, PHY-004, PHY-008 |
| Acompanhamento indevido (*tailgating*) | Pessoa sem crachá entra atrás de funcionário na sala técnica | Entrada não registrada | PHY-002, PHY-004, PHY-C03 |
| Roubo ou perda de equipamentos e mídias | Servidor ou disco removido de sala não trancada ou perdido no transporte | Vazamento de dados, indisponibilidade | PHY-008, PHY-009, PHY-010 |
| Adulteração de equipamento (*tampering*) em borda ou na cadeia de entrega | Dispositivo de borda aberto com componente adicionado antes da instalação | Comprometimento persistente | PHY-009, PHY-C01 |
| Falha ambiental | Falta de energia, calor, incêndio ou vazamento de água na sala de servidores | Perda de disponibilidade e de equipamentos | PHY-006, PHY-007 |
| Descarte inseguro | Discos de servidores aposentados vendidos sem sanitização | Vazamento de dados | PHY-010 |
| Dependência cega do provedor de colocation | Rack em colocation sem controle de acesso por cliente nem registro | Acesso de terceiros ao rack | PHY-011 |
| Resposta desorganizada a evento físico | Intrusão descoberta e ninguém sabe quem acionar ou preservar imagens | Perda de evidência, propagação | PHY-012, PHY-005 |
| Exposição de informação na mesa e telas | Documentos e telas visíveis em área compartilhada | Vazamento acidental | PHY-013 |
| Teste físico sem autorização | Tentativa de entrada simulada gera acionamento policial | Dano jurídico e a pessoas | PHY-014 |

## 3. Critérios de aplicabilidade

**Aplica-se** quando a organização mantém, opera ou aluga espaço físico com equipamento de TI ou de rede (servidores, *switches*, *firewalls*, armazenamento, backup em mídia, dispositivos de borda), ou guarda mídias e documentos com dados do escopo.

**`NOT_APPLICABLE` (exemplo de justificativa aceitável):** o módulo (ou parte dele) é `NOT_APPLICABLE` para um ambiente 100% cloud/SaaS quando o inventário (T02) confirma que (a) nenhum servidor, equipamento de rede ou mídia com dados do escopo está em instalação da organização, (b) o provedor possui atestação independente vigente que cubra segurança física dos *data centers* usados (ISO/IEC 27001 ou SOC 2 Tipo II com escopo verificado, TPR-004), e (c) o requisito de dispositivos finais está tratado no M09. Registrar a atestação como `E1` sobre o provedor. Não é aceitável declarar `NOT_APPLICABLE` por "não temos servidores" sem inventário que inclua *switches*, *firewalls* e equipamentos de filial, nem para escritórios com armário de rede.

**Profundidade por perfil:**

| Perfil | Profundidade esperada |
|---|---|
| `P1` | Sala ou armário de rede trancado com chave controlada e registro de quem a possui; lista de acesso mínima; visitantes acompanhados e registrados; UPS para equipamentos de rede e armazenamento críticos; descarte de mídia com sanitização registrada; mesa limpa em áreas compartilhadas por orientação. |
| `P2` | Tudo de `P1`, mais crachás com revisão trimestral, CFTV em entradas de áreas técnicas com retenção definida, monitoramento ambiental com alerta, supressão de incêndio apropriada, cadeia de custódia para mídias e equipamentos, atestação do colocation verificada e resposta a incidentes físicos documentada. |
| `P3` | Tudo de `P2`, mais controle de acesso com MFA para entrada em data center, zonas concêntricas, registro auditável, redundância de energia e refrigeração testada, selos antiadulteração em borda, testes periódicos de alarmes e geradores, e testes físicos de penetração autorizados (T12). |

Sem informação suficiente: assumir `P2` e registrar a premissa (ver [padrao-modulos.md](../core/padrao-modulos.md)).

## 4. Requisitos obrigatórios

#### PHY-001 — Inventário de instalações e determinação de aplicabilidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo escopo, para decidir quais requisitos físicos se aplicam.
- **Requisito:** Listar cada instalação que abriga ativos do escopo (data center próprio, sala técnica, armário de rede, escritório, filial, site de borda, colocation, depósito de mídias) com localização, responsável, tipo de ativo e atestação aplicável (quando de terceiro). Para cada instalação, declarar os requisitos PHY aplicáveis ou `NOT_APPLICABLE` com a justificativa de aceite da seção 3. Revisar a lista a cada 12 meses e em mudança de local.
- **Verificação:** ACT-1: ler o inventário de instalações e o T02; comparar com a lista de equipamentos de rede e servidores exportada (ex.: consolas de rede, CMDB) para detectar instalações omitidas.
- **Evidência:** Inventário de instalações datado (E1); lista de ativos por local (E1).
- **PASS:** Todas as instalações conhecidas listadas com responsável e aplicabilidade declarada; justificativas de `NOT_APPLICABLE` verificáveis.
- **FAIL:** Equipamento do escopo em local não inventariado, ou `NOT_APPLICABLE` sem justificativa factual. PARTIAL quando faltam responsável ou atestação em alguma instalação.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.1, 7.2); NIST SP 800-53 Rev. 5 (PE-1); CIS Controls v8.1 (1)

#### PHY-002 — Perímetro físico e controle de acesso
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Instalações com ativos de TI próprios (salas técnicas, data centers, armários de rede).
- **Requisito:** Restringir acesso físico às áreas técnicas por controle individual: fechadura com chave controlada e registro de portadores (P1), ou crachás nominais com lista de acesso por área e registro de eventos (P2/P3). Proibir cartões ou chaves compartilhados, manter lista de portadores com dono, remover o acesso físico de quem se desliga no encerramento do vínculo, junto com o acesso lógico (dono do tópico: IAM-015, M03), e de quem muda de função em até 1 dia útil, retomando chaves e crachás no desligamento. Rever a lista de acesso a cada 6 meses (P1) ou 3 meses (P2/P3).
- **Verificação:** ACT-1: ler lista de acesso e registros do controle de acesso; comparar à lista de colaboradores ativos do RH; ACT-2: inspeção (observação) in loco da porta e da fechadura, se autorizado e acompanhado.
- **Evidência:** Lista de acesso por área com data da revisão (E1); exportação dos eventos de acesso, redigida (E2); relatório de observação in loco (E2).
- **PASS:** Acesso individual, lista revisada no prazo, sem portadores desligados, e portas das áreas técnicas trancadas na inspeção.
- **FAIL:** Credencial compartilhada, portador desligado com acesso ativo, ou porta técnica aberta sem controle. PARTIAL quando a lista existe mas a revisão está vencida.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.2, 7.3); NIST SP 800-53 Rev. 5 (PE-2, PE-3); CIS Controls v8.1 (6)

#### PHY-003 — Registro e escolta de visitantes
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Instalações com áreas técnicas que recebam visitantes, prestadores, entregadores e técnicos de fornecedores.
- **Requisito:** Registrar todo visitante e prestador que entre em área técnica (nome, empresa, anfitrião, motivo, hora de entrada e saída, documento conferido conforme a lei), emitir identificação visível e temporária e escoltar o tempo todo por colaborador autorizado. Proibir acesso desacompanhado de prestador sem autorização por escrito do responsável e prazo. Manter o registro por 12 meses no mínimo, ou o prazo definido pelo M16.
- **Verificação:** ACT-1: ler o registro de visitantes de 3 meses e confirmar anfitrião e saída em uma amostra de 10 entradas; verificar política de escolta.
- **Evidência:** Registro de visitantes, redigido (E1); política de escolta (E1).
- **PASS:** Toda entrada amostrada tem registro completo, escolta registrada, e prestadores autorizados por escrito.
- **FAIL:** Visitante em área técnica sem registro ou sem escolta. PARTIAL quando o registro existe mas faltam saída ou anfitrião em parte das entradas.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.2); NIST SP 800-53 Rev. 5 (PE-3, PE-8)

#### PHY-004 — Acesso a data centers e salas técnicas críticas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Data centers próprios, salas com servidores ou armazenamento críticos e colocation com gaiolas ou racks do cliente.
- **Requisito:** Aplicar privilégio mínimo por zona (perímetro, sala, rack): somente o pessoal necessário entra na sala; entrada exige credencial e segundo fator em `P3` (cartão mais PIN ou biometria, ou equivalente com registro individual); entrada de prestadores exige ordem de serviço aprovada; todo evento de acesso é registrado e examinado mensalmente (P2) ou semanalmente por amostragem automatizada (P3) quanto a horários e locais atípicos. Acesso de emergência (*break-glass*) à sala exige registro e revisão no dia útil seguinte.
- **Verificação:** ACT-1: ler política, lista de acesso e registros do último mês; ACT-3 (com T12 e aprovação da administração predial e do jurídico, fora do horário de pico): tentar entrada com credencial sem segundo fator em `P3` e confirmar a recusa, sem violar portas nem alarmes.
- **Evidência:** Lista por zona e registro de revisão mensal (E1); registro de eventos de acesso (E2); resultado do teste negativo (E3) em `P3`.
- **PASS:** Acesso por zona mínimo, registros revisados no prazo, `P3` com segundo fator e teste negativo recusado.
- **FAIL:** Acesso a sala crítica sem registro individual, ou sem segundo fator em `P3`. PARTIAL quando o registro existe mas a revisão não acontece.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.2, 7.3); NIST SP 800-53 Rev. 5 (PE-2, PE-3, PE-6); PCI DSS v4.0.1 (Requirement 9)

#### PHY-005 — CFTV com retenção compatível com privacidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Entradas de data centers, salas técnicas e áreas de equipamentos críticos, nas instalações sob controle da organização.
- **Requisito:** Instalar câmeras que cubram as entradas e os corredores de acesso às áreas técnicas, com visão sem pontos cegos óbvios para as portas, registrando em armazenamento com acesso restrito. Definir retenção por finalidade (referência inicial: 30 a 90 dias, ajustada pelo jurídico e pelo M16), sinalização de monitoramento, acesso às imagens por papel nomeado e preservação por *hold* quando houver incidente. Sincronizar relógios com a fonte de tempo corporativa e testar a gravação mensalmente. Não instalar câmeras em áreas de privacidade.
- **Verificação:** ACT-1: ler a política de CFTV, a retenção e a lista de acessos; ACT-2: observar uma gravação de teste e a data mais antiga disponível, conferindo a retenção definida.
- **Evidência:** Política e base legal registradas com o M16 (E1); captura de gravação recente com carimbo de tempo, redigida (E2).
- **PASS:** Câmeras cobrem as entradas, gravação dentro da retenção definida, acesso restrito e política aprovada pelo jurídico.
- **FAIL:** Entrada sem cobertura, gravação inexistente ou retenção fora da política, ou câmera em área de privacidade. PARTIAL quando a gravação existe mas o teste mensal não é feito.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.4); NIST SP 800-53 Rev. 5 (PE-6); LGPD (princípios de finalidade e necessidade)

#### PHY-006 — Energia, UPS, geradores e refrigeração
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Instalações com servidores, armazenamento ou rede cuja indisponibilidade ou dano afete o escopo.
- **Requisito:** Alimentar os equipamentos críticos por UPS dimensionada para tempo suficiente de desligamento ordenado ou de transferência para gerador (mínimo de 10 minutos em P1; autonomia definida em função do RTO em P2/P3); em P2/P3 prover gerador ou alimentação alternativa, refrigeração dimensionada com margem e alerta de temperatura, e testes periódicos com cadência definida pelo fabricante ou pela norma local (referência: NFPA 110 prevê exercício mensal do gerador e teste anual sob carga; UPS e baterias conforme o fabricante), registrando a fonte adotada. Registrar capacidade, autonomia e resultados dos testes e vincular as metas ao RTO do M15.
- **Verificação:** ACT-1: ler a documentação de capacidade, os registros de manutenção e testes; ACT-2: consultar o painel de monitoramento de energia e temperatura da instalação (somente leitura). Testes sob carga (ACT-3, T12) são conduzidos pela equipe predial ou de infraestrutura, não pelo agente (que planeja e acompanha), e só com aprovação da administração predial, janela e plano de reversão. ⛔ PARE: teste com risco à carga de produção exige T07/T08 aprovado antes.
- **Evidência:** Registros de manutenção e teste (E1); captura do painel (E2); laudo de teste sob carga (E3), quando houver.
- **PASS:** UPS e refrigeração dimensionadas e testadas no prazo, autonomia compatível com RTO, alertas ativos.
- **FAIL:** Equipamento crítico sem UPS ou refrigeração, UPS sem teste há mais de 12 meses, ou autonomia incompatível com RTO. PARTIAL quando o dimensionamento existe sem teste recente.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.5, 7.11, 7.12); NIST SP 800-53 Rev. 5 (PE-9, PE-11, PE-14); NIST SP 800-34 Rev. 1

#### PHY-007 — Detecção e supressão de incêndio, detecção de água e monitoramento ambiental
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Salas de servidores, data centers e áreas técnicas próprias.
- **Requisito:** Instalar e manter detecção de fumaça e de incêndio, extintores apropriados (sem água sobre equipamento energizado) ou supressão com agente limpo/gás conforme projeto de engenharia, sensores de vazamento de água sob piso, em tubulação ou próximos a ar-condicionado, e monitoramento de temperatura e umidade com alerta a pessoa de plantão. Cumprir inspeções e laudos exigidos pelo corpo de bombeiros e pelo seguro; testar alarmes a cada 12 meses e registrar tempo de resposta. Manter plano de evacuação e de resposta a alarme.
- **Verificação:** ACT-1: ler laudos, certificados e registros de teste de alarme; ACT-2: observar sensores e extintores (somente inspeção visual e do painel); testes de disparo real (ACT-3, T12) apenas com aprovação da administração predial.
- **Evidência:** Laudos e licenças (E1); registro de teste de alarmes (E2); relatório de inspeção visual (E2).
- **PASS:** Detecção, supressão e sensores existentes, laudos vigentes, alarmes testados e alerta chegando ao plantão.
- **FAIL:** Ausência de detecção de incêndio ou de água em sala crítica, laudo vencido, ou alertas sem destinatário. PARTIAL quando há detecção mas o teste de alarme está vencido.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.5); NIST SP 800-53 Rev. 5 (PE-10, PE-13, PE-15)

#### PHY-008 — Segurança de equipamentos: racks, cabeamento e portas
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo equipamento de rede, servidor e armazenamento em instalação do escopo.
- **Requisito:** Manter racks e armários trancados com chaves controladas (ou lacres numerados em P1), cabeamento organizado e protegido contra acesso casual, portas físicas não usadas de *switches* e painéis desativadas administrativamente ou bloqueadas (ver M10 para 802.1X/NAC), portas de console e USB de servidores desabilitadas ou protegidas por política (M09), e etiquetas sem informação que facilite ataque (senhas, IPs sensíveis). Equipamento retirado do local exige ordem de serviço e registro.
- **Verificação:** ACT-1: ler política e lista de racks com responsáveis; ACT-2: inspeção visual por amostra de 5 racks ou armários (trancados, cabos íntegros, portas livres bloqueadas) e consulta *read-only* do estado das portas de rede.
- **Evidência:** Relatório de inspeção com fotografias redigidas (E2); lista de racks com responsáveis (E1).
- **PASS:** Todos os racks amostrados trancados, portas livres desativadas e sem equipamento desconhecido.
- **FAIL:** Rack aberto com equipamento, porta livre ativa em área acessível, ou dispositivo não inventariado conectado. PARTIAL quando a prática existe mas há exceções sem registro.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.8, 7.9, 7.12, 7.14); NIST SP 800-53 Rev. 5 (PE-4, PE-5); CIS Controls v8.1 (1, 12)

#### PHY-009 — Manuseio de ativos, envio, recebimento e cadeia de custódia
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Movimentação de servidores, equipamentos de rede, discos e mídias (inclui backup em mídia, devolução de equipamento e RMA) entre locais ou para fornecedores.
- **Requisito:** Registrar o ciclo de movimentação com formulário de custódia: origem, destino, responsável de cada etapa, hora, número de série, lacre e estado na chegada. Enviar mídias com dados cifrados (M07) e em embalagem lacrada, usar transportadora identificada e rastreável, inspecionar lacres e número de série no recebimento e comparar equipamento novo com o pedido; em `P3`, verificar a integridade de equipamento de borda antes da instalação (PHY-C01). Divergência de lacre ou de série abre incidente (PHY-012).
- **Verificação:** ACT-1: ler uma amostra de 5 movimentações dos últimos 6 meses e comparar números de série e lacres; verificar a existência de cifra nas mídias enviadas.
- **Evidência:** Formulários de custódia preenchidos (E1); registros de recebimento com conferência de série (E1).
- **PASS:** Todas as movimentações amostradas com custódia completa, lacres conferidos e dados cifrados.
- **FAIL:** Movimentação sem registro, mídia com dados não cifrada em trânsito, ou divergência sem tratamento. PARTIAL quando o registro existe mas faltam conferências em parte das etapas.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.10, 7.13, 7.14); NIST SP 800-53 Rev. 5 (MP-5, SR-11); NIST SP 800-161 Rev. 1

#### PHY-010 — Descarte e reutilização de equipamentos e mídias
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Descarte, doação, venda, devolução de arrendamento ou reutilização de servidores, discos, dispositivos de rede, mídias e documentos impressos com dados do escopo.
- **Requisito:** Antes da saída de qualquer equipamento ou mídia da custódia da organização, aplicar o método de sanitização definido pelo M07 (conforme NIST SP 800-88 Rev. 2) adequado à classificação dos dados, registrar número de série, método, data, responsável e resultado, e obter certificado quando executado por terceiro (TPR-014 para fornecedor). Equipamento sem prova de sanitização não sai; mídia não verificável é destruída fisicamente com certificado. Documentos impressos classificados são destruídos por trituração ou serviço certificado.
- **Verificação:** ACT-1: ler o registro de descarte dos últimos 12 meses e comparar com o inventário de ativos baixados; confirmar certificados do fornecedor.
- **Evidência:** Registro de sanitização com série e método (E1); certificado de destruição (E1).
- **PASS:** Todo ativo baixado tem registro de sanitização ou destruição e certificado quando terceirizado.
- **FAIL:** Ativo baixado sem registro, ou equipamento com dados vendido ou devolvido sem sanitização comprovada. PARTIAL quando o registro existe sem série ou sem certificado.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-88 Rev. 2; ISO/IEC 27002:2022 (7.10, 7.14); NIST SP 800-53 Rev. 5 (MP-6)

#### PHY-011 — Garantia de colocation e de provedor de instalações
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Equipamento da organização em colocation, *hosting* dedicado, sala de terceiros ou edifício compartilhado, e uso de provedor cloud (garantia por atestação).
- **Requisito:** Obter e conferir a atestação de segurança física do operador (ISO/IEC 27001 com escopo da instalação específica, SOC 2 Tipo II com critérios aplicáveis, ou relatório equivalente), verificando escopo, período e exceções conforme TPR-004; contratar e registrar: controle de acesso por cliente (gaiola ou rack trancado), lista de pessoas autorizadas com revisão, registro de entradas e acesso a imagens quando houver incidente, notificação de incidentes físicos (prazo conforme TPR-006), regras de "mãos remotas" (*remote hands*) com ordem de serviço escrita, e devolução ou destruição na saída. Visitas de auditoria às instalações exigem autorização do operador (TPR-018).
- **Verificação:** ACT-1: ler atestação, contrato e lista de pessoas autorizadas; comparar o endereço do rack ao escopo da atestação.
- **Evidência:** Atestação com escopo conferido (E1); contrato e lista autorizada (E1).
- **PASS:** Atestação vigente com escopo da instalação, cláusulas de acesso e notificação contratadas, lista de pessoas revisada.
- **FAIL:** Rack em instalação fora do escopo da atestação sem decisão, ou ausência de lista de autorizados e de registro de acesso. PARTIAL quando a atestação existe mas com período vencido.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (5.22, 7.1); CSA CCM v4.1; NIST SP 800-161 Rev. 1

#### PHY-012 — Resposta a incidentes físicos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer instalação com ativos do escopo.
- **Requisito:** Documentar procedimento para eventos físicos (acesso não autorizado, equipamento ou mídia desaparecido, lacre violado, dano ambiental, ameaça à segurança de pessoas), com: contatos e responsável 24x7, prioridade para a segurança de pessoas, preservação de imagens de CFTV e registros de acesso, isolamento de equipamento suspeito sem desligá-lo se possível, acionamento de polícia e seguradora por pessoa autorizada, avaliação de comprometimento de dados e acionamento do M14 e do M16 (notificação). Exercitar o procedimento a cada 12 meses (mesa ou simulação sem risco).
- **Verificação:** ACT-1: ler o procedimento, contatos e o relatório do último exercício; confirmar que o evento físico é uma categoria do plano de resposta (M14).
- **Evidência:** Procedimento com contatos válidos (E1); relatório do exercício (E1).
- **PASS:** Procedimento e contatos vigentes, categoria no plano de incidentes e exercício dentro de 12 meses.
- **FAIL:** Ausência de procedimento, contatos inválidos ou perda de evidência (imagens sobrescritas) em evento real. PARTIAL quando o procedimento existe sem exercício.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-61 Rev. 3; ISO/IEC 27002:2022 (5.24, 5.26, 7.4); NIST SP 800-53 Rev. 5 (IR-4, PE-6)

#### PHY-013 — Mesa limpa e bloqueio de tela
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Escritórios, salas de operações e áreas onde se lida com dados do escopo em papel ou em tela, incluindo áreas compartilhadas e de atendimento.
- **Requisito:** Definir e comunicar política de mesa limpa (documentos e mídias classificadas guardados em armário trancado quando fora de uso; *whiteboards* apagados) e de bloqueio de tela (bloqueio automático após o intervalo de inatividade fixado em M09 SYS-008 (valor de referência comum: até 15 minutos, menor conforme o risco; ex.: CIS Benchmarks, PCI DSS 8.2.8) e bloqueio manual ao afastar-se, aplicado por política de dispositivo, ver M09). Inspecionar por amostra a cada trimestre (P3) ou semestre (P2) e registrar resultados e ações. Em áreas públicas, posicionar telas fora da visão externa ou usar filtros de privacidade.
- **Verificação:** ACT-1: ler a política e relatórios de inspeção; ACT-2: observar a configuração de bloqueio de tela na política de dispositivos (M09) e fazer inspeção por amostra autorizada.
- **Evidência:** Política (E1); relatório de inspeção com percentual de conformidade (E2); configuração de bloqueio (E2).
- **PASS:** Política publicada, bloqueio automático por configuração e inspeções no prazo com tratamento de desvios.
- **FAIL:** Ausência de política, bloqueio de tela não configurado, ou documento classificado deixado sem guarda em inspeção. PARTIAL quando a política existe sem inspeção periódica.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.7, 7.6); NIST SP 800-53 Rev. 5 (AC-11, MP-4)

#### PHY-014 — Testes físicos somente com T12, aprovação jurídica e predial
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer teste de segurança física (tentativa de entrada, *tailgating*, abertura de portas ou racks, teste de câmeras e alarmes, *social engineering* presencial, inserção de dispositivos de teste).
- **Requisito:** Realizar teste físico apenas com T12 aprovado pelo proprietário do ativo, com parecer jurídico, autorização escrita da administração predial e do operador de colocation (quando houver), definição de regras de engajamento (áreas, horários, técnicas proibidas, contatos de parada, carta de autorização portada pelos testadores), notificação à segurança patrimonial e plano de parada. Proibir violação destrutiva, risco a pessoas, teste em instalação de terceiros sem autorização deles (TPR-018) e coleta de dados pessoais reais além do necessário. Sem T12 e aprovações, o estado é `NOT_TESTED`. ⛔ PARE antes de qualquer teste físico.
- **Verificação:** ACT-1: ler o T12, o parecer jurídico e as autorizações; ACT-3 (com T12): acompanhar o teste, só em instalações do escopo e dentro das regras acordadas.
- **Evidência:** T12 assinado e anexos de autorização (E1); relatório do teste com resultados positivos e negativos (E3).
- **PASS:** Todos os testes físicos têm T12 e aprovações antes de ocorrer, e o relatório registra o escopo cumprido.
- **FAIL:** Teste físico sem T12 ou sem autorização predial ou jurídica, ou fora do escopo. É interrupção imediata e escalonamento.
- **Gates:** G0, G5
- **Referências:** NIST SP 800-115; [autorizacao-mudancas.md](../core/autorizacao-mudancas.md); ISO/IEC 27002:2022 (7.4)

## 5. Recomendações condicionais

#### PHY-C01 — Proteção contra adulteração em dispositivos de borda
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Dispositivos de rede, *gateways*, câmeras, leitores, terminais ou equipamentos de OT/IoT instalados em locais sem presença permanente (lojas, filiais, torres, quadros externos).
- **Requisito:** Instalar em caixas ou armários trancados com lacre numerado e sensor de abertura quando disponível, registrar o número de série e a imagem de referência, habilitar *secure boot* e atestação quando suportados (M09), alertar na perda de conexão e inspecionar lacres a cada 6 meses; trocar dispositivo suspeito por unidade verificada e preservar o suspeito para análise.
- **Verificação:** ACT-1: ler o inventário de borda e os registros de inspeção; ACT-2: inspeção de uma amostra de 3 locais autorizada pelo proprietário.
- **Evidência:** Inventário com série e lacre (E1); relatórios de inspeção (E2).
- **PASS:** Lacres e séries conferidos na amostra, alertas de perda de conexão configurados.
- **FAIL:** Dispositivo de borda sem trava, lacre rompido ou série divergente sem tratamento.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.8, 7.9); NIST SP 800-53 Rev. 5 (SR-9, PE-3); NIST SP 800-161 Rev. 1

#### PHY-C02 — Barreiras anti-*tailgating* e zonas concêntricas em data center
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Data center próprio ou gaiola de colocation com mais de 10 pessoas autorizadas, ou setor regulado.
- **Requisito:** Usar eclusa (*mantrap*) ou portas de passagem única na entrada da sala principal, zonas concêntricas (perímetro, recepção, corredor, sala, rack) com credenciais distintas e alarme de porta forçada ou mantida aberta; revisar alarmes por tentativa de passagem dupla.
- **Verificação:** ACT-1: ler o projeto de zonas e os registros de alarmes dos últimos 3 meses; ACT-3 (com T12 e autorização predial): teste de passagem dupla somente por equipe aprovada.
- **Evidência:** Projeto de zonas (E1); registros de alarmes (E2); resultado do teste (E3).
- **PASS:** Barreira presente e passagem dupla recusada ou alarmada.
- **FAIL:** Passagem dupla bem-sucedida sem alarme em sala crítica.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-53 Rev. 5 (PE-3); ISO/IEC 27002:2022 (7.1, 7.2); PCI DSS v4.0.1 (Requirement 9)

#### PHY-C03 — Testes periódicos de geradores, UPS e alarmes sob carga
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Instalação com RTO inferior a 4 horas para o escopo ou dependência de gerador.
- **Requisito:** Executar testes de transferência para gerador e de autonomia da UPS em janela aprovada pela administração predial, com plano de reversão e acompanhamento dos sistemas críticos; registrar resultados e corrigir falhas em prazo definido.
- **Verificação:** ACT-1: ler laudos de teste; ACT-3 (com T12, janela aprovada): acompanhar o teste conduzido pela equipe predial e conferir os alertas gerados. ⛔ PARE: risco à carga de produção exige T07/T08.
- **Evidência:** Laudo do teste (E1); alertas e eventos gerados (E2).
- **PASS:** Teste dentro da cadência adotada em PHY-006 (fabricante ou norma local, com fonte) e falhas corrigidas.
- **FAIL:** Falha no teste sem correção, ou teste nunca executado.
- **Gates:** G7
- **Referências:** NIST SP 800-53 Rev. 5 (PE-11, CP-8); ISO/IEC 27002:2022 (7.11)

#### PHY-C04 — Transporte e armazenamento externo de mídias de backup
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Backups em fita, discos removíveis ou cofres externos fora do local principal.
- **Requisito:** Cifrar as mídias (M07), usar contêineres lacrados, inventariar por número de série, armazenar em cofre ou instalação com controle de acesso e ambiental equivalentes aos de PHY-002 a PHY-007, e restaurar uma amostra a cada 12 meses (M15). Registrar a cadeia de custódia conforme PHY-009.
- **Verificação:** ACT-1: ler inventário de mídias, contrato do cofre e registros de restauração de amostra.
- **Evidência:** Inventário (E1); relatório de restauração (E3).
- **PASS:** Mídias cifradas e inventariadas, local com controles verificados e amostra restaurada no prazo.
- **FAIL:** Mídia de backup com dados em claro fora do local, ou inventário divergente.
- **Gates:** G1, G7
- **Referências:** ISO/IEC 27002:2022 (7.10, 8.13); NIST SP 800-53 Rev. 5 (MP-5, CP-9); NIST SP 800-34 Rev. 1

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Determinar aplicabilidade (`ACT-0`/`ACT-1`).** Listar instalações e ativos físicos no T01 e T02; aplicar PHY-001 e registrar `NOT_APPLICABLE` justificado para ambientes 100% cloud/SaaS, com a atestação do provedor (TPR-004). Gate G1.
2. **Escolher o local e o provedor (`ACT-1`).** Preferir colocation ou cloud com atestação de escopo adequado (PHY-011). ⛔ PARE: contrato e escolha de instalação são decisões humanas (jurídico, compras).
3. **Projetar controles (`ACT-4`).** Definir zonas, lista de acesso, CFTV, energia e refrigeração, supressão de incêndio, racks e custódia (PHY-002 a PHY-009) com o responsável predial. Artefato: T02, T04.
4. **Implantar o equipamento.** Receber com conferência de série e lacre (PHY-009); instalar em rack trancado e desativar portas livres (PHY-008). Mudança em instalação existente em operação é `ACT-6` (T07, T08).
5. **Definir descarte e resposta (`ACT-0`).** Registrar PHY-010 e PHY-012, com contatos e exercício anual.
6. **Teste de aceite.** Testes de alarme, energia e acesso apenas com janela e aprovação da administração predial. Testes físicos de segurança (`ACT-3`) exigem T12, parecer jurídico e autorização predial (PHY-014). ⛔ PARE antes de qualquer teste físico.
7. **Gate G1.** Registrar estado por requisito; ausência de evidência permanece `NOT_TESTED`.

### 6.2 Assess & Harden

1. **Descobrir instalações (`ACT-1`).** Reconciliar lista de equipamentos de rede e servidores com o inventário de instalações (PHY-001), incluindo filiais e armários esquecidos. Artefato: T02.
2. **Revisar documentos (`ACT-1`).** Ler listas de acesso, registros de visitantes, políticas de CFTV, laudos ambientais, certificados de descarte e atestações de colocation (PHY-002, 003, 005, 007, 010, 011).
3. **Inspecionar (`ACT-2`).** Com autorização do responsável, acompanhado: observar portas, racks, portas de rede livres e sensores por amostra (PHY-008, PHY-007) e consultar painéis de energia e temperatura somente em leitura. Fotografias sem pessoas e com dados redigidos.
4. **Registrar achados.** Cada FAIL vira `F-NNN` (T05) com severidade por [risco-excecoes.md](../core/risco-excecoes.md); consolidar em T06.
5. **Aprovar correções.** ⛔ PARE: mudança de fechaduras, de controle de acesso, energia ou refrigeração em operação exige T07 aprovado, janela e T08; é `ACT-6` quando afeta produção.
6. **Testes físicos (se solicitados).** ⛔ PARE: sem T12, parecer jurídico e autorização predial e do operador de colocation, o estado é `NOT_TESTED` (PHY-014).
7. **Revalidar e fechar (G7).** Repetir inspeção por amostra, atualizar estados e o inventário.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Checklists de inspeção física | Roteiro próprio por instalação, formulários com foto | ACT-2 | Exige autorização e acompanhante; não abre portas nem violar trancas |
| Controle de acesso | Exportação de eventos de crachás, listas por área | ACT-1/ACT-2 | Dados pessoais de funcionários: redigir e minimizar |
| CFTV | Consoles de gravação, verificação de retenção | ACT-2 | Não copiar imagens sem finalidade; seguir política de privacidade |
| Monitoramento ambiental | Sensores de temperatura, umidade, água, painéis de UPS/PDU | ACT-2 | Somente leitura; não alterar limiares |
| Consulta de rede | Estado de portas de *switch*, inventário de dispositivos conectados | ACT-2 | Consulta *read-only* autorizada; descobrir dispositivo desconhecido |
| Atestações de operadores | ISO/IEC 27001, SOC 2 Tipo II, relatórios de colocation | ACT-1 | Ver TPR-004; atestação é `E1` sobre o operador |
| Gestão de ativos | CMDB, planilhas de série e lacre | ACT-1 | Qualidade depende da reconciliação |
| Testes físicos de penetração | Equipe especializada contratada | ACT-3 | Somente T12, parecer jurídico e autorização predial; fora do alcance do agente sem aprovações |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Inventário de instalações | E1 | Exportar PHY-001 com data | Endereços completos só em canal restrito |
| Lista de acesso e revisão | E1 | Exportar por área e registro da revisão | Mascarar nomes e matrículas quando compartilhar |
| Registro de eventos de acesso | E2 | Exportação do sistema de crachás | Minimizar dados pessoais |
| Registro de visitantes | E1 | Amostra de 10 entradas | Redigir documentos de identidade |
| Gravação de CFTV de teste | E2 | Captura com carimbo de tempo | Sem rostos; usar cena de teste |
| Laudos ambientais e de testes | E1 | Anexar laudos e certificados vigentes | Sem planta detalhada em canal aberto |
| Inspeção física por amostra | E2 | Relatório com fotos de racks e portas | Remover credenciais e etiquetas sensíveis |
| Cadeia de custódia e descarte | E1 | Formulários e certificados | Número de série permitido; sem dados do conteúdo |
| Teste físico autorizado | E3 | T12 e relatório com positivos e negativos | Sem instruções de contorno detalhadas |

## 9. Critérios PASS/FAIL

**Regra de agregação.** O módulo é `PASS` por instalação quando todos os requisitos obrigatórios aplicáveis ao perfil e à instalação são `PASS` ou `NOT_APPLICABLE` justificado. FAIL ou PARTIAL em requisito obrigatório impede `APROVADO` sem exceção (T10). `NOT_TESTED`, `BLOCKED` e `E0` nunca contam como `PASS`. Atestação de provedor (`E1`) cobre apenas as camadas que o provedor opera.

**Falhas tipicamente Críticas ou Altas:**
- Sala de servidores ou rack com dados sem controle de acesso, ou aberto (PHY-002, PHY-008).
- Equipamento com dados vendido ou devolvido sem sanitização (PHY-010).
- Mídia com dados em claro perdida ou em trânsito sem custódia (PHY-009).
- Ausência de UPS, detecção de incêndio ou de água em sala crítica (PHY-006, PHY-007).
- Rack em colocation fora do escopo da atestação sem decisão (PHY-011).
- Teste físico sem T12 e autorização predial (PHY-014).
- Falta de segundo fator em data center de `P3` (PHY-004).

## 10. Exceções e escalonamento

**Pode ser excepcionado (T10, com controles compensatórios; duração máxima conforme a severidade original do achado (antes dos compensatórios), risco-excecoes §9):** ausência de gerador quando o RTO tolera a perda (compensar com procedimento de desligamento ordenado e carga reduzida); CFTV ausente em sala pequena de `P1` (compensar com lacres, registro de chaves e revisão semanal); controle de acesso por chave em vez de crachá (compensar com registro nominal e troca de fechadura em saída de portador); refrigeração sem redundância (compensar com monitoramento de temperatura e plano de desligamento).

**Não pode ser excepcionado:** descarte sem sanitização comprovada; equipamento com dados em instalação sem controle algum de acesso; teste físico sem T12 e autorizações; acesso desacompanhado de visitantes em sala crítica sem aprovação.

**Aprovação:** conforme a tabela da seção 8 de core/risco-excecoes.md (severidade residual × perfil), sem reescrevê-la; pode ser mais restritivo (p. ex., autoridade de risco para data center ou sala com dados críticos). **Escalar:** evento físico com suspeita de comprometimento aciona PHY-012, M14 e jurídico; riscos à segurança de pessoas têm prioridade absoluta e vão aos responsáveis de segurança patrimonial e às autoridades.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Troca de fechaduras ou de sistema de crachás | Bloqueio de pessoal técnico e de emergência | Fase paralela; chave mestra sob guarda; janela | Reativar sistema anterior por T08 e reemitir credenciais |
| Retirar acesso de portadores antigos | Interromper manutenção programada | Confirmar ordens de serviço antes | Reconceder por prazo curto com aprovação |
| Teste de gerador ou UPS sob carga | Falha provoca queda de energia | Janela, aprovação predial, backup recente, equipe em plantão | Retornar à rede elétrica e à carga original |
| Desativar portas livres de *switch* | Impede conexões legítimas | Inventário prévio; processo para reativar | Reativar a porta por T07 simples |
| Instalar CFTV e retenção | Passivo de privacidade e armazenamento | Avaliação com M16; sinalização; limitar áreas | Desligar câmeras fora de política |
| Mover equipamento entre locais | Perda, dano ou adulteração | Custódia, lacre, cifra, transporte rastreável | Cancelar a movimentação e restaurar de backup |
| Sanitizar mídia | Perda irreversível de dados | Confirmar cópia e retenção legal antes (⛔ PARE) | Irreversível: não há rollback; exigir T07 antes |

## 12. Exemplos seguros e anti-padrões

| Faça | Não faça |
|---|---|
| Exigir ordem de serviço aprovada e escolta para técnico de fornecedor na sala | Deixar o técnico sozinho porque "ele é de confiança" |
| Manter racks trancados e com portas livres de *switch* desativadas | Deixar portas de rede em corredor ativas na VLAN corporativa |
| Registrar série, método e data de sanitização antes da baixa do ativo | Vender servidores usados "formatados" sem prova |
| Reter imagens de CFTV por prazo definido e com acesso restrito | Guardar gravações indefinidamente em pasta compartilhada |
| Conferir o escopo da atestação do operador para o endereço do rack | Aceitar "somos ISO 27001" sem ler o certificado |
| Planejar teste físico com T12, jurídico e administração predial | Enviar alguém a tentar entrar "para ver se passa" |

Exemplo (fictício) de formulário de custódia, com dados de exemplo:

```text
movimentacao: MV-0042 | origem: sala tecnica filial (example) | destino: matriz
ativo: servidor serie EXAMPLE-SN-1234 | discos cifrados: sim | lacre: EXAMPLE-LC-777
envio: 2026-12-01 10:00Z responsavel: coordenador de infraestrutura
recebimento: 2026-12-02 14:30Z lacre conferido: sim | serie conferida: sim
```

## 13. Exemplo de atuação do agente

**Usuário:** "Temos um armário de rede no escritório e backup em fitas na casa do diretor. Está tudo seguro?"

**Agente (FORTRESS, modo `AH`, assumindo `P2`; premissa registrada):** "Não posso afirmar que está tudo seguro; posso dizer o que verifiquei e o que não. Estados:
- PHY-001: `PARTIAL`: o armário de rede está listado, mas a residência do diretor não consta no inventário de instalações.
- PHY-002 e PHY-008: `NOT_TESTED`: preciso ver a fechadura e a lista de chaves em inspeção autorizada.
- PHY-001, PHY-009 e PHY-C04: `NOT_TESTED`: fitas de backup na residência do diretor são só alegação (`E0`); não declaro `FAIL` sem confirmação documentada do dono (E1/E2). PHY-004 não se aplica (acesso a data center e salas críticas).
- PHY-010: `NOT_TESTED`: sem registros de sanitização.
Artefatos: T02 atualizado, hipótese F-001 (mídias de backup possivelmente sem controle; confiança Baixa, severidade potencial Alto, a verificar) e T06 com ações: cifrar as fitas (M07), definir cofre ou instalação adequada, registrar custódia. ⛔ PARE: mover as fitas ou alterar o armazenamento exige aprovação (T07) do responsável pelo backup; uma inspeção in loco depende da sua autorização e do acompanhamento do responsável pelo escritório. Não executarei testes físicos; se quiser testar a entrada, precisaremos de T12, parecer jurídico e autorização da administração predial."

## 14. Referências oficiais

- NIST SP 800-53 Rev. 5 (família PE, MP, SR) — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Controles de proteção física e ambiental.
- NIST SP 800-88 Rev. 2 (sanitização de mídia) — NIST — https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf — registro: REF-015. Base do descarte e da prova de sanitização.
- NIST SP 800-34 Rev. 1 (planejamento de contingência) — NIST — https://www.nist.gov/publications/contingency-planning-guide-federal-information-systems — registro: REF-011. Metas de energia e refrigeração ligadas a RTO.
- NIST SP 800-61 Rev. 3 (resposta a incidentes) — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Resposta a incidentes físicos.
- NIST SP 800-115 (testes de segurança) — NIST — https://csrc.nist.gov/pubs/sp/800/115/final — registro: REF-017. Planejamento de testes físicos autorizados.
- NIST SP 800-161 Rev. 1 Update 1 (C-SCRM) — NIST — https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final — registro: REF-018. Integridade da cadeia de entrega de equipamentos.
- ISO/IEC 27001:2022 — ISO/IEC — https://www.iso.org/standard/27001 — registro: REF-052. Leitura do escopo de certificados de operadores.
- ISO/IEC 27002:2022 (tema 7, controles físicos) — ISO/IEC — https://www.iso.org/standard/75652.html — registro: REF-053. Estrutura de perímetro, equipamentos e descarte.
- CIS Controls v8.1 — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Inventário e controle de acesso.
- CSA Cloud Controls Matrix v4.1 — Cloud Security Alliance — https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1 — registro: REF-056. Garantia de provedores cloud e colocation.
- PCI DSS v4.0.1 (Requisito 9) — PCI Security Standards Council — https://www.pcisecuritystandards.org/document_library/ — registro: REF-084. Controle de acesso físico quando há dados de cartão.
- LGPD, Lei 13.709/2018 — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — registro: REF-072. Finalidade e necessidade em CFTV e crachás.
- MITRE ATT&CK v20 — MITRE — https://attack.mitre.org/ — registro: REF-048. Técnicas de acesso físico e hardware adicionado na seção 2.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 Governança | Política física e papéis de responsabilidade | PHY-001, PHY-013 |
| M07 Dados | Método de sanitização e destruição, cifra de mídias | PHY-009, PHY-010, PHY-C04 |
| M09 Sistemas | Dispositivos finais, bloqueio de tela, USB, *secure boot* | PHY-008, PHY-013, PHY-C01 |
| M10 Redes | Desativação de portas livres e controle de acesso à rede | PHY-008 |
| M14 Detecção e resposta | Registros de acesso, incidentes físicos | PHY-004, PHY-012 |
| M15 Resiliência | RTO, energia, backup externo | PHY-006, PHY-C03, PHY-C04 |
| M16 Privacidade | Base legal e retenção de CFTV, crachás e visitantes | PHY-003, PHY-005 |
| M17 Terceiros | Atestação do operador, mãos remotas, autorização de testes | PHY-011, PHY-014 |
| M20 Testes | Regras de teste físico, T12 e evidências | PHY-014 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Enterprise & Insider Risk — Terceiros e Física | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-007, RC-056, RC-068, RC-069, RC-070, RC-071) |
