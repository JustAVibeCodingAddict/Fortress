# Matriz de aplicabilidade — tipo de sistema × módulo

Uso: ponto de partida para a seleção de módulos na triagem ([core/triagem-perfis.md](../core/triagem-perfis.md#7-roteamento-de-módulos)). A decisão final depende das características reais do sistema; toda exclusão exige justificativa factual (`NOT_APPLICABLE` em [core/evidencias-estados.md](../core/evidencias-estados.md#2-estados-de-verificação)).

Legenda: **●** aplicável na prática sempre · **◐** aplicável conforme as características do sistema (verificar o gatilho) · **○** normalmente não aplicável (registrar a justificativa se excluir)

| Módulo | Site estático | Web/SaaS | Mobile | Desktop | API/integrações | IoT/embarcado | Plataforma de dados | Cloud/Kubernetes | Ambiente corporativo | IA/agentes | CI/CD e plataforma de dev |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [M01 Governança](../modules/M01-governanca-risco-politicas.md) | ◐ | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| [M02 Ameaças/arquitetura](../modules/M02-modelagem-ameacas-arquitetura.md) | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| [M03 Identidade](../modules/M03-identidade-autenticacao-autorizacao.md) | ◐ | ● | ● | ◐ | ● | ◐ | ● | ● | ● | ● | ● |
| [M04 PAM/SoD/insider](../modules/M04-pam-sod-insider-risk.md) | ◐ | ● | ◐ | ◐ | ● | ◐ | ● | ● | ● | ● | ● |
| [M05 Aplicações](../modules/M05-aplicacoes-logica-negocio.md) | ◐ | ● | ● | ● | ◐ | ● | ◐ | ○ | ◐ | ● | ◐ |
| [M06 APIs](../modules/M06-apis-integracoes.md) | ○ | ● | ● | ◐ | ● | ◐ | ◐ | ◐ | ◐ | ● | ◐ |
| [M07 Dados/cripto/segredos](../modules/M07-dados-criptografia-chaves-segredos.md) | ◐ | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| [M08 Armazenamento](../modules/M08-bancos-caches-filas-armazenamento.md) | ○ | ● | ◐ | ◐ | ● | ◐ | ● | ● | ◐ | ● | ◐ |
| [M09 SO/endpoints](../modules/M09-sistemas-operacionais-endpoints.md) | ◐ | ◐ | ◐ | ● | ◐ | ● | ◐ | ● | ● | ◐ | ● |
| [M10 Redes/DNS/TLS](../modules/M10-redes-dns-tls-segmentacao.md) | ● | ● | ● | ◐ | ● | ● | ◐ | ● | ● | ● | ◐ |
| [M11 Cloud/K8s/IaC](../modules/M11-cloud-containers-kubernetes-iac.md) | ◐ | ◐ | ◐ | ○ | ◐ | ◐ | ◐ | ● | ◐ | ◐ | ◐ |
| [M12 DevSecOps](../modules/M12-devsecops-cicd-repositorios.md) | ● | ● | ● | ● | ● | ● | ● | ● | ◐ | ● | ● |
| [M13 Supply chain](../modules/M13-cadeia-suprimentos-dependencias.md) | ● | ● | ● | ● | ● | ● | ● | ● | ◐ | ● | ● |
| [M14 Detecção/resposta](../modules/M14-logging-deteccao-resposta.md) | ◐ | ● | ● | ◐ | ● | ● | ● | ● | ● | ● | ● |
| [M15 Continuidade](../modules/M15-backup-continuidade-resiliencia.md) | ◐ | ● | ◐ | ◐ | ● | ◐ | ● | ● | ● | ● | ◐ |
| [M16 Privacidade](../modules/M16-privacidade-protecao-dados.md) | ◐ | ● | ● | ◐ | ● | ◐ | ● | ◐ | ● | ● | ○ |
| [M17 Terceiros](../modules/M17-terceiros-fornecedores.md) | ● | ● | ● | ◐ | ● | ● | ● | ● | ● | ● | ● |
| [M18 IA/LLM/agentes](../modules/M18-ia-llm-agentes.md) | ○ | ◐ | ◐ | ◐ | ◐ | ○ | ◐ | ○ | ◐ | ● | ◐ |
| [M19 Física](../modules/M19-seguranca-fisica.md) | ○ | ○ | ○ | ○ | ○ | ● | ◐ | ◐ | ● | ○ | ○ |
| [M20 Testes/auditoria](../modules/M20-testes-validacao-auditoria.md) | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |

## Gatilhos frequentes de "◐"

| Módulo | Torna-se aplicável quando |
|---|---|
| M01 | Sempre que houver mais de uma pessoa responsável, clientes, contratos ou regulação; em `P1` pode ser uma política enxuta com dono definido |
| M03 | Site com painel administrativo/CMS; dispositivo com contas; aplicação desktop com *login* |
| M04 | Existem contas administrativas, acesso a produção ou operação de infraestrutura (quase sempre) |
| M05 | Há JavaScript próprio, formulários, *firmware* ou código cliente |
| M06 | Há API própria, consumo de API de terceiros, *webhooks* ou integrações |
| M08 | Há banco, *cache*, fila, *bucket*, banco vetorial ou armazenamento de artefatos |
| M09 | Há servidores, VMs, nós, estações ou *runners* gerenciados pela organização (não apenas PaaS/SaaS) |
| M11 | Há cloud IaaS/PaaS configurável, containers, Kubernetes, *serverless* ou IaC |
| M15 | Há dados que não podem ser perdidos ou disponibilidade relevante |
| M16 | Há dados pessoais (inclui *analytics*, *cookies*, *logs* com IP/identificadores) |
| M18 | Há LLM, RAG, agentes, servidores MCP ou código gerado por IA no fluxo de desenvolvimento |
| M19 | Há instalações próprias, *datacenter*, salas técnicas, *colocation* ou dispositivos físicos expostos |
