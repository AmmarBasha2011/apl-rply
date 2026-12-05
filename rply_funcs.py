"""مولّد تلقائياً — مكتبة rply لـ APL.

مكتبة rply للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rply، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RPLY_FUNCS = {
    "ربلي_بارسير_LR_بارسير": "rply.parser.LRParser",
    "ربلي_بارسير_LR_بارسير_بارس": "rply.parser.LRParser.parse",
    "ربلي_بارسيرجينيراتور_LR_تابل": "rply.parsergenerator.LRTable",
    "ربلي_بارسيرجينيراتور_LR_تابل_أضف_لالر_لوكاهيدس": "rply.parsergenerator.LRTable.add_lalr_lookaheads",
    "ربلي_بارسيرجينيراتور_LR_تابل_أضف_لوكاهيدس": "rply.parsergenerator.LRTable.add_lookaheads",
    "ربلي_بارسيرجينيراتور_LR_تابل_جد_نونتيرمينال_ترانسيتيونس": "rply.parsergenerator.LRTable.find_nonterminal_transitions",
    "ربلي_بارسيرجينيراتور_LR_تابل_در_ريلاتيون": "rply.parsergenerator.LRTable.dr_relation",
    "ربلي_بارسيرجينيراتور_LR_تابل_ريدس_ريلاتيون": "rply.parsergenerator.LRTable.reads_relation",
    "ربلي_بارسيرجينيراتور_LR_تابل_فروم_جرامار": "rply.parsergenerator.LRTable.from_grammar",
    "ربلي_بارسيرجينيراتور_LR_تابل_فروم_ذاكرة_مؤقتة": "rply.parsergenerator.LRTable.from_cache",
    "ربلي_بارسيرجينيراتور_LR_تابل_كومبوت_اقرأ_سيتس": "rply.parsergenerator.LRTable.compute_read_sets",
    "ربلي_بارسيرجينيراتور_LR_تابل_كومبوت_فولو_سيتس": "rply.parsergenerator.LRTable.compute_follow_sets",
    "ربلي_بارسيرجينيراتور_LR_تابل_كومبوت_لوكباك_ينكلوديس": "rply.parsergenerator.LRTable.compute_lookback_includes",
    "ربلي_بارسيرجينيراتور_LR_تابل_كومبوت_نولابل_نونتيرمينالس": "rply.parsergenerator.LRTable.compute_nullable_nonterminals",
    "ربلي_بارسيرجينيراتور_LR_تابل_لر_0_جوتو": "rply.parsergenerator.LRTable.lr0_goto",
    "ربلي_بارسيرجينيراتور_LR_تابل_لر_0_عناصر": "rply.parsergenerator.LRTable.lr0_items",
    "ربلي_بارسيرجينيراتور_LR_تابل_لر_0_كلوسور": "rply.parsergenerator.LRTable.lr0_closure",
    "ربلي_بارسيرجينيراتور_بارسير_جينيراتور": "rply.parsergenerator.ParserGenerator",
    "ربلي_بارسيرجينيراتور_بارسير_جينيراتور_برودوكتيون": "rply.parsergenerator.ParserGenerator.production",
    "ربلي_بارسيرجينيراتور_بارسير_جينيراتور_بويلد": "rply.parsergenerator.ParserGenerator.build",
    "ربلي_بارسيرجينيراتور_بارسير_جينيراتور_بيانات_هل_فاليد": "rply.parsergenerator.ParserGenerator.data_is_valid",
    "ربلي_بارسيرجينيراتور_بارسير_جينيراتور_خطأ": "rply.parsergenerator.ParserGenerator.error",
    "ربلي_بارسيرجينيراتور_بارسير_جينيراتور_سيرياليز_تابل": "rply.parsergenerator.ParserGenerator.serialize_table",
    "ربلي_بارسيرجينيراتور_بارسير_جينيراتور_كومبوت_جرامار_هاش": "rply.parsergenerator.ParserGenerator.compute_grammar_hash",
    "ربلي_بارسيرجينيراتور_ترافيرس": "rply.parsergenerator.traverse",
    "ربلي_بارسيرجينيراتور_ديجراف": "rply.parsergenerator.digraph",
    "ربلي_توكين_أساس_بوكس": "rply.token.BaseBox",
    "ربلي_توكين_توكين": "rply.token.Token",
    "ربلي_توكين_توكين_جيتساورسيبوس": "rply.token.Token.getsourcepos",
    "ربلي_توكين_توكين_جيتستر": "rply.token.Token.getstr",
    "ربلي_توكين_توكين_جيتوكينتيب": "rply.token.Token.gettokentype",
    "ربلي_توكين_ساورك_بوسيتيون": "rply.token.SourcePosition",
    "ربلي_جرامار_LR_عنصر": "rply.grammar.LRItem",
    "ربلي_جرامار_LR_عنصر_جيتلينجث": "rply.grammar.LRItem.getlength",
    "ربلي_جرامار_برودوكتيون": "rply.grammar.Production",
    "ربلي_جرامار_برودوكتيون_جيتلينجث": "rply.grammar.Production.getlength",
    "ربلي_جرامار_جرامار": "rply.grammar.Grammar",
    "ربلي_جرامار_جرامار_أضف_برودوكتيون": "rply.grammar.Grammar.add_production",
    "ربلي_جرامار_جرامار_بويلد_لريتيمس": "rply.grammar.Grammar.build_lritems",
    "ربلي_جرامار_جرامار_ضبط_بدء": "rply.grammar.Grammar.set_start",
    "ربلي_جرامار_جرامار_ضبط_بريسيدينك": "rply.grammar.Grammar.set_precedence",
    "ربلي_جرامار_جرامار_كومبوت_أول": "rply.grammar.Grammar.compute_first",
    "ربلي_جرامار_جرامار_كومبوت_فولو": "rply.grammar.Grammar.compute_follow",
    "ربلي_جرامار_جرامار_ونوسيد_برودوكتيونس": "rply.grammar.Grammar.unused_productions",
    "ربلي_جرامار_جرامار_ونوسيد_تيرمينالس": "rply.grammar.Grammar.unused_terminals",
    "ربلي_جرامار_ريغتموست_تيرمينال": "rply.grammar.rightmost_terminal",
    "ربلي_ليكسير_ليكسير": "rply.lexer.Lexer",
    "ربلي_ليكسير_ليكسير_تدفق": "rply.lexer.LexerStream",
    "ربلي_ليكسير_ليكسير_تدفق_التالي": "rply.lexer.LexerStream.next",
    "ربلي_ليكسير_ليكسير_ليكس": "rply.lexer.Lexer.lex",
    "ربلي_ليكسيرجينيراتور_رول": "rply.lexergenerator.Rule",
    "ربلي_ليكسيرجينيراتور_رول_مطابقات": "rply.lexergenerator.Rule.matches",
    "ربلي_ليكسيرجينيراتور_طابق": "rply.lexergenerator.Match",
    "ربلي_ليكسيرجينيراتور_ليكسير_جينيراتور": "rply.lexergenerator.LexerGenerator",
    "ربلي_ليكسيرجينيراتور_ليكسير_جينيراتور_أضف": "rply.lexergenerator.LexerGenerator.add",
    "ربلي_ليكسيرجينيراتور_ليكسير_جينيراتور_بويلد": "rply.lexergenerator.LexerGenerator.build",
    "ربلي_ليكسيرجينيراتور_ليكسير_جينيراتور_يجنور": "rply.lexergenerator.LexerGenerator.ignore",
    "ربلي_ليكسيرجينيراتور_وي_ار_ترانسلاتيد": "rply.lexergenerator.we_are_translated",
    "ربلي_وتيلس_كاونتير": "rply.utils.Counter",
    "ربلي_وتيلس_كاونتير_ينكر": "rply.utils.Counter.incr",
    "ربلي_وتيلس_يتيرفالويس": "rply.utils.itervalues",
    "ربلي_وتيلس_يتيريتيمس": "rply.utils.iteritems",
    "ربلي_وتيلس_يدينتيتي_قاموس": "rply.utils.IdentityDict",
    "ربلي_يرورس_بارسير_جينيراتور_خطأ": "rply.errors.ParserGeneratorError",
    "ربلي_يرورس_بارسير_جينيراتور_وارنينج": "rply.errors.ParserGeneratorWarning",
    "ربلي_يرورس_بارسينج_خطأ": "rply.errors.ParsingError",
    "ربلي_يرورس_بارسينج_خطأ_جيتساورسيبوس": "rply.errors.ParsingError.getsourcepos",
    "ربلي_يرورس_ليكسينج_خطأ": "rply.errors.LexingError",
    "ربلي_يرورس_ليكسينج_خطأ_جيتساورسيبوس": "rply.errors.LexingError.getsourcepos",
}

RPLY_CONSTS = {
    "ربلي_بارسيرجينيراتور_LARGE_VALUE": "rply.parsergenerator.LARGE_VALUE",
    "ربلي_بارسيرجينيراتور_بارسير_جينيراتور_فيرسيون": "rply.parsergenerator.ParserGenerator.VERSION",
}

IMPORT_MODULES = ['rply', 'rply.errors', 'rply.grammar', 'rply.lexer', 'rply.lexergenerator', 'rply.parser', 'rply.parsergenerator', 'rply.token', 'rply.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rply)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RPLY_HELP = [
    "# rply - مكتبة rply للغة APL",
]

_RPLY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rply_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RPLY_CONSTS:
        return RPLY_CONSTS[word]
    if word in RPLY_FUNCS:
        return RPLY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RPLY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RPLY_TOKEN.sub(_rply_replace, text)
