# Segredos, variáveis de ambiente e logs

## 1. Onde cada coisa fica

| Tipo | Pode ir para o cliente? | Onde guardar |
|---|---|---|
| Chave secreta de API (Stripe `sk_`, OpenAI, AWS, SendGrid), `service_role` do Supabase, segredo de JWT/sessão, senha de banco | **Nunca** | Variável de ambiente do servidor ou cofre (Vercel/Netlify env, Fly secrets, AWS Secrets Manager, Doppler, 1Password) |
| Chave publicável (Stripe `pk_`, `anon key` do Supabase, config do Firebase) | Sim, **desde que** o servidor/regras protejam os dados | Pode ficar no frontend |
| Qualquer variável `NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_`, `REACT_APP_`, `PUBLIC_`, `NUXT_PUBLIC_`, `GATSBY_` | Ela já está no cliente | Nunca coloque segredo nelas |

Tudo que vai para o navegador ou para o app mobile é público, mesmo minificado ou "escondido".

## 2. Regras

- `.env`, `.env.local`, `*.pem`, `*.key`, credenciais de cloud no `.gitignore` desde o primeiro commit. Ofereça `.env.example` com nomes e sem valores. Se o `.env` já foi commitado, o `.gitignore` não basta: `git rm --cached .env` e trate os valores como vazados (seção 3).
- O app recusa iniciar em produção se faltar um segredo obrigatório (em vez de usar um valor padrão como `"dev123"`).
- Segredos diferentes por ambiente (desenvolvimento, homologação, produção).
- Nunca exiba segredo completo na conversa, em log, em mensagem de erro ou em commit. Mascare (`sk_live_…a1b2`).
- Chave de API de terceiros com o menor escopo possível (chaves restritas do Stripe, chaves por projeto, restrição por domínio/app quando o provedor oferecer).

## 3. Segredo vazado (no repositório, no frontend, num log, num print)

1. **Rotacione primeiro** no provedor (gere nova, troque no servidor, revogue a antiga). Rotação em produção segue [acoes.md](acoes.md).
2. Confira nos logs do provedor se a chave foi usada por outros.
3. **Depois** limpe o histórico (`git filter-repo`, BFG) se o repositório tiver cópias. Apagar o arquivo ou o commit não "desvaza": repositório público é varrido por robôs em minutos.
4. Adicione proteção: scanner de segredos no pre-commit ou no CI (gitleaks), *push protection* do GitHub.

## 4. CI/CD

Segredos nas variáveis protegidas do CI, nunca no YAML. Não faça `echo` de segredo. Prefira OIDC (credencial temporária da cloud) a chaves longas. Segredos de produção só em jobs da branch principal, não em PRs de forks.

## 5. Logs

Registre eventos de segurança: login ok e falho, logout, troca de senha, mudança de papel, acesso negado, erros de validação de webhook. Não registre: senha, token, cookie de sessão, chave de API, número de cartão, documento, corpo inteiro de requisições com dados pessoais. Use redação automática no logger quando houver.

## 6. Criptografia

Use bibliotecas prontas e algoritmos padrão (AES-GCM, ChaCha20-Poly1305, libsodium); nunca invente esquema. Números aleatórios para tokens: gerador criptográfico (`secrets`, `crypto.randomBytes`, `crypto.getRandomValues`), nunca `Math.random` ou `random`. Comparar tokens: comparação em tempo constante (`hmac.compare_digest`, `crypto.timingSafeEqual`).
