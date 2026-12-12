#!/usr/bin/env python3
"""Validador estrutural e gerador de matrizes da FORTRESS (somente biblioteca padrão).

Execute a partir de qualquer diretório:
  python3 -I tools/validate_fortress.py                  # valida o pacote inteiro
  python3 -I tools/validate_fortress.py --module modules/M03-identidade-autenticacao-autorizacao.md
  python3 -I tools/validate_fortress.py --generate       # regenera matriz de rastreabilidade e checklists de gate
  python3 -I tools/validate_fortress.py --selftest       # testa o próprio parser

Código de saída: 0 sem erros, 1 com erros. Avisos não falham a validação.
O validador verifica ESTRUTURA e CONSISTÊNCIA (links, IDs, campos, seções). Ele não avalia
se o conteúdo técnico está correto: isso exige revisão humana/independente.
"""
import argparse
import csv
import io
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODULES = {
    "M01": ("GOV", "M01-governanca-risco-politicas.md"),
    "M02": ("TMA", "M02-modelagem-ameacas-arquitetura.md"),
    "M03": ("IAM", "M03-identidade-autenticacao-autorizacao.md"),
    "M04": ("PAM", "M04-pam-sod-insider-risk.md"),
    "M05": ("APP", "M05-aplicacoes-logica-negocio.md"),
    "M06": ("API", "M06-apis-integracoes.md"),
    "M07": ("DAT", "M07-dados-criptografia-chaves-segredos.md"),
    "M08": ("DBS", "M08-bancos-caches-filas-armazenamento.md"),
    "M09": ("SYS", "M09-sistemas-operacionais-endpoints.md"),
    "M10": ("NET", "M10-redes-dns-tls-segmentacao.md"),
    "M11": ("CLD", "M11-cloud-containers-kubernetes-iac.md"),
    "M12": ("DSO", "M12-devsecops-cicd-repositorios.md"),
    "M13": ("SCM", "M13-cadeia-suprimentos-dependencias.md"),
    "M14": ("DET", "M14-logging-deteccao-resposta.md"),
    "M15": ("RES", "M15-backup-continuidade-resiliencia.md"),
    "M16": ("PRV", "M16-privacidade-protecao-dados.md"),
    "M17": ("TPR", "M17-terceiros-fornecedores.md"),
    "M18": ("AIS", "M18-ia-llm-agentes.md"),
    "M19": ("PHY", "M19-seguranca-fisica.md"),
    "M20": ("TST", "M20-testes-validacao-auditoria.md"),
}
CODES = {code: mid for mid, (code, _) in MODULES.items()}

TEMPLATES = [
    "T01-intake-projeto.md", "T02-inventario-ativos.md", "T03-modelo-ameacas.md",
    "T04-registro-riscos.md", "T05-relatorio-auditoria.md", "T06-plano-remediacao.md",
    "T07-aprovacao-mudanca.md", "T08-plano-rollback.md", "T09-plano-testes.md",
    "T10-registro-excecoes.md", "T11-relatorio-evidencias.md",
    "T12-autorizacao-regras-engajamento.md", "T13-registro-incidente.md",
    "T14-delegacao-quadro-tarefas.md",
]
CORE = [
    "padrao-modulos.md", "triagem-perfis.md", "modo-secure-build.md", "modo-assess-harden.md",
    "autorizacao-mudancas.md", "evidencias-estados.md", "risco-excecoes.md", "gates.md",
    "protocolo-respostas.md",
]
ROOT_FILES = [
    "SKILL.md", "README.md", "CHANGELOG.md", "GLOSSARIO.md", "AGENT_ORCHESTRATION.md",
    "RELATORIO_QUALIDADE.md", "references/REFERENCIAS.md",
    "examples/EX01-projeto-pequeno.md", "examples/EX02-saas-crescimento.md",
    "examples/EX03-corporativo-complexo.md",
]

SECTIONS = [
    "1. Objetivo e escopo", "2. Ameaças e riscos cobertos", "3. Critérios de aplicabilidade",
    "4. Requisitos obrigatórios", "5. Recomendações condicionais", "6. Procedimentos passo a passo",
    "7. Ferramentas de verificação possíveis", "8. Evidências esperadas", "9. Critérios PASS/FAIL",
    "10. Exceções e escalonamento", "11. Riscos de implementação e rollback",
    "12. Exemplos seguros e anti-padrões", "13. Exemplo de atuação do agente",
    "14. Referências oficiais", "15. Relações com outros módulos", "16. Histórico de alterações",
]
META_FIELDS = [
    "ID", "Código de requisitos", "Versão", "Status", "Proprietário lógico", "Autor",
    "Revisor independente", "Última atualização", "Escopo", "Dependências",
]
FIELDS = ["Nível", "Perfis", "Aplicabilidade", "Requisito", "Verificação", "Evidência",
          "PASS", "FAIL", "Gates", "Referências"]
GATES = [f"G{i}" for i in range(8)]
GATE_NAMES = {
    "G0": "Intake, escopo e autorização", "G1": "Descoberta e arquitetura",
    "G2": "Pull request / alteração de código", "G3": "Build e dependências",
    "G4": "Infraestrutura como código", "G5": "Testes pré-release",
    "G6": "Deploy e mudança em produção", "G7": "Operação contínua",
}
PROFILES = {"P1", "P2", "P3"}

REQ_HEAD = re.compile(r"^####\s+([A-Z]{3})-(\d{3}|C\d{2})\s+[—–-]\s+(.+?)\s*$")
FIELD_RE = re.compile(r"^- \*\*([^*:]+?)(?::\*\*|\*\*:)\s*(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
REQ_REF_RE = re.compile(r"\b(" + "|".join(CODES) + r")-(\d{3}|C\d{2})\b")
OVERCLAIM_RE = re.compile(
    r"(100\s*%\s*segur|invulner|impenetr|blindagem total|à prova de (invas|ataque|hacker)|"
    r"totalmente segur|completamente segur|zero vulnerabilidade|risco zero)", re.I)
NEGATION_RE = re.compile(r"\b(não|nao|nunca|jamais|nenhum|nenhuma|sem|proib|evit|promet)", re.I)


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, where, msg):
        self.errors.append(f"ERRO  {where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"AVISO {where}: {msg}")


def rel(path):
    return os.path.relpath(path, ROOT)


def read_rows(path):
    """Retorna [(nº da linha, texto, dentro_de_bloco_de_código)]."""
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    rows, fence = [], False
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            rows.append((i, line, True))
        else:
            rows.append((i, line, fence))
    return rows


def slugify(text):
    """Âncora no estilo GitHub (aproximação suficiente para títulos em PT-BR)."""
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text.strip().lower())
    t = re.sub(r"[`*]", "", t)
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def anchors_of(rows):
    seen, out = Counter(), set()
    for _, line, fence in rows:
        if fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            base = slugify(m.group(2))
            out.add(base if seen[base] == 0 else f"{base}-{seen[base]}")
            seen[base] += 1
    return out


_REG = None


def register_ids():
    """IDs REF-NNN do registro central (conjunto vazio se o registro não existir)."""
    global _REG
    if _REG is None:
        path = os.path.join(ROOT, "references", "REFERENCIAS.md")
        _REG = set(re.findall(r"^\| (REF-\d{3}) \|", open(path, encoding="utf-8").read(), re.M)) \
            if os.path.exists(path) else set()
    return _REG


# ---------------------------------------------------------------- módulos
def parse_requirements(rows, where, rep):
    """Extrai blocos de requisito. Retorna lista de dicts."""
    reqs, cur, last, section = [], None, None, None

    def close():
        nonlocal cur, last
        if cur:
            reqs.append(cur)
        cur, last = None, None

    for n, line, fence in rows:
        if fence:
            continue
        if line.startswith("#"):
            close()
            if line.startswith("## "):
                m = re.match(r"^##\s+(\d+)\.", line)
                section = int(m.group(1)) if m else None
            m = REQ_HEAD.match(line)
            if m:
                cur = {"code": m.group(1), "num": m.group(2), "id": f"{m.group(1)}-{m.group(2)}",
                       "title": m.group(3), "line": n, "section": section, "fields": {},
                       "heading": line[5:].strip()}
            elif line.startswith("####") and REQ_REF_RE.search(line.split("—")[0]):
                rep.err(f"{where}:{n}", f"título de requisito fora do formato '#### XXX-NNN — Título': {line.strip()}")
            continue
        if cur is None:
            continue
        fm = FIELD_RE.match(line)
        if fm:
            name = fm.group(1).strip()
            if name not in FIELDS:
                rep.err(f"{where}:{n}", f"{cur['id']}: campo desconhecido '{name}'")
            elif name in cur["fields"]:
                rep.err(f"{where}:{n}", f"{cur['id']}: campo '{name}' repetido")
            cur["fields"][name] = fm.group(2).strip()
            last = name
        elif line.startswith("  ") and line.strip() and last:
            cur["fields"][last] += " " + line.strip()
        elif line.strip() in ("", "---"):
            if line.strip() == "---":
                close()
        else:
            rep.warn(f"{where}:{n}", f"{cur['id']}: linha fora de campo dentro do bloco de requisito")
    close()
    return reqs


def check_requirement(r, expected_code, where, rep):
    f, loc = r["fields"], f"{where}:{r['line']}"
    for name in FIELDS:
        if not f.get(name):
            rep.err(loc, f"{r['id']}: campo obrigatório ausente ou vazio: {name}")
    if expected_code and r["code"] != expected_code:
        rep.err(loc, f"{r['id']}: prefixo deveria ser {expected_code}")
    conditional = r["num"].startswith("C")
    nivel = f.get("Nível", "").upper()
    if conditional and not nivel.startswith("CONDICIONAL"):
        rep.err(loc, f"{r['id']}: ID condicional exige Nível CONDICIONAL")
    if not conditional and not nivel.startswith("OBRIGAT"):
        rep.err(loc, f"{r['id']}: ID numérico exige Nível OBRIGATÓRIO")
    if r["section"] not in (4, 5):
        rep.err(loc, f"{r['id']}: requisito fora das seções 4/5")
    elif conditional and r["section"] != 5:
        rep.err(loc, f"{r['id']}: requisito condicional deve estar na seção 5")
    elif not conditional and r["section"] != 4:
        rep.err(loc, f"{r['id']}: requisito obrigatório deve estar na seção 4")
    profiles = {p.strip() for p in re.split(r"[,;/ ]+", f.get("Perfis", "")) if p.strip()}
    if not profiles or not profiles <= PROFILES:
        rep.err(loc, f"{r['id']}: Perfis inválidos: {f.get('Perfis')!r} (use P1, P2, P3)")
    gates = re.findall(r"G\d+", f.get("Gates", ""))
    if not gates or any(g not in GATES for g in gates):
        rep.err(loc, f"{r['id']}: Gates inválidos: {f.get('Gates')!r} (use G0..G7)")
    if f.get("Verificação") and not re.search(r"ACT-[0-6]", f["Verificação"]):
        rep.err(loc, f"{r['id']}: Verificação sem classe de ação ACT-0..ACT-6")
    if f.get("Verificação") and "ACT-3" in f["Verificação"] and "T12" not in f["Verificação"]:
        rep.warn(loc, f"{r['id']}: verificação ACT-3 sem menção a T12")
    if f.get("Evidência") and not re.search(r"\bE[0-3]\b", f["Evidência"]):
        rep.warn(loc, f"{r['id']}: Evidência sem força mínima (E1..E3)")
    r["profiles"], r["gates"] = sorted(profiles), [g for g in GATES if g in gates]


def validate_module(path, rep, expected_id=None):
    where = rel(path)
    rows = read_rows(path)
    texts = [l for _, l, fence in rows if not fence]
    mid = expected_id or os.path.basename(path)[:3]
    code = MODULES.get(mid, (None,))[0]
    if not texts or not re.match(rf"^#\s+{mid}\s+[—–-]\s+\S", texts[0]):
        rep.err(where + ":1", f"primeira linha deve ser '# {mid} — Título'")
    head = "\n".join(texts[:40])
    for field in META_FIELDS:
        if not re.search(rf"^\|\s*{re.escape(field)}\s*\|", head, re.M):
            rep.err(where, f"metadado ausente na tabela inicial: {field}")
    h2 = [(n, HEADING_RE.match(l).group(2)) for n, l, fence in rows
          if not fence and l.startswith("## ")]
    titles = [t for _, t in h2]
    if "Sumário" not in titles:
        rep.err(where, "seção '## Sumário' ausente")
    numbered = [t for t in titles if re.match(r"^\d+\.", t)]
    if numbered != SECTIONS:
        missing = [s for s in SECTIONS if s not in numbered]
        extra = [s for s in numbered if s not in SECTIONS]
        if missing:
            rep.err(where, f"seções ausentes ou com título diferente: {missing}")
        if extra:
            rep.err(where, f"seções numeradas inesperadas: {extra}")
        if not missing and not extra:
            rep.err(where, "seções fora da ordem obrigatória")
    for sub in ("6.1 Secure Build", "6.2 Assess & Harden"):
        if not any(not fence and l.strip() == f"### {sub}" for _, l, fence in rows):
            rep.err(where, f"subseção ausente: ### {sub}")
    reqs = parse_requirements(rows, where, rep)
    for r in reqs:
        check_requirement(r, code, where, rep)
    mand = [r for r in reqs if not r["num"].startswith("C")]
    cond = [r for r in reqs if r["num"].startswith("C")]
    for group, fmt in ((mand, "{:03d}"), (cond, "C{:02d}")):
        expected = [fmt.format(i) for i in range(1, len(group) + 1)]
        if [r["num"] for r in group] != expected:
            rep.warn(where, f"numeração não sequencial: {[r['num'] for r in group]}")
    if len(mand) < 8:
        rep.err(where, f"apenas {len(mand)} requisitos obrigatórios (mínimo 8; esperado 12-30)")
    elif len(mand) < 12:
        rep.warn(where, f"{len(mand)} requisitos obrigatórios (esperado 12-30)")
    if len(cond) < 3:
        rep.warn(where, f"{len(cond)} recomendações condicionais (esperado 4-12)")
    body = "\n".join(texts)
    if "⛔ PARE" not in body:
        rep.warn(where, "nenhum ponto de parada '⛔ PARE' nos procedimentos")
    sec14 = re.search(r"^## 14\. .*?$(.*?)^## 15\.", body, re.M | re.S)
    if sec14 and len(re.findall(r"https?://", sec14.group(1))) < 5:
        rep.warn(where, "seção 14 com menos de 5 URLs oficiais")
    if sec14:
        for line in sec14.group(1).splitlines():
            if not line.startswith("- "):
                continue
            m = re.search(r"registro:\s*(REF-\d{3}|pendente|ausente)", line)
            if not m:
                rep.warn(where, f"referência sem 'registro:': {line[:80]}")
            elif m.group(1) == "pendente":
                rep.err(where, f"referência não vinculada ao registro (pendente): {line[:80]}")
            elif m.group(1) == "ausente":
                rep.warn(where, f"referência ausente do registro central: {line[:80]}")
            elif register_ids() and m.group(1) not in register_ids():
                rep.err(where, f"{m.group(1)} não existe em references/REFERENCIAS.md")
    if not 300 <= len(rows) <= 1400:
        rep.warn(where, f"{len(rows)} linhas (esperado ~450-900)")
    for r in reqs:
        r["module"], r["file"] = mid, os.path.basename(path)
        r["anchor"] = slugify(r["heading"])
    return reqs


# ---------------------------------------------------------------- pacote
def md_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(files):
            if name.endswith(".md"):
                yield os.path.join(base, name)


def check_links(rep):
    cache = {}
    for path in md_files():
        rows = read_rows(path)
        for n, line, fence in rows:
            if fence:
                continue
            for _, target in LINK_RE.findall(INLINE_CODE_RE.sub("", line)):
                if re.match(r"^(https?|mailto):", target):
                    continue
                file_part, _, anchor = target.partition("#")
                dest = os.path.normpath(os.path.join(os.path.dirname(path), file_part)) if file_part else path
                if not os.path.exists(dest):
                    rep.err(f"{rel(path)}:{n}", f"link quebrado: {target}")
                    continue
                if anchor and dest.endswith(".md"):
                    if dest not in cache:
                        cache[dest] = anchors_of(read_rows(dest))
                    if anchor not in cache[dest]:
                        rep.err(f"{rel(path)}:{n}", f"âncora inexistente: {target}")


def check_skill(rep):
    path = os.path.join(ROOT, "SKILL.md")
    if not os.path.exists(path):
        return
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        rep.err("SKILL.md", "frontmatter YAML ausente")
        return
    fm = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
    name, desc = fm.get("name", ""), fm.get("description", "").strip().strip('"')
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        rep.err("SKILL.md", f"name inválido: {name!r}")
    if re.search(r"anthropic|claude", name):
        rep.err("SKILL.md", "name não pode conter palavras reservadas")
    if not desc or len(desc) > 1024 or "<" in desc:
        rep.err("SKILL.md", f"description vazia, com '<' ou acima de 1024 caracteres ({len(desc)})")
    lines = text.count("\n")
    if lines >= 500:
        rep.err("SKILL.md", f"{lines} linhas; o ponto de entrada deve ficar abaixo de 500")


def check_overclaims(rep):
    for path in md_files():
        if "/build/" in path.replace(os.sep, "/") or rel(path) == "tools":
            continue
        for n, line, fence in read_rows(path):
            for m in OVERCLAIM_RE.finditer(line):
                if not NEGATION_RE.search(line):
                    rep.warn(f"{rel(path)}:{n}", f"possível promessa absoluta: '{m.group(0)}' — revisar contexto")


def check_req_refs(defined, rep):
    for path in md_files():
        in_build = "/build/" in path.replace(os.sep, "/")
        if "/build/reviews/" in path.replace(os.sep, "/"):
            continue  # revisões históricas citam IDs da época
        for n, line, fence in read_rows(path):
            for code, num in REQ_REF_RE.findall(line):
                rid = f"{code}-{num}"
                if rid not in defined and os.path.exists(os.path.join(ROOT, "modules", MODULES[CODES[code]][1])):
                    (rep.warn if in_build else rep.err)(f"{rel(path)}:{n}", f"referência a requisito inexistente: {rid}")


def collect(rep, strict_missing=True):
    reqs = []
    for mid, (code, fname) in MODULES.items():
        path = os.path.join(ROOT, "modules", fname)
        if os.path.exists(path):
            reqs += validate_module(path, rep, mid)
        elif strict_missing:
            rep.err("modules/", f"módulo ausente: {fname}")
    ids = Counter(r["id"] for r in reqs)
    for rid, c in ids.items():
        if c > 1:
            rep.err("modules/", f"ID de requisito duplicado: {rid} ({c}x)")
    return reqs


def validate_package(rep):
    for f in ROOT_FILES + [f"core/{c}" for c in CORE] + [f"templates/{t}" for t in TEMPLATES]:
        if not os.path.exists(os.path.join(ROOT, f)):
            rep.err(f, "arquivo obrigatório ausente")
    reqs = collect(rep)
    check_links(rep)
    check_skill(rep)
    check_overclaims(rep)
    check_req_refs({r["id"] for r in reqs}, rep)
    return reqs


# ---------------------------------------------------------------- geração
def cross_refs(r):
    """IDs de requisitos de OUTROS módulos citados nos campos do requisito."""
    ids = {f"{c}-{n}" for v in r["fields"].values() for c, n in REQ_REF_RE.findall(v)}
    return sorted(i for i in ids if not i.startswith(r["code"] + "-"))


def cell(text, limit=None):
    t = (text or "").replace("|", "\\|").replace("\n", " ")
    return t if not limit or len(t) <= limit else t[: limit - 1] + "…"


def generate(reqs):
    by_mod = defaultdict(list)
    for r in reqs:
        by_mod[r["module"]].append(r)
    gen_note = ("> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito "
                "dos módulos. Não edite manualmente: altere o módulo e gere de novo.\n")
    # Matriz de rastreabilidade (Markdown)
    out = io.StringIO()
    out.write("# Matriz de rastreabilidade de requisitos\n\n" + gen_note + "\n")
    out.write("Colunas: requisito → módulo → nível → perfis → gates → método de verificação → evidência → referências → "
              "requisitos de outros módulos citados pelo requisito (rastreabilidade cruzada). "
              "Use junto com [mapeamento-normas.md](mapeamento-normas.md) e os checklists de gate em "
              "[../checklists/](../checklists/README.md).\n\n")
    out.write("## Resumo\n\n| Módulo | Obrigatórios | Condicionais | Total |\n|---|---|---|---|\n")
    tm = tc = 0
    for mid in MODULES:
        rs = by_mod.get(mid, [])
        m = sum(1 for r in rs if not r["num"].startswith("C"))
        tm, tc = tm + m, tc + len(rs) - m
        out.write(f"| [{mid} — {MODULES[mid][0]}](../modules/{MODULES[mid][1]}) | {m} | {len(rs) - m} | {len(rs)} |\n")
    out.write(f"| **Total** | **{tm}** | **{tc}** | **{tm + tc}** |\n\n")
    gate_count = Counter(g for r in reqs for g in r["gates"])
    out.write("| Gate | Nome | Requisitos associados |\n|---|---|---|\n")
    for g in GATES:
        out.write(f"| [{g}](../checklists/gate-{g}.md) | {GATE_NAMES[g]} | {gate_count[g]} |\n")
    for mid in MODULES:
        rs = by_mod.get(mid, [])
        if not rs:
            continue
        out.write(f"\n## {mid} — {MODULES[mid][0]}\n\n")
        out.write("| ID | Título | Nível | Perfis | Gates | Verificação | Evidência | Referências | Cita |\n"
                  "|---|---|---|---|---|---|---|---|---|\n")
        for r in rs:
            f = r["fields"]
            out.write(f"| [{r['id']}](../modules/{r['file']}#{r['anchor']}) | {cell(r['title'])} | "
                      f"{cell(f.get('Nível'))} | {', '.join(r['profiles'])} | {', '.join(r['gates'])} | "
                      f"{cell(f.get('Verificação'))} | {cell(f.get('Evidência'))} | {cell(f.get('Referências'))} | "
                      f"{', '.join(cross_refs(r))} |\n")
    write(os.path.join(ROOT, "matrices", "rastreabilidade.md"), out.getvalue())
    # CSV completo
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["ID", "Modulo", "Titulo", "Nivel", "Perfis", "Gates"] + FIELDS[2:8] + ["Referencias", "Cita", "Arquivo"])
    for r in reqs:
        f = r["fields"]
        w.writerow([r["id"], r["module"], r["title"], f.get("Nível"), " ".join(r["profiles"]), " ".join(r["gates"])]
                   + [f.get(k, "") for k in FIELDS[2:8]] + [f.get("Referências", ""), " ".join(cross_refs(r)),
                                                               f"modules/{r['file']}"])
    write(os.path.join(ROOT, "matrices", "rastreabilidade.csv"), buf.getvalue())
    # Checklists por gate
    for g in GATES:
        out = io.StringIO()
        out.write(f"# Checklist do gate {g} — {GATE_NAMES[g]}\n\n" + gen_note + "\n")
        out.write(f"Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). "
                  "Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` "
                  "([core/evidencias-estados.md](../core/evidencias-estados.md)).\n\n"
                  "Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e "
                  "`Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, "
                  "`PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.\n")
        for mid in MODULES:
            rs = [r for r in by_mod.get(mid, []) if g in r["gates"]]
            if not rs:
                continue
            out.write(f"\n## {mid} — {MODULES[mid][0]}\n\n| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |\n"
                      "|---|---|---|---|---|---|---|\n")
            for r in rs:
                out.write(f"| [{r['id']}](../modules/{r['file']}#{r['anchor']}) | {cell(r['title'])} | "
                          f"{'OBRIG.' if not r['num'].startswith('C') else 'COND.'} | {', '.join(r['profiles'])} |  |  |  |\n")
        write(os.path.join(ROOT, "checklists", f"gate-{g}.md"), out.getvalue())


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


# ---------------------------------------------------------------- autoteste
SAMPLE = """# M03 — Exemplo

| Campo | Valor |
|---|---|
| ID | M03 |

## 4. Requisitos obrigatórios

#### IAM-001 — MFA resistente a phishing
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sempre.
- **Requisito:** Exigir MFA.
  continuação do requisito
- **Verificação:** ACT-1: ler política.
- **Evidência:** Export (E2).
- **PASS:** Todas exigem.
- **FAIL:** Alguma não exige.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-63B-4

## 5. Recomendações condicionais

#### IAM-C01 — Passkeys para clientes
- **Nível:** CONDICIONAL
- **Perfis:** P2
- **Aplicabilidade:** Quando houver clientes finais.
- **Requisito:** Oferecer passkeys.
- **Verificação:** ACT-3 com T12: testar.
- **Evidência:** Registro (E3).
- **PASS:** Oferecido.
- **FAIL:** Não oferecido.
- **Gates:** G5
- **Referências:** W3C WebAuthn
"""


def selftest():
    import tempfile
    assert slugify("1. Objetivo e escopo") == "1-objetivo-e-escopo"
    assert slugify("IAM-001 — MFA resistente") == "iam-001--mfa-resistente"
    assert slugify("6.2 Assess & Harden") == "62-assess--harden"
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as fh:
        fh.write(SAMPLE)
    rep = Report()
    reqs = parse_requirements(read_rows(fh.name), "sample", rep)
    os.unlink(fh.name)
    assert [r["id"] for r in reqs] == ["IAM-001", "IAM-C01"], reqs
    assert reqs[0]["fields"]["Requisito"] == "Exigir MFA. continuação do requisito"
    for r in reqs:
        check_requirement(r, "IAM", "sample", rep)
    assert not rep.errors, rep.errors
    assert reqs[0]["gates"] == ["G1", "G7"] and reqs[1]["profiles"] == ["P2"]
    bad = dict(reqs[0], fields=dict(reqs[0]["fields"], Gates="G9", Verificação="ler"), section=5)
    rep2 = Report()
    check_requirement(bad, "IAM", "sample", rep2)
    assert len(rep2.errors) == 3, rep2.errors  # gate inválido, sem ACT, seção errada
    xr = dict(reqs[0], fields=dict(reqs[0]["fields"], Requisito="Ver DAT-011 e IAM-002; PAM-C01."))
    assert cross_refs(xr) == ["DAT-011", "PAM-C01"], cross_refs(xr)
    assert OVERCLAIM_RE.search("sistema 100% seguro") and NEGATION_RE.search("não prometemos 100% seguro")
    print("selftest OK")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--module", help="valida apenas um módulo (caminho relativo à raiz FORTRESS/)")
    ap.add_argument("--generate", action="store_true", help="regenera matriz de rastreabilidade e checklists de gate")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return 0
    rep = Report()
    if args.module:
        path = os.path.join(ROOT, args.module) if not os.path.isabs(args.module) else args.module
        reqs = validate_module(path, rep, os.path.basename(path)[:3])
        print(f"{rel(path)}: {sum(1 for r in reqs if not r['num'].startswith('C'))} obrigatórios, "
              f"{sum(1 for r in reqs if r['num'].startswith('C'))} condicionais")
    elif args.generate:
        reqs = collect(rep, strict_missing=False)
        if not rep.errors:
            generate(reqs)
            print(f"gerado: matrices/rastreabilidade.md/.csv e checklists/gate-G0..G7.md ({len(reqs)} requisitos)")
    else:
        reqs = validate_package(rep)
        print(f"{len(reqs)} requisitos em {len({r['module'] for r in reqs})} módulos")
    for line in rep.errors + rep.warnings:
        print(line)
    print(f"\nResultado: {len(rep.errors)} erro(s), {len(rep.warnings)} aviso(s)")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
