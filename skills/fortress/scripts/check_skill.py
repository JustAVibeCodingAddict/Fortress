#!/usr/bin/env python3
"""Confere a skill: frontmatter, orçamento de linhas, links e promessas absolutas.

Uso: python3 -I scripts/check_skill.py [--selftest]
Só biblioteca padrão. O orçamento de linhas existe para a skill não inchar de novo.
"""
import os
import re
import sys
import tempfile

SKILL_MAX = 250        # linhas do SKILL.md
REF_MAX = 150          # linhas de cada arquivo em references/
TOTAL_MAX = 1800       # linhas somadas de todos os .md
DESC_HARD, DESC_SOFT = 1024, 200   # 200: limite citado para upload no app do Claude (não confirmado)
OVERCLAIM = re.compile(r"100\s*%\s*segur|à prova de|invulner|totalmente segur|garant\w* (a )?seguran", re.I)
LINK = re.compile(r"\]\(([^)\s]+)\)")


def check(root):
    errors, warnings = [], []
    skill = os.path.join(root, "SKILL.md")
    if not os.path.exists(skill):
        return ["SKILL.md ausente"], warnings
    text = open(skill, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append("SKILL.md: frontmatter ausente")
    else:
        fm = dict(re.findall(r'^(\w[\w-]*):\s*"?(.*?)"?\s*$', m.group(1), re.M))
        name, desc = fm.get("name", ""), fm.get("description", "")
        if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
            errors.append(f"name inválido: {name!r}")
        if name != os.path.basename(os.path.abspath(root)):
            errors.append(f"name {name!r} difere do nome da pasta")
        if not desc or len(desc) > DESC_HARD:
            errors.append(f"description vazia ou acima de {DESC_HARD} caracteres ({len(desc)})")
        elif len(desc) > DESC_SOFT:
            warnings.append(f"description com {len(desc)} caracteres (> {DESC_SOFT})")
    total = 0
    for base, _, files in os.walk(root):
        for f in sorted(files):
            if not f.endswith(".md"):
                continue
            path = os.path.join(base, f)
            rel = os.path.relpath(path, root)
            lines = open(path, encoding="utf-8").read().splitlines()
            total += len(lines)
            limit = SKILL_MAX if rel == "SKILL.md" else REF_MAX
            if len(lines) > limit:
                errors.append(f"{rel}: {len(lines)} linhas (limite {limit})")
            fence = False
            for n, line in enumerate(lines, 1):
                if line.startswith("```"):
                    fence = not fence
                if fence:
                    continue
                for target in LINK.findall(line):
                    if re.match(r"^(https?|mailto):|^#", target):
                        continue
                    dest = os.path.normpath(os.path.join(base, target.split("#")[0]))
                    if not os.path.exists(dest):
                        errors.append(f"{rel}:{n}: link quebrado {target}")
                if OVERCLAIM.search(line) and "nunca" not in line.lower():
                    errors.append(f"{rel}:{n}: promessa absoluta")
    if total > TOTAL_MAX:
        errors.append(f"total de {total} linhas (limite {TOTAL_MAX})")
    return errors, warnings


def selftest():
    with tempfile.TemporaryDirectory() as tmp:
        root = os.path.join(tmp, "demo")
        os.makedirs(os.path.join(root, "references"))
        with open(os.path.join(root, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write('---\nname: demo\ndescription: "x"\n---\nVer [a](references/a.md) e [b](references/falta.md).\n')
        with open(os.path.join(root, "references", "a.md"), "w", encoding="utf-8") as f:
            f.write("Deixa o app 100% seguro.\nNunca diga que é 100% seguro.\n" + "linha\n" * (REF_MAX + 1))
        errors, _ = check(root)
        joined = "\n".join(errors)
        assert "link quebrado references/falta.md" in joined, joined
        assert "a.md:1: promessa absoluta" in joined and "a.md:2:" not in joined, joined
        assert f"(limite {REF_MAX})" in joined, joined
        assert not any("name" in e for e in errors), joined
    print("selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
        sys.exit(0)
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    errors, warnings = check(root)
    for w in warnings:
        print("aviso:", w)
    for e in errors:
        print("erro:", e)
    print(f"{len(errors)} erro(s), {len(warnings)} aviso(s)")
    sys.exit(1 if errors else 0)
