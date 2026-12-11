# FORTRESS — Kit de construção da skill

Este pacote é um briefing executável para um modelo de IA com capacidade de criação de arquivos e uso de agentes/subagentes.

## Conteúdo
- `PROMPT_CLAUDE.md`: prompt principal para entregar ao Claude Opus.
- `FORTRESS_SPEC.md`: visão, princípios, escopo, critérios de qualidade e requisitos mínimos.
- `AGENT_ORCHESTRATION.md`: modelo obrigatório de coordenação multiagente.
- `docs/` e `modules/`: diretórios reservados para a documentação produzida pelo Claude.

## Como usar
1. Extraia o ZIP em um workspace.
2. Abra o `PROMPT_CLAUDE.md` e envie seu conteúdo ao Claude Opus, habilitando acesso ao workspace e ferramentas de criação/edição de arquivos.
3. Autorize o uso de agentes/subagentes se o ambiente oferecer esse recurso.
4. Peça que ele trabalhe até concluir a documentação, testes estruturais e relatório final.
5. Traga o pacote resultante para uma revisão independente.

## Nota importante
A FORTRESS não pode prometer invulnerabilidade. Ela deve produzir requisitos, controles, evidências, limites conhecidos e riscos residuais. A execução de testes ou alterações em sistemas reais exige autorização explícita, escopo definido e salvaguardas.
