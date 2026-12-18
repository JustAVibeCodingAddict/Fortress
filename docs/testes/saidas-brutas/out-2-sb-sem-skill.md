# Plano: app de tarefas (login + isolamento por usuário + SQLite)

**Aviso:** não tenho a skill FORTRESS nesta sessão, então não sigo o "Secure Build" oficial dela. Montei o plano com o meu próprio conhecimento de segurança web (OWASP). Se a FORTRESS tem etapas ou formato específicos, me diga e eu adapto. Nenhum código foi escrito.

## Suposições (não pude perguntar, corrija se estiverem erradas)
1. Stack: **Python + Flask** com `sqlite3` da biblioteca padrão. É a menor quantidade de peças para o que você pediu. Se preferir Node, o plano vale igual.
2. Interface: páginas HTML renderizadas no servidor (Jinja), sem framework de front-end e sem API separada.
3. Cadastro aberto por padrão, com uma variável `ALLOW_SIGNUP=0` para fechar depois de criar sua conta (é uso pessoal e a hospedagem vai ficar exposta).
4. **Sem** recuperação de senha por e-mail nem verificação de e-mail nesta versão. Isso exige serviço de envio e é a parte mais arriscada de um login. Reset de senha fica manual, por um comando de linha no servidor.
5. Hospedagem alvo: **VPS barato ou PaaS com disco persistente**. SQLite grava em arquivo, então hospedagens serverless ou com disco efêmero (Vercel, Cloud Run, Heroku grátis) perdem os dados. Esse é o principal risco da migração.

## Escopo mínimo
- Cadastro, login, logout.
- Tarefas: criar, listar, marcar como feita, editar, apagar. Campos: `título` e `feita`.
- Cada usuário só vê e altera as próprias tarefas.

**Fora do escopo (de propósito):** recuperação de senha, 2FA, login social, compartilhamento de tarefas, API pública, painel de admin.

## Estrutura (4 arquivos)
```
app.py          # rotas, sessão, acesso ao banco
schema.sql      # tabelas
templates/      # base, login, cadastro, tarefas
test_app.py     # testes de segurança e isolamento
requirements.txt  # flask, flask-wtf, gunicorn (+ flask-limiter)
```

## Banco (SQLite)
```
users(id, email UNIQUE COLLATE NOCASE, password_hash, created_at)
tasks(id, user_id REFERENCES users ON DELETE CASCADE, title, done, created_at)
```
`PRAGMA foreign_keys=ON` em cada conexão. O arquivo fica fora da pasta de arquivos públicos, com permissão `600`.

## Controles de segurança (o coração do "Secure Build")
| Risco | Controle |
|---|---|
| Ver tarefa de outro usuário (IDOR) | Toda consulta de tarefa leva `WHERE id=? AND user_id=?` com o usuário vindo da sessão, nunca de campo do formulário. Tarefa de outro usuário responde 404. |
| SQL injection | Só consultas parametrizadas (`?`), sem montar SQL com texto. |
| Senhas | Hash com scrypt (`werkzeug.security`), mínimo de 10 caracteres, sem guardar senha em texto nem em log. |
| Força bruta no login | Limite por IP e por e-mail (Flask-Limiter), por exemplo 5 tentativas por minuto. |
| Enumeração de contas | Mensagem única "e-mail ou senha incorretos". No cadastro, resposta neutra quando o e-mail já existe. |
| Sessão | Cookie `HttpOnly`, `Secure` (em produção), `SameSite=Lax`. Sessão renovada no login (contra fixação). Logout limpa a sessão. Expira em 7 dias. |
| CSRF | Flask-WTF `CSRFProtect` em todos os POST, incluindo logout e apagar. |
| XSS | Jinja com autoescape ligado, sem `|safe`, sem JS inline. |
| Cabeçalhos | CSP restritiva (`default-src 'self'`), `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`. HSTS em produção. |
| Segredos | `SECRET_KEY` vem de variável de ambiente. O app **recusa iniciar** em produção sem ela. Nada de segredo no repositório (`.env` no `.gitignore`). |
| Entrada | Validar e-mail e tamanho do título (1 a 200 caracteres) no servidor. |
| Erros | `DEBUG` desligado em produção. Páginas de erro genéricas, sem stack trace. |
| Dependências | Versões fixadas e `pip-audit` antes de publicar. |

## Rodando no seu computador
`flask run` em `127.0.0.1` (não em `0.0.0.0`), banco em `./data/app.db`. Cookie `Secure` desligado só em modo local, controlado por `APP_ENV=dev`.

## Publicação depois (checklist)
1. Servir com `gunicorn` atrás de HTTPS. Caddy ou o proxy da hospedagem já emite certificado.
2. `APP_ENV=prod`, `SECRET_KEY` gerada (`python -c "import secrets;print(secrets.token_hex(32))"`), `ALLOW_SIGNUP=0` depois de criar sua conta.
3. Volume persistente para `app.db` + **backup** diário (`sqlite3 app.db ".backup"` copiado para fora do servidor).
4. Uma única instância/worker de escrita (SQLite não escala horizontalmente; para uso pessoal basta).
5. Firewall só com 80/443 e SSH por chave.

## Testes (obrigatórios antes de considerar pronto)
- Usuário B recebe 404 ao tentar ler, editar ou apagar tarefa do usuário A.
- Rotas de tarefas redirecionam para login sem sessão.
- POST sem token CSRF é rejeitado.
- Login errado não revela se o e-mail existe.
- 6ª tentativa seguida de login é bloqueada.
- Título com `<script>` aparece escapado.

## Ordem de trabalho
1. Esquema + cadastro/login/logout + testes de auth.
2. CRUD de tarefas com filtro por `user_id` + testes de isolamento.
3. Cabeçalhos, limite de tentativas, configuração de produção.
4. Checklist de publicação.

## Perguntas em aberto (uma resposta minha mudaria o plano)
- Você prefere Python/Flask ou outra linguagem?
- Cadastro aberto ou só a sua conta (e eventualmente poucas pessoas)?
- Qual hospedagem pretende usar? Define se SQLite funciona ou se vale trocar por outro banco.
- Quer recuperação de senha por e-mail? Se sim, entra serviço de envio e tokens de uso único.

**Posso começar a escrever o código quando você aprovar o plano (ou ajustar as suposições acima).**

*Não verifiquei:* versões atuais das bibliotecas e requisitos específicos da sua hospedagem. Risco principal: escolher hospedagem de disco efêmero e perder o banco.
