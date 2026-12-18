# Rotas, formulários e APIs

## 1. Injeção

- **SQL:** parâmetros (`?`, `$1`, `:nome`) ou ORM. Nome de coluna ou ordenação vindos do usuário: lista permitida, nunca interpolação.
- **NoSQL:** valide tipos; não deixe objetos do cliente virarem filtro (`{"$ne": null}` no campo senha).
- **Shell:** evite. Se precisar, passe argumentos como lista (`execFile`, `subprocess.run([...])`), nunca `shell=True` ou `exec` com texto montado.
- **Templates:** nunca renderize template construído com entrada do usuário (`render_template_string(user_input)`, `new Function`, `eval`).
- **Caminhos:** não monte caminho com entrada do usuário; se precisar, normalize e confira que o resultado fica dentro da pasta permitida.
- **XML:** desative entidades externas (XXE) no parser.

## 2. XSS

Deixe o framework escapar. Se precisar renderizar HTML do usuário (rich text, markdown), sanitize com biblioteca mantida (DOMPurify, bleach/nh3) no servidor ou antes de inserir. Cuidado com `href` vindo do usuário (`javascript:`). Defina CSP (seção 6).

## 3. CSRF

Com autenticação por cookie, ações que mudam estado precisam de proteção: `SameSite=Lax` ou `Strict` **mais** token CSRF do framework (Django, Rails e Laravel já trazem; Flask: Flask-WTF; Express: biblioteca de CSRF ou checagem de `Origin`). GET nunca muda estado. APIs com token no cabeçalho `Authorization` (não em cookie) não precisam de token CSRF.

## 4. CORS

Lista explícita de origens. Nunca `Access-Control-Allow-Origin: *` junto com credenciais, nem refletir qualquer `Origin` recebido. API usada só pelo próprio site no mesmo domínio não precisa de CORS.

## 5. SSRF e redirects

Recurso que busca URL do usuário (preview de link, importar imagem, webhook configurável): aceite só `http(s)`, resolva o DNS e bloqueie endereços privados, *loopback*, *link-local* (inclui `169.254.169.254`, metadados de cloud) e IPv6 equivalentes; conecte ao IP já validado (ou use biblioteca de filtro de SSRF), porque uma segunda resolução pode devolver outro IP (*DNS rebinding*); valide de novo a cada redirect; use timeout e limite de tamanho. Redirect após login: só caminhos relativos ou domínios de uma lista.

## 6. Cabeçalhos de resposta

```text
Strict-Transport-Security: max-age=31536000; includeSubDomains   (só depois do HTTPS funcionando)
Content-Security-Policy: default-src 'self'; frame-ancestors 'none'; object-src 'none'   (ajuste ao app)
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
```

Use o pacote do framework (helmet no Express, `SECURE_*` no Django, `headers()` no Next.js) em vez de escrever à mão. Comece a CSP em `Report-Only` se o app tiver muitos scripts de terceiros.

## 7. Uploads

Limite de tamanho; tipo conferido pelo conteúdo, não só pela extensão; nome gerado pelo servidor; armazenamento fora da pasta pública e sem execução (bucket privado com URL assinada é o padrão bom). Imagens: reprocessar remove metadados (localização). SVG e HTML enviados por usuário são vetores de XSS: sirva com `Content-Disposition: attachment` ou de outro domínio.

## 8. Limites e abuso

*Rate limit* nos endpoints sensíveis (login, cadastro, reset, envio de e-mail/SMS, busca, IA). Contador em memória não vale entre instâncias: em *serverless* ou com réplicas, use Redis/Upstash ou o limitador/WAF da plataforma. Limite de tamanho do corpo. Paginação com teto. GraphQL: limite de profundidade e complexidade, introspecção desligada em produção se não for API pública.

## 9. Erros

Resposta genérica para o usuário ("erro interno, código X"); detalhe só no log do servidor. Exceção não tratada não pode devolver stack trace, SQL ou caminho de arquivo. Falha de checagem de segurança deve negar, nunca liberar por padrão.

## 10. Validação

Valide no servidor com schema (Zod, Pydantic, Joi, serializers do Django/DRF): tipo, tamanho, formato, campos permitidos. Validação no frontend é só conforto do usuário.

## 11. Desserialização

Nunca `pickle`, `yaml.load` sem `SafeLoader`, `Marshal`, `unserialize` do PHP ou desserialização Java com dados do usuário. Use JSON com schema.
