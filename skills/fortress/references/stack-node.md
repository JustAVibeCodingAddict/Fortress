# Node.js (Express, Fastify, Nest e similares)

## Configuração base (Express)

```js
app.disable("x-powered-by");
app.use(helmet());                                   // cabeçalhos de segurança
app.use(express.json({ limit: "100kb" }));           // limite de corpo
app.use(cors({ origin: ["https://meuapp.com"], credentials: true }));
app.set("trust proxy", 1);                           // número exato de proxies na frente; sem proxy, não ative (o cliente falsifica o IP)
app.use("/auth", rateLimit({ windowMs: 60_000, limit: 10 }));
```

Em Fastify e Nest, use os equivalentes oficiais (`@fastify/helmet`, `@fastify/rate-limit`, `@nestjs/throttler`). Com várias instâncias ou *serverless*, o *rate limit* precisa de store compartilhado (Redis).

- `NODE_ENV=production`: sem isso, o Express devolve stack trace nos erros. Tenha um *error handler* que responde mensagem genérica.
- Sessão: `express-session` com store persistente (não o `MemoryStore` padrão) e cookie `httpOnly`, `secure`, `sameSite`; ou cookie assinado com segredo do ambiente.

## Entrada

- Valide corpo, query e params com schema (Zod, Joi, class-validator), rejeitando campos extras (`.strict()`).
- **Prototype pollution:** não faça *merge* profundo de objetos vindos do cliente em objetos da aplicação; valide antes; cuidado com chaves `__proto__`, `constructor`, `prototype`.
- **MongoDB:** valide tipos para impedir operadores (`{"$gt": ""}`); no Mongoose, ative `sanitizeFilter`.
- **SQL:** *query builder*/ORM ou parâmetros (`$1`); em Knex/Sequelize, nada de `raw` com interpolação.
- **Comandos:** `execFile`/`spawn` com lista de argumentos, nunca `exec` com string montada.
- **Arquivos:** `path.resolve(base, nome)` e confira que o resultado começa com `base + path.sep`.

## Autenticação

- JWT: `jwt.verify(token, key, { algorithms: ["HS256"] })` (ou o algoritmo usado), com `audience`/`issuer` quando houver.
- Senhas: `argon2` ou `bcrypt` (pacotes nativos mantidos); nunca `crypto.createHash("md5")`.
- Tokens aleatórios: `crypto.randomBytes(32).toString("hex")` ou `crypto.randomUUID()`; comparação com `crypto.timingSafeEqual`.

## Diversos

- `fetch`/`axios` com URL do usuário: ver SSRF em [web-api.md](web-api.md); defina timeout.
- Não use `eval`, `new Function` ou `vm` como sandbox para código do usuário (`vm` não é fronteira de segurança).
- `npm ci` em CI e produção; auditoria com `npm audit` ([dependencias.md](dependencias.md)).
