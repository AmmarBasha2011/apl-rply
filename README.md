Last updated: 2026-12-05

# مكتبة rply للغة APL

مكتبة rply للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rply`.

## التثبيت

```
عمار مكتبة تحميل rply
```

أو من داخل مشروعك:

```apl
استورد rply
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rply`، فلازم تكون متسطبة:

```
pip install rply
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 69، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ربلي_بارسير_LR_بارسير` | `rply.parser.LRParser` | دالة |
| `ربلي_بارسير_LR_بارسير_بارس` | `rply.parser.LRParser.parse` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل` | `rply.parsergenerator.LRTable` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_أضف_لالر_لوكاهيدس` | `rply.parsergenerator.LRTable.add_lalr_lookaheads` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_أضف_لوكاهيدس` | `rply.parsergenerator.LRTable.add_lookaheads` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_جد_نونتيرمينال_ترانسيتيونس` | `rply.parsergenerator.LRTable.find_nonterminal_transitions` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_در_ريلاتيون` | `rply.parsergenerator.LRTable.dr_relation` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_ريدس_ريلاتيون` | `rply.parsergenerator.LRTable.reads_relation` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_فروم_جرامار` | `rply.parsergenerator.LRTable.from_grammar` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_فروم_ذاكرة_مؤقتة` | `rply.parsergenerator.LRTable.from_cache` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_كومبوت_اقرأ_سيتس` | `rply.parsergenerator.LRTable.compute_read_sets` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_كومبوت_فولو_سيتس` | `rply.parsergenerator.LRTable.compute_follow_sets` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_كومبوت_لوكباك_ينكلوديس` | `rply.parsergenerator.LRTable.compute_lookback_includes` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_كومبوت_نولابل_نونتيرمينالس` | `rply.parsergenerator.LRTable.compute_nullable_nonterminals` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_لر_0_جوتو` | `rply.parsergenerator.LRTable.lr0_goto` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_لر_0_عناصر` | `rply.parsergenerator.LRTable.lr0_items` | دالة |
| `ربلي_بارسيرجينيراتور_LR_تابل_لر_0_كلوسور` | `rply.parsergenerator.LRTable.lr0_closure` | دالة |
| `ربلي_بارسيرجينيراتور_بارسير_جينيراتور` | `rply.parsergenerator.ParserGenerator` | دالة |
| `ربلي_بارسيرجينيراتور_بارسير_جينيراتور_برودوكتيون` | `rply.parsergenerator.ParserGenerator.production` | دالة |
| `ربلي_بارسيرجينيراتور_بارسير_جينيراتور_بويلد` | `rply.parsergenerator.ParserGenerator.build` | دالة |
| `ربلي_بارسيرجينيراتور_بارسير_جينيراتور_بيانات_هل_فاليد` | `rply.parsergenerator.ParserGenerator.data_is_valid` | دالة |
| `ربلي_بارسيرجينيراتور_بارسير_جينيراتور_خطأ` | `rply.parsergenerator.ParserGenerator.error` | دالة |
| `ربلي_بارسيرجينيراتور_بارسير_جينيراتور_سيرياليز_تابل` | `rply.parsergenerator.ParserGenerator.serialize_table` | دالة |
| `ربلي_بارسيرجينيراتور_بارسير_جينيراتور_كومبوت_جرامار_هاش` | `rply.parsergenerator.ParserGenerator.compute_grammar_hash` | دالة |
| `ربلي_بارسيرجينيراتور_ترافيرس` | `rply.parsergenerator.traverse` | دالة |
| `ربلي_بارسيرجينيراتور_ديجراف` | `rply.parsergenerator.digraph` | دالة |
| `ربلي_توكين_أساس_بوكس` | `rply.token.BaseBox` | دالة |
| `ربلي_توكين_توكين` | `rply.token.Token` | دالة |
| `ربلي_توكين_توكين_جيتساورسيبوس` | `rply.token.Token.getsourcepos` | دالة |
| `ربلي_توكين_توكين_جيتستر` | `rply.token.Token.getstr` | دالة |
| `ربلي_توكين_توكين_جيتوكينتيب` | `rply.token.Token.gettokentype` | دالة |
| `ربلي_توكين_ساورك_بوسيتيون` | `rply.token.SourcePosition` | دالة |
| `ربلي_جرامار_LR_عنصر` | `rply.grammar.LRItem` | دالة |
| `ربلي_جرامار_LR_عنصر_جيتلينجث` | `rply.grammar.LRItem.getlength` | دالة |
| `ربلي_جرامار_برودوكتيون` | `rply.grammar.Production` | دالة |
| `ربلي_جرامار_برودوكتيون_جيتلينجث` | `rply.grammar.Production.getlength` | دالة |
| `ربلي_جرامار_جرامار` | `rply.grammar.Grammar` | دالة |
| `ربلي_جرامار_جرامار_أضف_برودوكتيون` | `rply.grammar.Grammar.add_production` | دالة |
| `ربلي_جرامار_جرامار_بويلد_لريتيمس` | `rply.grammar.Grammar.build_lritems` | دالة |
| `ربلي_جرامار_جرامار_ضبط_بدء` | `rply.grammar.Grammar.set_start` | دالة |
| `ربلي_جرامار_جرامار_ضبط_بريسيدينك` | `rply.grammar.Grammar.set_precedence` | دالة |
| `ربلي_جرامار_جرامار_كومبوت_أول` | `rply.grammar.Grammar.compute_first` | دالة |
| `ربلي_جرامار_جرامار_كومبوت_فولو` | `rply.grammar.Grammar.compute_follow` | دالة |
| `ربلي_جرامار_جرامار_ونوسيد_برودوكتيونس` | `rply.grammar.Grammar.unused_productions` | دالة |
| `ربلي_جرامار_جرامار_ونوسيد_تيرمينالس` | `rply.grammar.Grammar.unused_terminals` | دالة |
| `ربلي_جرامار_ريغتموست_تيرمينال` | `rply.grammar.rightmost_terminal` | دالة |
| `ربلي_ليكسير_ليكسير` | `rply.lexer.Lexer` | دالة |
| `ربلي_ليكسير_ليكسير_تدفق` | `rply.lexer.LexerStream` | دالة |
| `ربلي_ليكسير_ليكسير_تدفق_التالي` | `rply.lexer.LexerStream.next` | دالة |
| `ربلي_ليكسير_ليكسير_ليكس` | `rply.lexer.Lexer.lex` | دالة |
| `ربلي_ليكسيرجينيراتور_رول` | `rply.lexergenerator.Rule` | دالة |
| `ربلي_ليكسيرجينيراتور_رول_مطابقات` | `rply.lexergenerator.Rule.matches` | دالة |
| `ربلي_ليكسيرجينيراتور_طابق` | `rply.lexergenerator.Match` | دالة |
| `ربلي_ليكسيرجينيراتور_ليكسير_جينيراتور` | `rply.lexergenerator.LexerGenerator` | دالة |
| `ربلي_ليكسيرجينيراتور_ليكسير_جينيراتور_أضف` | `rply.lexergenerator.LexerGenerator.add` | دالة |
| `ربلي_ليكسيرجينيراتور_ليكسير_جينيراتور_بويلد` | `rply.lexergenerator.LexerGenerator.build` | دالة |
| `ربلي_ليكسيرجينيراتور_ليكسير_جينيراتور_يجنور` | `rply.lexergenerator.LexerGenerator.ignore` | دالة |
| `ربلي_ليكسيرجينيراتور_وي_ار_ترانسلاتيد` | `rply.lexergenerator.we_are_translated` | دالة |
| `ربلي_وتيلس_كاونتير` | `rply.utils.Counter` | دالة |
| `ربلي_وتيلس_كاونتير_ينكر` | `rply.utils.Counter.incr` | دالة |
| `ربلي_وتيلس_يتيرفالويس` | `rply.utils.itervalues` | دالة |
| `ربلي_وتيلس_يتيريتيمس` | `rply.utils.iteritems` | دالة |
| `ربلي_وتيلس_يدينتيتي_قاموس` | `rply.utils.IdentityDict` | دالة |
| `ربلي_يرورس_بارسير_جينيراتور_خطأ` | `rply.errors.ParserGeneratorError` | دالة |
| `ربلي_يرورس_بارسير_جينيراتور_وارنينج` | `rply.errors.ParserGeneratorWarning` | دالة |
| `ربلي_يرورس_بارسينج_خطأ` | `rply.errors.ParsingError` | دالة |
| `ربلي_يرورس_بارسينج_خطأ_جيتساورسيبوس` | `rply.errors.ParsingError.getsourcepos` | دالة |
| `ربلي_يرورس_ليكسينج_خطأ` | `rply.errors.LexingError` | دالة |
| `ربلي_يرورس_ليكسينج_خطأ_جيتساورسيبوس` | `rply.errors.LexingError.getsourcepos` | دالة |
| `ربلي_بارسيرجينيراتور_LARGE_VALUE` | `rply.parsergenerator.LARGE_VALUE` | ثابت |
| `ربلي_بارسيرجينيراتور_بارسير_جينيراتور_فيرسيون` | `rply.parsergenerator.ParserGenerator.VERSION` | ثابت |
