# Python: Django, Flask, FastAPI

## Django

- Produção: `DEBUG = False`, `ALLOWED_HOSTS` explícito, `SECRET_KEY` do ambiente, e:

```python
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000   # depois que o HTTPS estiver funcionando
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")  # só atrás de proxy que define esse cabeçalho
```

- Rode `python manage.py check --deploy` antes de publicar.
- Mantenha `CsrfViewMiddleware`; não use `@csrf_exempt` em views com sessão.
- ORM por padrão; `raw()`, `extra()` e `cursor.execute()` só com parâmetros.
- Objeto do usuário: `get_object_or_404(Task, pk=pk, owner=request.user)`.
- `mark_safe` e `|safe` só com conteúdo sanitizado.
- DRF: `DEFAULT_PERMISSION_CLASSES = ["rest_framework.permissions.IsAuthenticated"]`; `get_queryset()` filtrando pelo usuário; serializers com `fields` explícitos (nunca `"__all__"` para escrita); campos sensíveis como `read_only`.

## Flask

- `SECRET_KEY` do ambiente, longa e aleatória; o app não sobe sem ela.
- **Nunca `debug=True` fora da sua máquina:** o debugger do Werkzeug permite executar código. Em produção, sirva com gunicorn/waitress atrás de proxy.
- Cookies: `SESSION_COOKIE_SECURE=True`, `SESSION_COOKIE_HTTPONLY=True`, `SESSION_COOKIE_SAMESITE="Lax"`; `session.clear()` no login e no logout.
- CSRF: `Flask-WTF` (`CSRFProtect`). *Rate limit*: `Flask-Limiter`.
- Templates `.html` com Jinja escapam por padrão; **nunca** `render_template_string` com entrada do usuário (SSTI → execução de código).
- Senhas: `werkzeug.security.generate_password_hash` (scrypt por padrão nas versões atuais) ou `argon2-cffi`.

## FastAPI

- Autenticação em cada rota com `Depends(get_current_user)` ou nas dependências do router; rota sem dependência é pública.
- Modelos de entrada com `model_config = ConfigDict(extra="forbid")`; `response_model` para não devolver campos internos.
- `CORSMiddleware` com `allow_origins` explícito (nunca `["*"]` com `allow_credentials=True`).
- Desligue `/docs` e `/openapi.json` em produção se a API não for pública.

## Python em geral

- `subprocess.run([...])` com lista e sem `shell=True`.
- `yaml.safe_load`; nunca `pickle`/`shelve`/`marshal` com dado externo.
- `requests`/`httpx` sempre com `timeout`; nunca `verify=False` em produção.
- Tokens: `secrets.token_urlsafe(32)`; comparação: `hmac.compare_digest`.
- `passlib` está sem manutenção: prefira `argon2-cffi`, `pwdlib` ou o hasher do framework.
- SQLAlchemy: `text()` só com parâmetros nomeados (`:id`).
