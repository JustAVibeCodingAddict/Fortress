# T02 — Inventário de Ativos, Dados e Identidades

| Campo | Valor |
|---|---|
| ID | T02 |
| Versão | 1.0.0-rc.1 |
| Finalidade | Inventariar ativos, fluxos de dados e identidades (humanas e não humanas) com dono, classificação e estado de verificação |
| Quando usar | Gate `G1` (modos `SB` e `AH`); atualizar a cada mudança relevante de ativo, integração ou exposição; revisar em `G7` |
| Quem preenche | Agente (papéis Threat Modeling / Cloud & Infrastructure) com o responsável técnico |
| Quem aprova | Arquiteto/líder técnico (G1); dono do sistema confirma donos e classificação |
| Relacionados | [T01](T01-intake-projeto.md), [T03](T03-modelo-ameacas.md), [gates.md](../core/gates.md#5-g1--descoberta-e-arquitetura), [M01](../modules/M01-governanca-risco-politicas.md), [M07](../modules/M07-dados-criptografia-chaves-segredos.md) |

## Instruções de preenchimento

1. Liste só o que foi observado ou informado; origem em "Fonte da descoberta".
2. Nunca registre segredos, chaves ou dados pessoais reais; use `<REDACTED>` e contagens.
3. Estado de verificação usa os estados canônicos; informação só alegada (`E0`) fica `NOT_TESTED`, nunca `PASS`.
4. Todo ativo precisa de dono; "sem dono" é um achado (`F-`) a abrir.
5. Ativos de terceiros ficam marcados como tal; sem autorização do proprietário não há `ACT-2+` sobre eles.
6. Classificação de dados segue a política da organização; sem política, use Público/Interno/Confidencial/Restrito e registre a premissa.

## 1. Ativos

| ID | Tipo | Ambiente | Dono | Classif. dados | Exposição | Criticidade | Dependências | Localização | Autenticação | Logging | Backup | Fonte | Verificação |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A-<NNN> | <app/API/BD/VM/bucket/pipeline/SaaS/IdP> | <DEV/HML/PRD> | <papel> | <...> | <internet/interna> | <Alta/Média/Baixa> | <A-NNN> | <região/conta/host> | <método> | <Sim/Não/Parcial> | <Sim/Não/Parcial> | <código/IaC/entrevista/scanner> | <estado + EV-> |

## 2. Fluxos de dados

| ID | Origem | Destino | Dados | Classif. | Protocolo e proteção | Fronteira cruzada | Verificação |
|---|---|---|---|---|---|---|---|
| FD-<NNN> | <A-NNN> | <A-NNN/externo> | <categorias> | <...> | <ex.: TLS, mTLS> | <fronteira de confiança> | <estado + EV-> |

## 3. Identidades

| ID | Tipo (humana/serviço/CI/agente de IA) | Sistema | Dono | Privilégio | Credencial (tipo, rotação) | MFA/método forte | Última revisão | Verificação |
|---|---|---|---|---|---|---|---|---|
| ID-<NNN> | <...> | <A-NNN> | <papel> | <mínimo necessário?> | <tipo; nunca o valor> | <Sim/Não/N-A> | <data> | <estado + EV-> |

## 4. Lacunas e achados

| Item | Lacuna | Achado (`F-`) | Responsável |
|---|---|---|---|
| <A-NNN> | <ex.: sem dono, sem log, sem backup> | <F-NNN> | <papel> |

## Exemplo mínimo preenchido

| ID | Tipo | Amb. | Dono | Classif. | Exposição | Crit. | Dep. | Local | Auth | Log | Backup | Fonte | Verif. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A-001 | API de pedidos | PRD | Líder de produto | Confidencial | internet (`api.example.com`, 203.0.113.10) | Alta | A-002 | PaaS, região X | OIDC | Parcial | N-A | IaC | PARTIAL (EV-001, E2) |
| A-002 | Banco relacional | PRD | Líder técnico | Restrito | interna (198.51.100.0/24) | Alta | — | PaaS gerenciado | IAM do provedor | Sim | Sim (restauração nunca testada) | entrevista | NOT_TESTED (E0) |

Fluxo FD-001: A-001 para A-002, dados de pedidos (pessoais básicos), TLS, cruza a fronteira app/dados. Identidade ID-001: conta de serviço da API, privilégio de leitura/escrita em A-002, rotação manual (sem MFA aplicável).

## Erros comuns

- Inventariar apenas servidores e esquecer SaaS, pipelines, identidades de serviço e agentes de IA.
- Marcar `PASS` com base em "o time disse" (`E0`).
- Deixar ativos sem dono ou sem classificação de dados.
- Registrar valores de credenciais em vez de tipo e localização.
- Não atualizar o inventário após nova integração ou mudança de exposição.
