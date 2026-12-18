# Publicar: hospedagem, banco e infraestrutura

## 1. Checklist antes do primeiro deploy

Marque o que foi conferido e diga o que ficou sem conferir.

- [ ] HTTPS ativo (certificado automático da plataforma ou Let's Encrypt); HTTP redireciona; HSTS depois que tudo funciona em HTTPS.
- [ ] Debug desligado, erros genéricos, `NODE_ENV=production` / `DEBUG=False` / equivalente.
- [ ] Segredos configurados no painel da hospedagem, nenhum no repositório ou no bundle do frontend ([segredos.md](segredos.md)).
- [ ] Banco **não acessível pela internet** (rede privada, firewall ou lista de IPs), com usuário próprio do app sem privilégio de admin. Banco gerenciado com RLS/regras quando o cliente acessa direto ([stack-supabase-firebase.md](stack-supabase-firebase.md)).
- [ ] *Backup* automático do banco, guardado fora do mesmo servidor, e **uma restauração testada**.
- [ ] Rotas de teste, seed, admin padrão e contas de exemplo removidas ou protegidas; senhas padrão trocadas.
- [ ] Buckets e armazenamento de arquivos privados; acesso por URL assinada.
- [ ] Contas da hospedagem, do domínio, do GitHub e da cloud com MFA; cobrança com alerta de gastos.
- [ ] Logs de erro e de eventos de login acessíveis por algum tempo (para investigar depois).
- [ ] Dependências auditadas ([dependencias.md](dependencias.md)).

## 2. Escolha de hospedagem

- **SQLite ou arquivos locais:** precisa de disco persistente (VPS ou volume). Em plataformas com disco efêmero ou *serverless*, o arquivo some a cada deploy: use banco gerenciado.
- **Plataformas gerenciadas** (Vercel, Netlify, Render, Fly, Railway, Cloud Run) cuidam de sistema operacional e TLS; você cuida de segredos, banco e código.
- **VPS:** você cuida de tudo da seção 3.

## 3. Servidor próprio (VPS)

- Atualizações de segurança automáticas (`unattended-upgrades` ou equivalente).
- SSH só por chave, sem login de root, sem senha; porta SSH restrita quando possível.
- Firewall liberando só 80/443 (e SSH); banco e Redis escutando em `127.0.0.1` ou rede privada.
- App rodando como usuário sem privilégio, atrás de proxy reverso (Caddy, Nginx) que termina TLS.
- `fail2ban` ou equivalente para SSH. Arquivo do banco com permissão restrita (`600`), fora da pasta servida.

## 4. Cloud (AWS, GCP, Azure)

Conta root/owner só para emergência, com MFA; usuários e papéis com o mínimo necessário; nada de chaves de acesso longas em máquinas (use papéis de instância/OIDC); *security groups* fechados por padrão; buckets com bloqueio de acesso público; logs de auditoria da conta ligados (CloudTrail ou equivalente); alerta de cobrança. Infra como código revisada e, em risco Alto, escaneada (`checkov`, `trivy config`).

## 5. Contêineres e Kubernetes

Imagem sem segredos e com usuário não-root ([dependencias.md](dependencias.md)). No Kubernetes: sem contêiner privilegiado, *network policies* restringindo tráfego, segredos via mecanismo do cluster ou cofre, RBAC mínimo, painel/API do cluster sem exposição pública.

## 6. Domínio e e-mail

MFA e trava de transferência no registrador. Registros DNS órfãos (apontando para serviço desativado) são removidos, porque permitem *subdomain takeover*. Para enviar e-mail do domínio: SPF, DKIM e DMARC configurados.

## 7. Depois do lançamento

Atualize dependências e o sistema com regularidade; revise acessos de quem saiu do projeto; teste a restauração do backup de tempos em tempos; tenha um jeito de saber se o site caiu ou se houve pico de erros de login.
