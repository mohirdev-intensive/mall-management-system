"""Russian translation file without GNU gettext tools (F9).

Django's makemessages / compilemessages need GNU gettext (xgettext, msgfmt), which this Windows laptop does not
have. This script does the same small job with polib (requirements-dev.txt):

    python scripts/i18n.py extract   # add new Uzbek texts from templates and .py files to the .po file
    python scripts/i18n.py compile   # .po -> .mo (the file Django reads at runtime; committed, Render needs it)
    python scripts/i18n.py check     # exit 1 if a text has no Russian, or the .mo is older than the .po

CI also runs Django's real makemessages (with gettext installed) before `check`, so a text this script's
extractor missed still fails the build.
"""
import ast
import io
import re
import sys
import tokenize
from pathlib import Path

import polib

ROOT = Path(__file__).resolve().parent.parent
PO = ROOT / "locale" / "ru" / "LC_MESSAGES" / "django.po"
MO = PO.with_suffix(".mo")
SOURCES = ["templates", "stores", "promos", "bot", "goodbuy"]
SKIP = {"migrations", "fixtures", "tests", "__pycache__"}
CALLS = {"_", "gettext", "gettext_lazy", "gettext_noop", "ngettext", "ngettext_lazy", "pgettext"}
HEADER = {
    "Project-Id-Version": "GoodBuy",
    "Language": "ru",
    "MIME-Version": "1.0",
    "Content-Type": "text/plain; charset=UTF-8",
    "Content-Transfer-Encoding": "8bit",
    "Plural-Forms": "nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) "
                    "? 1 : 2);",
}


def _files(suffix):
    for folder in SOURCES:
        for path in sorted((ROOT / folder).rglob(f"*{suffix}")):
            if not SKIP.intersection(path.relative_to(ROOT).parts):
                yield path


def _from_python(path):
    """(msgid, msgid_plural) of every gettext call with literal strings."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "id", getattr(node.func, "attr", None)) in CALLS:
            args = [a.value for a in node.args if isinstance(a, ast.Constant) and isinstance(a.value, str)]
            if args:
                yield args[0], (args[1] if "ngettext" in getattr(node.func, "id", "") and len(args) > 1 else "")


def _from_template(path):
    """Django turns {% translate %} / {% blocktranslate %} into gettext(u'...') calls (the same step
    makemessages uses); read the string literals that follow each call."""
    from django.utils.translation.template import templatize

    code = templatize(path.read_text(encoding="utf-8"))
    for match in re.finditer(r"\b(n?gettext|pgettext)\(", code):
        tokens = tokenize.generate_tokens(io.StringIO(code[match.end():]).readline)
        strings = []
        for tok in tokens:
            if tok.type == tokenize.STRING:
                strings.append(ast.literal_eval(tok.string))
            elif tok.type == tokenize.OP and tok.string == ")":
                break
        if strings:
            yield strings[0], (strings[1] if match.group(1) == "ngettext" and len(strings) > 1 else "")


def extract():
    import django
    from django.conf import settings

    settings.configure(USE_I18N=True)
    django.setup()
    found = {}
    for path in _files(".py"):
        for msgid, plural in _from_python(path):
            found.setdefault(msgid, plural)
    for path in _files(".html"):
        for msgid, plural in _from_template(path):
            found.setdefault(msgid, plural)

    po = polib.pofile(str(PO)) if PO.exists() else polib.POFile()
    po.metadata = {**HEADER, **{k: v for k, v in po.metadata.items() if k not in HEADER}}
    known = {e.msgid: e for e in po}
    added = 0
    for msgid, plural in found.items():
        if msgid not in known:
            entry = polib.POEntry(msgid=msgid, msgid_plural=plural, msgstr="" if not plural else None)
            if plural:
                entry.msgstr_plural = {0: "", 1: "", 2: ""}
            po.append(entry)
            added += 1
    for entry in po:
        entry.obsolete = entry.msgid not in found
    PO.parent.mkdir(parents=True, exist_ok=True)
    po.save(str(PO))
    print(f"{PO.relative_to(ROOT)}: {len(found)} texts, {added} new, {len(untranslated(po))} without Russian")


def untranslated(po):
    return [e for e in po if not e.obsolete and ("fuzzy" in e.flags or not e.translated())]


def compile_():
    po = polib.pofile(str(PO))
    po.save_as_mofile(str(MO))
    print(f"{MO.relative_to(ROOT)}: {len(po.translated_entries())} translations")


def check():
    po = polib.pofile(str(PO))
    problems = [f"no Russian: {e.msgid!r}" for e in untranslated(po)]
    if not MO.exists():
        problems.append(f"{MO.name} is missing: run python scripts/i18n.py compile")
    else:
        mo = {(e.msgid, e.msgid_plural): (e.msgstr, e.msgstr_plural) for e in polib.mofile(str(MO))}
        for e in po.translated_entries():
            if mo.get((e.msgid, e.msgid_plural)) != (e.msgstr, e.msgstr_plural):
                problems.append(f".mo is older than .po for {e.msgid!r}: run python scripts/i18n.py compile")
    for line in problems:
        print(line)
    print("i18n check:", "FAILED" if problems else "OK")
    return 1 if problems else 0


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "extract":
        extract()
    elif command == "compile":
        compile_()
    elif command == "check":
        sys.exit(check())
    else:
        sys.exit(__doc__)
