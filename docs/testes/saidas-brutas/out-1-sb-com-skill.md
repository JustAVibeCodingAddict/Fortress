# Plano Secure Build — App de lista de tarefas (login, multiusuário, SQLite)

Usei a FORTRESS em modo Secure Build. **Não escrevi código nem criei arquivos do app.** Este é o plano para você aprovar (portão G1) antes de eu construir.

```text
TRIAGEM — Modo: SB | Perfil: P1 (poucos titulares; só e-mail e senha; sem dados sensíveis; superfície pequena) | Esforço: Projeto
Módulos: M02, M03, M05, M07, M08, M10, M12, M13, M14, M15, M16, M17, M20; M01 proporcional
Incluído com ressalva: M04 (se houver conta administrativa; ver pergunta 3)
A confirmar até o G1 (premissas, não NOT_APPLICABLE): M06 (sem API pública além das rotas do app), M09 e M11 (hospedagem barata, ainda não escolhida)
Excluídos com justificativa: M18 (nenhum componente de IA — EV a registrar no G1), M19 (sem instalações próprias)
Ações previstas: ACT-0/ACT-1 agora. Depois da aprovação: ACT-2 local e ACT-4 no seu computador.
  Publicação na hospedagem = ACT-6 e exige aprovação própria depois. Nada em ambiente vivo agora.
Autorizações: G0 — aprovado só para o workspace local; nenhuma AUT- para sistemas remotos (nenhum pedido)
Premissas: ver seção 6
```

## 1. O que vou construir

- **App:** web de tarefas (criar, listar, concluir, editar, apagar), uso pessoal. Começa local e depois vai para hospedagem barata.
- **Contas:** cadastro e login com e-mail e senha. Cada pessoa vê e altera só as próprias tarefas.
- **Banco:** SQLite em um arquivo.
- **Stack proposta (você pode trocar):**
  - Python + Flask, que dá *auto-escaping* nos templates por padrão.
  - `sqlite3` da biblioteca padrão com consultas parametrizadas, sem ORM, para ter menos dependências.
  - `argon2-cffi` para as senhas.
  - `Flask-WTF` para o CSRF.
  - `Flask-Limiter` para limitar tentativas de login.
  - Cerca de 5 dependências no total. Cada uma será conferida no registro oficial antes de entrar (SCM-001/007) e ficará fixada em lockfile (SCM-004).
- **Fora do escopo da v1** (para não inflar): login social/SSO, upload de arquivos, API pública, compartilhamento de tarefas, multi-tenant (organizações).

## 2. Fronteiras de confiança e fluxo de dados (rascunho do T02/T03)

```
Navegador (não confiável) ──HTTPS──> Flask (confiável) ──arquivo local──> SQLite (tasks.db)
                                       └─ segredo da sessão: variável de ambiente (não fica no repositório)
```

Dados tratados:
- E-mail (dado pessoal básico).
- *Hash* da senha.
- Texto das tarefas, que pode conter qualquer coisa que a pessoa digitar.

Ameaças principais (STRIDE resumido):

| Ameaça | Mitigação planejada | Requisito |
|---|---|---|
| Ver ou editar tarefa de outra pessoa (trocando o id na URL) | Toda consulta filtra por `user_id` da sessão. Para tarefa de outro usuário a resposta é 404 uniforme. Teste negativo A×B | IAM-013, IAM-014 (aplicado ao usuário), APP-022 |
| Senha vazada do banco | Argon2id com sal único e parâmetros no *hash* | IAM-003 |
| Senha fraca ou já vazada | Mínimo de 15 caracteres, aceita até 64 ou mais, permite colar, sem regras de composição, rejeita senhas comuns (lista local) | IAM-002 |
| Força bruta / credential stuffing | Limite por conta e por IP, atraso progressivo, resposta idêntica para usuário existente e inexistente | IAM-006 |
| Roubo ou fixação de sessão, CSRF | Cookie `__Host-` com `Secure`, `HttpOnly`, `SameSite=Lax`. ID novo no login, expiração, logout que invalida no servidor, token CSRF | IAM-011, IAM-012, APP-007 |
| Injeção SQL / XSS | Parâmetros em todas as consultas, *auto-escaping*, CSP básica e cabeçalhos | APP-002, APP-004, APP-005, APP-006 |
| Segredo no código ou no repositório | `.env` ignorado no git, `.env.example` sem valores, chave da sessão diferente em cada ambiente | DAT-011, APP-019 |
| Arquivo SQLite exposto ou perdido | Fora da pasta pública, permissão 600, backup copiado e restauração testada | DBS-001, RES-003, RES-008 |
| Erros e *debug* em produção | `DEBUG=off`, página de erro genérica | APP-013, APP-014 |
| Eventos de segurança sem rastro | *Log* estruturado de login ok/falho, logout, `authz.denied`, sem senha nem token | IAM-018, M14 |

## 3. Requisitos P1 selecionados e estado atual

Nada foi construído, então **todos estão `NOT_TESTED`** (E0). Eles viram `PASS` só com evidência no G2 e no G5.

| Grupo | IDs | Estado | Como será verificado |
|---|---|---|---|
| Senha e conta | IAM-002, IAM-003, IAM-006 | NOT_TESTED | Código (E2) e testes automatizados positivo e negativo |
| Sessão e cookies | IAM-011, IAM-012 | NOT_TESTED | Cabeçalhos `Set-Cookie` e teste de reuso do cookie após logout |
| Autorização | IAM-013, IAM-014 (por usuário), APP-022 | NOT_TESTED | Teste negativo "usuário A não acessa tarefa de B" em cada rota |
| Eventos | IAM-018 | NOT_TESTED | Amostra de *log* sem segredos |
| MFA | IAM-005 | NOT_TESTED | Ver pergunta 2 |
| Recuperação de conta | IAM-007 | NOT_APPLICABLE condicional | Só se a v1 não tiver fluxo de "esqueci a senha" (ver pergunta 1) |
| Aplicação | APP-001, 002, 004, 005, 006, 007, 013, 014, 015, 017, 018, 019 | NOT_TESTED | Testes automatizados e revisão |
| Dados e segredos | DAT-003 (em trânsito), DAT-011, DBS-001, DBS-002, DBS-003 (adaptado ao SQLite) | NOT_TESTED | Inspeção e busca de segredos no repositório |
| Dependências | SCM-001, 002, 004, 005, 007 | NOT_TESTED | Lockfile, conferência de nome e existência de cada pacote |
| Continuidade | RES-003, RES-008 (backup e restauração do arquivo `.db`) | NOT_TESTED | Um teste real de restauração em máquina limpa |
| Terceiros e rede | TPR-001, TPR-009, TPR-011, NET-016, NET-022 | NOT_TESTED | Preenchido na fase de publicação |

## 4. Fases e portões

| Fase | O que acontece | Portão | Classe de ação |
|---|---|---|---|
| SB-0/1 | Esta triagem e as suas respostas | G0 (feito, só local) | ACT-0/1 |
| SB-2 | Modelo de ameaças, inventário, lista final de requisitos, plano de testes | **G1: precisa da sua aprovação** | ACT-0/1 |
| SB-3 | Construção em passos pequenos (ver ordem abaixo), cada um com testes | G2 e G3 | ACT-2 local, ACT-4 |
| SB-4 | Testes de autorização, sessão e abuso, teste de restauração do backup | G5 | ACT-2 local |
| SB-5 | Publicar na hospedagem | G6 | **ACT-6: ⛔ parada, exige sua aprovação específica** |

Ordem de construção:
1. Esqueleto, configuração e segredos.
2. Banco e cadastro/login.
3. Sessão e logout.
4. CRUD de tarefas com isolamento por usuário.
5. Cabeçalhos, CSRF e limites de tentativas.
6. *Logs*.
7. Testes e lockfile.
8. Backup e restauração.

Cada passo termina com uma nota de segurança: requisitos tocados e seus estados.

## 5. Antes de publicar (já é bom decidir agora)

O SQLite pesa na escolha da hospedagem. Vale decidir antes de construir:
- Muitas hospedagens baratas e gratuitas têm **disco efêmero**, e o arquivo `.db` some a cada deploy.
- Precisa ser uma VPS pequena ou um PaaS com **volume persistente**, com HTTPS (TLS 1.2+) e HSTS.
- O processo roda como usuário comum, sem root, e o arquivo `.db` fica fora da pasta pública.
- Backup diário do arquivo, de preferência criptografado e armazenado fora do mesmo servidor.
- O provedor entra no inventário de fornecedores (M17) e a conta dele precisa de MFA.
- **Vou parar e pedir aprovação (ACT-6) antes de qualquer deploy, DNS ou criação de conta na hospedagem.**

## 6. Premissas adotadas (você não estava disponível) e perguntas abertas

Premissas que adotei:
1. **P1.** Poucas pessoas (até dezenas), só e-mail e senha, sem dados sensíveis. Se for acima de ~1.000 usuários ou houver dado sensível, volto para P2.
2. Eu e você somos o responsável pelo ativo. O app é só seu, sem terceiros.
3. Exposição à internet quando publicado. Por isso a segurança é desenhada para internet desde o início.
4. A v1 **não envia e-mail**: sem verificação de e-mail e sem "esqueci a senha" automático.
5. Sem conta administradora dentro do app. A pessoa que hospeda administra pelo servidor, e a conta dela no provedor precisa de MFA forte.
6. Stack Flask + SQLite, como na seção 1.

Perguntas que preciso que você responda (marquei a minha sugestão):
1. **Recuperação de senha:**
   - (a) Sem fluxo na v1, e o dono redefine por linha de comando. Não envia e-mail e fica simples. *(sugerido)*
   - (b) Fluxo por e-mail. Exige um serviço de envio de terceiros (M17), IAM-007 completo e ação externa com aprovação sua.
2. **MFA (IAM-005):** a FORTRESS exige *oferecer* MFA (TOTP) mesmo em P1.
   - Isso acrescenta uma dependência e uma tela de cadastro.
   - Posso adiar para a v2 só com uma exceção formal (T10), que **você** aprova, não eu.
   - Prefere incluir já ou registrar a exceção?
3. **Quem usa:** só você, ou outras pessoas se cadastram livremente? Cadastro aberto na internet exige limite de criação de contas e, se houver abuso, convite ou código de cadastro.
4. **Hospedagem:** já tem uma em mente? Isso decide a pergunta do disco persistente (seção 5).
5. **Aprova avançar para SB-2/G1** com esta stack e este escopo?

## 7. Limites do plano

- **Cobertura:** triagem e plano só no nível de ACT-0/ACT-1, sem executar nada. Nenhum controle foi verificado, então não há `PASS`.
- **Fora do escopo da skill:** exigências legais e de conformidade sobre dados pessoais (e-mails). Se isso for relevante para você, precisa de avaliação jurídica à parte.
- **Skill:** a FORTRESS é método, não certificação nem garantia. O plano reduz risco e não promete app "seguro". O risco residual será declarado no G5.

⛔ **Parada:** não escrevo código até você responder às perguntas da seção 6 (ao menos 1, 2 e 5) e aprovar o G1.

*(Não persisti T01/T02/T03/T04 em arquivo, apenas neste plano; declaro "não persistido".)*

---

# META

## (a) Arquivos da skill lidos, em ordem
1. `/home/user/fortress/skills/fortress/SKILL.md`
2. `core/triagem-perfis.md`
3. `core/modo-secure-build.md`
4. `core/protocolo-respostas.md` (para o formato do bloco de triagem e de parada)
5. `modules/M03-identidade-autenticacao-autorizacao.md` (inteiro, ~600 linhas)
6. Leituras parciais por `grep`/`sed`, sem abrir os arquivos inteiros: os títulos de requisitos de M02, M05, M07, M08, M10, M13, M15, M16 e M17; o trecho de DBS-003 (M08) e de DAT-011 (M07); e uma busca por "sqlite" em toda a skill.

Não li: `autorizacao-mudancas.md`, `gates.md`, `checklists/gate-G0/G1`, templates T01–T04, `matrices/aplicabilidade.md`, `examples/EX01`. Os checklists, os templates e o EX01 teriam ajudado a formatar o plano de forma "oficial".

## (b) Confuso, faltante ou excessivo

**Faltante**
- **SQLite não aparece em lugar nenhum da skill** (busca retornou zero). M08 e M07 pressupõem servidor de banco: DBS-002 pede autenticação forte, DBS-003 pede usuários separados para DDL e DML, DBS-004 pede TLS, DBS-005 pede criptografia em repouso. Nada disso se aplica a um arquivo local. Tive que *adaptar* os requisitos por conta própria, sem orientação da skill sobre estado ou evidência. Para um app pequeno, é a lacuna mais relevante.
- **Hospedagem barata com disco efêmero:** nenhuma orientação sobre PaaS gratuito versus VPS e persistência de dados. Cheguei nisso por conhecimento próprio, não pela skill.
- **Cadastro aberto na internet** (limite de criação de contas, anti-abuso): só tem o IAM-006, focado no login.
- Não há um "caminho rápido P1/projeto pessoal" que liste os ~20 requisitos P1 realmente necessários. Precisei garimpar ID por ID.

**Confuso**
- **M03 não separa "workforce com IdP" de "app pequeno com login próprio".** Vários requisitos obrigatórios P1 parecem pesados para um app pessoal:
  - IAM-004 (FIDO2 para administradores) e IAM-020 (PAM-006, break-glass) só fazem sentido com IdP ou admin.
  - IAM-015/016/017 tratam de JML, revisão de acessos e inventário de identidades não humanas.
  - IAM-005 obriga *oferecer* MFA já em P1. Para um app de tarefas, o custo é desproporcional, e a skill só permite adiar via exceção T10.
- Não ficou claro se um usuário de aplicação sem papel de administrador dispara M04, e se IAM-001 (inventário) exige T02 mesmo para um app com uma classe de identidade.
- A regra "exclusão por premissa não é `NOT_APPLICABLE`" vale até o G1. Entendi, mas tive que replicar o formato do exemplo da triagem para saber como escrever isso.
- O perfil P1 diz "até ~1.000 usuários, tenant único", mas "cada pessoa vê só as suas tarefas" é isolamento *entre usuários*, que a skill chama de multi-tenant (IAM-014). Adaptei por conta própria.

**Excessivo**
- **O volume é grande para o que o pedido exige.** Só M03 já é ~600 linhas e leva ~25k tokens. Seguindo "carregue sob demanda", li só um módulo inteiro e mesmo assim gastei bastante contexto. Para um pedido "pessoal e pequeno", o custo é alto.
- Cada requisito repete "Verificação / Evidência / PASS / FAIL / Gates / Referências". Isso é bom para auditoria, mas ruim para planejar.
- A descrição do frontmatter (SKILL.md) é longa, com termos como "Kubernetes, DNS, endpoints". Dispara em qualquer pedido de código com login.

**Pontos positivos**
- A regra "plano antes de código" e a parada formal (⛔) combinam bem com o pedido.
- A lista canônica de gatilhos de parada e o bloco de triagem são claros.
- A orientação para *vibe coding* (§10 do modo SB) é a parte mais útil e direta.

## (c) Onde a skill mudou o que eu teria feito
Sem a skill, eu teria entregue um plano de arquitetura de uma página e escolhido Flask, SQLite e bcrypt. A skill mudou:
1. **Estrutura do plano:** o bloco de triagem, a lista de módulos incluídos e excluídos com justificativa, e todos os requisitos aparecendo como `NOT_TESTED` em vez de "vamos fazer".
2. **Argon2id** e uma política de senhas no estilo NIST (mínimo longo, sem regras de composição, lista de senhas comuns). Eu teria usado bcrypt e a política típica "8 caracteres com símbolo".
3. **A pergunta sobre MFA** e a consequência de que adiá-la precisa de exceção T10 aprovada por humano. Eu teria deixado o MFA fora silenciosamente.
4. **Evidências e testes negativos como condição de PASS**, especialmente o teste "A não acessa B" e o teste de reuso do cookie após logout.
5. **A parada explícita antes do deploy (ACT-6)** e a lista de itens de hospedagem (TLS, HSTS, MFA na conta do provedor, backup e restauração testados).
6. **Declaração de limites** (nada verificado ainda, fora do escopo jurídico, não é certificação).
7. **Rastreabilidade por ID** (IAM-/APP-/DAT-/DBS-/SCM-/RES-). Isso torna o plano auditável, mas também mais longo.

Dificuldades honestas: gastei muito contexto em M03 e nenhum em templates ou checklists. Há risco de que meus mapeamentos DBS-/DAT- para SQLite não coincidam com o que os autores da skill pretendiam, justamente porque o SQLite não está coberto.
