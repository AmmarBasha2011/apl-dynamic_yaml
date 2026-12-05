"""مولّد تلقائياً — مكتبة dynamic_yaml لـ APL.

مكتبة dynamic_yaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dynamic_yaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DYNAMIC_YAML_FUNCS = {
    "ديناميك_يامل_أضف_ورابيرس": "dynamic_yaml.add_wrappers",
    "ديناميك_يامل_حمّل": "dynamic_yaml.load",
    "ديناميك_يامل_ديناميك_يامل_لودير": "dynamic_yaml.DynamicYamlLoader",
    "ديناميك_يامل_فرّغ": "dynamic_yaml.dump",
    "ديناميك_يامل_يامل_ورابيرس_ديناميك_يامل_وبجيكت": "dynamic_yaml.yaml_wrappers.DynamicYamlObject",
    "ديناميك_يامل_يامل_ورابيرس_يامل_قائمة": "dynamic_yaml.yaml_wrappers.YamlList",
    "ديناميك_يامل_يامل_ورابيرس_يامل_قائمة_أدرج": "dynamic_yaml.yaml_wrappers.YamlList.insert",
    "ديناميك_يامل_يامل_ورابيرس_يامل_قاموس": "dynamic_yaml.yaml_wrappers.YamlDict",
}

DYNAMIC_YAML_CONSTS = {
    "ديناميك_يامل_يامل_ورابيرس_يامل_قائمة_ROOT_NAME": "dynamic_yaml.yaml_wrappers.YamlList.ROOT_NAME",
}

IMPORT_MODULES = ['dynamic_yaml', 'dynamic_yaml.yaml_wrappers']
IMPORT_CHECK = r"(?<![\w.])(?:dynamic_yaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DYNAMIC_YAML_HELP = [
    "# dynamic_yaml - مكتبة dynamic_yaml للغة APL",
]

_DYNAMIC_YAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dynamic_yaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DYNAMIC_YAML_CONSTS:
        return DYNAMIC_YAML_CONSTS[word]
    if word in DYNAMIC_YAML_FUNCS:
        return DYNAMIC_YAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DYNAMIC_YAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DYNAMIC_YAML_TOKEN.sub(_dynamic_yaml_replace, text)
