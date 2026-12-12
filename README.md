# FORTRESS — Universal Security Engineering & Assurance

Skill para agentes de IA (Claude Code, apps do Claude e outros agentes de código) projetarem, construírem, avaliarem e endurecerem sistemas com segurança **baseada em evidência**: de um app pequeno feito por *vibe coding* a um ambiente corporativo híbrido.

> *English summary:* an Agent Skill (in Brazilian Portuguese) that makes coding agents do security work by the book: triage, explicit authorization per action class, evidence states instead of claims, gates G0–G7 and 20 domain modules (511 testable requirements). Install instructions below.

> **O que a FORTRESS não é:** *scanner*, certificação, garantia de ausência de vulnerabilidades, aconselhamento jurídico ou substituto de profissionais responsáveis e da aprovação do dono do sistema. Ela orienta, organiza, exige evidências, controla autorizações e declara limites.

**Versão:** `1.0.0-rc.1`, candidata. Ainda não passou por piloto em projeto real (ver [limitações](skills/fortress/RELATORIO_QUALIDADE.md)).

## O que ela faz

- **Triagem** de cada pedido: modo (*Secure Build* para o novo, *Assess & Harden* para o existente), perfil de garantia (`P1`/`P2`/`P3`) e módulos aplicáveis.
- **Autorização explícita** por classe de ação (`ACT-0` orientação … `ACT-6` mudança em produção) e proibições absolutas: sem DoS, sem exploração destrutiva, sem testar ativos de terceiros sem autorização.
- **20 módulos** (identidade, APIs, dados, bancos, servidores, redes, cloud, CI/CD, cadeia de suprimentos, detecção, resiliência, IA/LLM e outros) com requisitos testáveis, evidência esperada e critérios PASS/FAIL.
- **Gates G0–G7** e estados honestos (`PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED`): o que não foi testado não vira aprovação.
- **14 templates**, checklists, matrizes de rastreabilidade e 3 exemplos completos.

## Instalação

### Claude Code (plugin)

Dentro do Claude Code:

```
/plugin marketplace add JustAVibeCodingAddict/Fortress
/plugin install fortress@fortress
```

Ou pelo terminal:

```bash
claude plugin marketplace add JustAVibeCodingAddict/Fortress
claude plugin install fortress@fortress
```

Se o Claude Code pedir, rode `/reload-plugins`. Para atualizar depois: `/plugin marketplace update fortress`.

### Claude Code (cópia manual)

```bash
git clone https://github.com/JustAVibeCodingAddict/Fortress.git
mkdir -p ~/.claude/skills
cp -r Fortress/skills/fortress ~/.claude/skills/
```

Para um projeto só, copie para `<projeto>/.claude/skills/fortress`. Nesse caso, proteja a pasta com CODEOWNERS ou *branch protection*: quem edita a skill edita as regras do agente.

### Claude (claude.ai, desktop e mobile)

1. Baixe `fortress.zip` na página de [Releases](https://github.com/JustAVibeCodingAddict/Fortress/releases).
2. No Claude, abra *Customize → Skills → + → Upload a skill* e envie o ZIP sem descompactar. O caminho exato do menu pode mudar com a versão do app, e a execução de código precisa estar habilitada.

Não use o botão *Code → Download ZIP* do GitHub para isso: ele baixa o repositório inteiro, e o app espera a pasta `fortress/` com o `SKILL.md` dentro.

### Outros agentes (Cursor, Windsurf, Codex, Copilot etc.)

Copie `skills/fortress/` para o seu repositório e aponte para `fortress/SKILL.md` nas regras do agente (`AGENTS.md` ou equivalente), pedindo que ele carregue os outros arquivos sob demanda.

## Uso

A skill é ativada sozinha em pedidos de segurança ou antes de ações em sistemas vivos. Você também pode chamá-la pelo nome:

- "Vou criar um app de agendamento com login e pagamento. Use a FORTRESS no modo Secure Build."
- "Avalie a segurança desta API (código em `./api`) e proponha um plano de correção." O agente entrega achados e plano e **para** para sua aprovação antes de corrigir.
- "Revise este PR com a FORTRESS."
- "Achamos um processo estranho no servidor." Fluxo de incidente: preservar evidências antes de qualquer mudança.

**Recomendado:** a skill só vale quando é carregada, e um pedido comum como "suba isso" pode não carregá-la. Copie o bloco de [regras sempre ativas](skills/fortress/README.md#7-regras-sempre-ativas) para o `CLAUDE.md` ou `AGENTS.md` do seu projeto.

## Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| [`skills/fortress/`](skills/fortress/SKILL.md) | A skill (é o que se instala). Documentação interna em [`skills/fortress/README.md`](skills/fortress/README.md) |
| [`docs/build/`](docs/build/DECISOES_PREMISSAS.md) | Registro da construção: especificação original, decisões, revisões. Não é necessário para usar |
| `.claude-plugin/` | Catálogo de plugin do Claude Code |
| [`CHANGELOG`](skills/fortress/CHANGELOG.md) | Histórico de versões |

Integridade: dentro da pasta da skill, `sha256sum -c MANIFEST.sha256` confere os arquivos. Para avaliar repositórios de terceiros, instale a skill no seu usuário, não no repositório avaliado: uma cópia dentro dele é conteúdo analisado e pode ter sido adulterada.

Validação (Python 3, só biblioteca padrão):

```bash
python3 -I skills/fortress/tools/validate_fortress.py
python3 -I skills/fortress/tools/validate_fortress.py --selftest
```

## Licença

[MIT](LICENSE).
