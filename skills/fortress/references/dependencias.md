# Dependências, CI/CD e cadeia de suprimentos

## 1. Antes de adicionar um pacote

Modelos de IA inventam nomes de pacotes, e atacantes registram esses nomes com código malicioso (*slopsquatting*). Por isso:

1. Precisa mesmo? Biblioteca padrão ou dependência já instalada resolvem?
2. Confira que o pacote **existe com esse nome exato** e é o que você pensa: página no registro, repositório oficial, número de downloads, data do último release, mantenedores. Desconfie de pacote novo, com poucos downloads ou nome parecido com um famoso.
3. Sem certeza, pergunte ao usuário ou use alternativa conhecida. Nunca instale um nome "que deve existir".
4. Instalar dependência que o pedido não implica é "pergunte antes".

## 2. Versões e lockfile

- Versione o lockfile (`package-lock.json`, `pnpm-lock.yaml`, `poetry.lock`, `uv.lock`, `Cargo.lock`, `go.sum`).
- Instale a partir dele em CI e produção: `npm ci`, `pnpm install --frozen-lockfile`, `uv sync --locked`, `pip install -r requirements.txt` com versões fixas (hashes em risco Alto).
- Mudança no lockfile em PR é revisada como código.
- Rode auditoria (`npm audit`, `pip-audit`, `osv-scanner`) antes de publicar; atualizações automáticas (Dependabot, Renovate) são bem-vindas.
- Ao corrigir vulnerabilidade, atualize para versão corrigida; não suprima o alerta sem registrar o motivo.

## 3. Scripts de instalação

Pacotes npm podem rodar código no `install`. Em CI de risco Alto, considere `--ignore-scripts` e liberar só os necessários. Nunca rode `curl … | sh` de origem não oficial.

## 4. GitHub Actions e CI

- Fixe Actions de terceiros por SHA do commit (`uses: org/action@<sha>`), não por tag móvel.
- `permissions:` mínimas no topo do workflow (comece com `contents: read`).
- Cuidado com `pull_request_target` e `workflow_run`: rodam com segredos e podem executar código de PRs de forks. Não faça checkout do código do PR nesses gatilhos.
- Não interpole dados de PR/issue (título, branch, corpo) direto em `run:`; passe por variável de ambiente (evita injeção de comando).
- Segredos: ver [segredos.md](segredos.md).
- Branch principal protegida: PR com revisão, checks obrigatórios, sem *force push*.

## 5. Contêineres

Imagem base oficial e enxuta, com versão fixa; usuário não-root; sem segredos na imagem (nem em `ARG`/`ENV` de build); `.dockerignore` excluindo `.env` e `.git`. Escaneie a imagem (`trivy`) em risco Alto.

## 6. Publicar seu próprio pacote

Use *trusted publishing* (OIDC) do registro quando houver; 2FA na conta do registro; nunca publique `.env` ou chaves (confira com `npm pack --dry-run`).
