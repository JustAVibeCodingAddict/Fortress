# Revisão de segurança

Carregue para revisar código existente, um PR ou o projeto inteiro antes de lançar.

## 1. Mapa rápido (antes de procurar falhas)

Responda em poucas linhas, para você: stack e versões; pontos de entrada (rotas, APIs, server actions, jobs, webhooks, filas); como funciona o login e onde a autorização é checada; onde ficam dados e segredos; como é feito o deploy e onde roda.

## 2. O que procurar, na ordem que mais causa vazamento

| Ordem | O quê | Onde olhar / buscas úteis |
|---|---|---|
| 1 | Segredos no código, no frontend ou no histórico | `.env` versionado; `sk_live`, `AKIA`, `-----BEGIN`, `service_role`, `api_key\s*=`, `password\s*=`; variáveis `NEXT_PUBLIC_`/`VITE_` com segredo; `git log -p` se houver histórico |
| 2 | Dados abertos | Supabase sem RLS; regras Firebase `if true`; bucket público; banco com porta exposta; painel admin sem login |
| 3 | Autorização ausente ou IDOR | Rotas que buscam por `id` sem filtrar pelo dono; `findById(req.params.id)`; server actions sem checagem; checagem só no frontend ou só no middleware |
| 4 | Injeção | SQL montado com `+`, `%`, f-string ou template; `exec`, `eval`, `child_process.exec`, `subprocess(..., shell=True)`; `render_template_string`; operadores Mongo vindos do corpo |
| 5 | Exposição por configuração | `debug=True`, `DEBUG = True`, stack trace na resposta, CORS `*` com credenciais, `verify=False`, rotas de teste ou seed em produção |
| 6 | Login e sessão | Hash MD5/SHA1/sem sal; JWT sem verificação ou com `alg` livre; token em URL; reset de senha previsível; sem *rate limit* |
| 7 | Entradas perigosas | Upload sem validação; `fetch`/`requests` em URL do usuário (SSRF); caminho de arquivo montado com entrada; redirect para URL do usuário; `pickle`, `yaml.load` |
| 8 | Dinheiro e webhooks | Preço vindo do cliente; webhook sem assinatura; liberação no redirect de sucesso |
| 9 | IA | Chave no cliente; saída do modelo em SQL/HTML/shell; ferramentas do agente com poder demais |
| 10 | Dependências e CI | Versões com vulnerabilidade conhecida; pacotes desconhecidos; Actions sem *pin*; `pull_request_target` |

## 3. Ferramentas (use se já estiverem instaladas)

Segredos: `gitleaks`, `trufflehog`. Código: `semgrep`, `bandit` (Python), `eslint-plugin-security`. Dependências: `npm audit`, `pnpm audit`, `pip-audit`, `osv-scanner`, `govulncheck`. Contêiner e IaC: `trivy`, `checkov`. Django: `python manage.py check --deploy`.

Ferramenta é apoio: confirme cada alerta lendo o código antes de reportar, e diga quais rodou. Não rode scanners contra hosts sem seguir [acoes.md](acoes.md).

## 4. Severidade

| Nível | Quando |
|---|---|
| **Crítico** | Explorável pela internet, sem login ou com qualquer conta, levando a: dados de outros usuários, tomada de conta, execução de código, ou segredo de produção exposto. Ex.: SQLi no login, debug do Werkzeug exposto, `service_role` no frontend, RLS desligado em tabela com dados |
| **Alto** | Exige conta ou condição simples e atinge outros usuários ou dinheiro. Ex.: IDOR, senha em MD5, webhook sem assinatura, sem *rate limit* em login |
| **Médio** | Falta uma camada de defesa com impacto limitado ou condição difícil. Ex.: CSRF com `SameSite=Lax` já ativo, cabeçalhos ausentes, dependência vulnerável sem caminho de uso claro |
| **Baixo** | Higiene. Ex.: mensagem de erro detalhada sem dado sensível, versão exposta em cabeçalho |

Na dúvida entre dois níveis, escolha o mais alto e diga por quê.

## 5. Formato do relatório

Comece com uma linha de resumo ("3 Críticos, 2 Altos; não publique antes de corrigir os Críticos"). Depois, um achado por item, do mais grave ao menos grave:

```text
[Crítico] SQL injection no login — app.py:21
Impacto: qualquer pessoa entra como qualquer usuário sem senha.
Correção: consulta parametrizada (exemplo abaixo).
Confiança: alta (lido no código; não executado)
```

Termine com **Cobertura**: o que foi revisado, o que ficou de fora (infra, histórico git, ambiente real) e quais ferramentas rodaram. Achado que você não conseguiu confirmar entra como "a confirmar", nunca como fato.

## 6. Corrigir

Se o usuário pediu correção: comece pelos Críticos, um de cada vez, com um teste que falhava antes e passa depois. Rode os testes existentes. Mudanças que exigem decisão (trocar algoritmo de senha com usuários existentes, migrar schema, rotacionar chave) entram com o plano de migração em poucas linhas. Rotação de segredo em produção é ação de produção ([acoes.md](acoes.md)).

## 7. Revisão de PR

Olhe só o que o PR muda e o que ele toca: nova rota tem autorização? Novo campo aceito do cliente é perigoso? Nova dependência existe e é a certa? Segredo novo foi parar no código? Seja breve: aponte os problemas com arquivo:linha e a correção; não repita o que está certo.
