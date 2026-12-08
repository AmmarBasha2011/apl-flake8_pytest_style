"""مولّد تلقائياً — مكتبة flake8_pytest_style لـ APL.

مكتبة flake8_pytest_style للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_pytest_style، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_PYTEST_STYLE_FUNCS = {
    "فلاك_8_بيتيست_ستيل_إعداد_إعداد": "flake8_pytest_style.config.Config",
    "فلاك_8_بيتيست_ستيل_إعداد_باراميتريز_قيم_رو_نوع": "flake8_pytest_style.config.ParametrizeValuesRowType",
    "فلاك_8_بيتيست_ستيل_إعداد_باراميتريز_قيم_نوع": "flake8_pytest_style.config.ParametrizeValuesType",
    "فلاك_8_بيتيست_ستيل_إعداد_باراميتريز_ناميس_نوع": "flake8_pytest_style.config.ParametrizeNamesType",
    "فلاك_8_بيتيست_ستيل_إعداد_ينوم_تشويسيس": "flake8_pytest_style.config.enum_choices",
    "فلاك_8_بيتيست_ستيل_بلوجين_بيتيست_ستيل_بلوجين": "flake8_pytest_style.plugin.PytestStylePlugin",
    "فلاك_8_بيتيست_ستيل_بلوجين_بيتيست_ستيل_بلوجين_أضف_خيارات": "flake8_pytest_style.plugin.PytestStylePlugin.add_options",
    "فلاك_8_بيتيست_ستيل_بلوجين_بيتيست_ستيل_بلوجين_بارس_خيارات_إلى_إعداد": "flake8_pytest_style.plugin.PytestStylePlugin.parse_options_to_config",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_اسيرتيون_اسيرتيون_فيسيتور": "flake8_pytest_style.visitors.assertion.AssertionVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_اسيرتيون_اسيرتيون_فيسيتور_فيسيت_اسيرت": "flake8_pytest_style.visitors.assertion.AssertionVisitor.visit_Assert",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_اسيرتيون_ونيتيست_اسيرتيون_فيسيتور": "flake8_pytest_style.visitors.assertion.UnittestAssertionVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_اسيرتيون_ونيتيست_اسيرتيون_فيسيتور_فيسيت_استدعاء": "flake8_pytest_style.visitors.assertion.UnittestAssertionVisitor.visit_Call",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_باتش_باتش_فيسيتور": "flake8_pytest_style.visitors.patch.PatchVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_باتش_باتش_فيسيتور_فيسيت_استدعاء": "flake8_pytest_style.visitors.patch.PatchVisitor.visit_Call",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_باراميتريز_باراميتريز_فيسيتور": "flake8_pytest_style.visitors.parametrize.ParametrizeVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_باراميتريز_باراميتريز_فيسيتور_فيسيت_استدعاء": "flake8_pytest_style.visitors.parametrize.ParametrizeVisitor.visit_Call",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ت_فونكتيونس_T_فونكتيونس_فيسيتور": "flake8_pytest_style.visitors.t_functions.TFunctionsVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ت_فونكتيونس_T_فونكتيونس_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "flake8_pytest_style.visitors.t_functions.TFunctionsVisitor.visit_AsyncFunctionDef",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ت_فونكتيونس_T_فونكتيونس_فيسيتور_فيسيت_فونكتيون_ديف": "flake8_pytest_style.visitors.t_functions.TFunctionsVisitor.visit_FunctionDef",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_تري_يكسيبت_تري_يكسيبت_فيسيتور": "flake8_pytest_style.visitors.try_except.TryExceptVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_تري_يكسيبت_تري_يكسيبت_فيسيتور_فيسيت_اسم": "flake8_pytest_style.visitors.try_except.TryExceptVisitor.visit_Name",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_تري_يكسيبت_تري_يكسيبت_فيسيتور_فيسيت_اسيرت": "flake8_pytest_style.visitors.try_except.TryExceptVisitor.visit_Assert",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_تري_يكسيبت_تري_يكسيبت_فيسيتور_فيسيت_يكسيبت_هاندلير": "flake8_pytest_style.visitors.try_except.TryExceptVisitor.visit_ExceptHandler",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ريسيس_ريسيس_فيسيتور": "flake8_pytest_style.visitors.raises.RaisesVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ريسيس_ريسيس_فيسيتور_فيسيت_استدعاء": "flake8_pytest_style.visitors.raises.RaisesVisitor.visit_Call",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ريسيس_ريسيس_فيسيتور_فيسيت_ويث": "flake8_pytest_style.visitors.raises.RaisesVisitor.visit_With",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_فيكستوريس_فيكستوريس_فيسيتور": "flake8_pytest_style.visitors.fixtures.FixturesVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_فيكستوريس_فيكستوريس_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "flake8_pytest_style.visitors.fixtures.FixturesVisitor.visit_AsyncFunctionDef",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_فيكستوريس_فيكستوريس_فيسيتور_فيسيت_فونكتيون_ديف": "flake8_pytest_style.visitors.fixtures.FixturesVisitor.visit_FunctionDef",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_فيل_فيل_فيسيتور": "flake8_pytest_style.visitors.fail.FailVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_فيل_فيل_فيسيتور_فيسيت_استدعاء": "flake8_pytest_style.visitors.fail.FailVisitor.visit_Call",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_فيل_فيل_فيسيتور_فيسيت_اسيرت": "flake8_pytest_style.visitors.fail.FailVisitor.visit_Assert",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ماركس_ماركس_فيسيتور": "flake8_pytest_style.visitors.marks.MarksVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ماركس_ماركس_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "flake8_pytest_style.visitors.marks.MarksVisitor.visit_AsyncFunctionDef",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ماركس_ماركس_فيسيتور_فيسيت_فونكتيون_ديف": "flake8_pytest_style.visitors.marks.MarksVisitor.visit_FunctionDef",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_ماركس_ماركس_فيسيتور_فيسيت_كلاس_ديف": "flake8_pytest_style.visitors.marks.MarksVisitor.visit_ClassDef",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_وارنس_وارنس_فيسيتور": "flake8_pytest_style.visitors.warns.WarnsVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_وارنس_وارنس_فيسيتور_فيسيت_استدعاء": "flake8_pytest_style.visitors.warns.WarnsVisitor.visit_Call",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_وارنس_وارنس_فيسيتور_فيسيت_ويث": "flake8_pytest_style.visitors.warns.WarnsVisitor.visit_With",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_يمبورتس_يمبورتس_فيسيتور": "flake8_pytest_style.visitors.imports.ImportsVisitor",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_يمبورتس_يمبورتس_فيسيتور_فيسيت_يمبورت": "flake8_pytest_style.visitors.imports.ImportsVisitor.visit_Import",
    "فلاك_8_بيتيست_ستيل_فيسيتورس_يمبورتس_يمبورتس_فيسيتور_فيسيت_يمبورت_فروم": "flake8_pytest_style.visitors.imports.ImportsVisitor.visit_ImportFrom",
    "فلاك_8_بيتيست_ستيل_وتيلس_باراميتريز_ارجس": "flake8_pytest_style.utils.ParametrizeArgs",
    "فلاك_8_بيتيست_ستيل_وتيلس_جلب_سيمبل_استدعاء_ارجس": "flake8_pytest_style.utils.get_simple_call_args",
    "فلاك_8_بيتيست_ستيل_وتيلس_جلب_فيكستور_مزخرف": "flake8_pytest_style.utils.get_fixture_decorator",
    "فلاك_8_بيتيست_ستيل_وتيلس_جلب_كل_ارجومينت_ناميس": "flake8_pytest_style.utils.get_all_argument_names",
    "فلاك_8_بيتيست_ستيل_وتيلس_جلب_كوالنام": "flake8_pytest_style.utils.get_qualname",
    "فلاك_8_بيتيست_ستيل_وتيلس_جلب_مارك_اسم": "flake8_pytest_style.utils.get_mark_name",
    "فلاك_8_بيتيست_ستيل_وتيلس_جلب_مارك_ديكوراتورس": "flake8_pytest_style.utils.get_mark_decorators",
    "فلاك_8_بيتيست_ستيل_وتيلس_سيمبل_استدعاء_ارجس": "flake8_pytest_style.utils.SimpleCallArgs",
    "فلاك_8_بيتيست_ستيل_وتيلس_سيمبل_استدعاء_ارجس_جلب_ارجومينت": "flake8_pytest_style.utils.SimpleCallArgs.get_argument",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_باراميتريز_استدعاء": "flake8_pytest_style.utils.is_parametrize_call",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_بيتيست_يلد_فيكستور": "flake8_pytest_style.utils.is_pytest_yield_fixture",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_تيست_فونكتيون": "flake8_pytest_style.utils.is_test_function",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_ريسيس_استدعاء": "flake8_pytest_style.utils.is_raises_call",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_ريسيس_ويث": "flake8_pytest_style.utils.is_raises_with",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_فالسي_كونستانت": "flake8_pytest_style.utils.is_falsy_constant",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_فيل_استدعاء": "flake8_pytest_style.utils.is_fail_call",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_لاشيء": "flake8_pytest_style.utils.is_none",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_مجرد_ميثود": "flake8_pytest_style.utils.is_abstract_method",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_نونتريفيال_ويث_ستاتيمينت": "flake8_pytest_style.utils.is_nontrivial_with_statement",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_وارنس_استدعاء": "flake8_pytest_style.utils.is_warns_call",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_وارنس_ويث": "flake8_pytest_style.utils.is_warns_with",
    "فلاك_8_بيتيست_ستيل_وتيلس_هل_يمبتي_نص": "flake8_pytest_style.utils.is_empty_string",
    "فلاك_8_بيتيست_ستيل_وتيلس_والك_ويثاوت_نيستيد_فونكتيونس": "flake8_pytest_style.utils.walk_without_nested_functions",
    "فلاك_8_بيتيست_ستيل_وتيلس_يكستراكت_باراميتريز_استدعاء_ارجس": "flake8_pytest_style.utils.extract_parametrize_call_args",
    "فلاك_8_بيتيست_ستيل_يرورس_T_فونكتيون_ارجومينت_ويث_افتراضي": "flake8_pytest_style.errors.TFunctionArgumentWithDefault",
    "فلاك_8_بيتيست_ستيل_يرورس_اسيرت_دائماً_خطأ": "flake8_pytest_style.errors.AssertAlwaysFalse",
    "فلاك_8_بيتيست_ستيل_يرورس_اسيرت_ين_يكسيبت": "flake8_pytest_style.errors.AssertInExcept",
    "فلاك_8_بيتيست_ستيل_يرورس_باتش_ويث_لامبدا": "flake8_pytest_style.errors.PatchWithLambda",
    "فلاك_8_بيتيست_ستيل_يرورس_باراميتريز_قيم_ورونج_نوع": "flake8_pytest_style.errors.ParametrizeValuesWrongType",
    "فلاك_8_بيتيست_ستيل_يرورس_باراميتريز_ناميس_ورونج_نوع": "flake8_pytest_style.errors.ParametrizeNamesWrongType",
    "فلاك_8_بيتيست_ستيل_يرورس_دوبليكات_باراميتريز_تيست_كاسيس": "flake8_pytest_style.errors.DuplicateParametrizeTestCases",
    "فلاك_8_بيتيست_ستيل_يرورس_ديبريكاتيد_يلد_فيكستور": "flake8_pytest_style.errors.DeprecatedYieldFixture",
    "فلاك_8_بيتيست_ستيل_يرورس_ريسيس_تو_برود": "flake8_pytest_style.errors.RaisesTooBroad",
    "فلاك_8_بيتيست_ستيل_يرورس_ريسيس_ويث_مولتيبل_ستاتيمينتس": "flake8_pytest_style.errors.RaisesWithMultipleStatements",
    "فلاك_8_بيتيست_ستيل_يرورس_ريسيس_ويثاوت_استثناء": "flake8_pytest_style.errors.RaisesWithoutException",
    "فلاك_8_بيتيست_ستيل_يرورس_فيكستور_بارام_ويثاوت_قيمة": "flake8_pytest_style.errors.FixtureParamWithoutValue",
    "فلاك_8_بيتيست_ستيل_يرورس_فيكستور_بوسيتيونال_ارجس": "flake8_pytest_style.errors.FixturePositionalArgs",
    "فلاك_8_بيتيست_ستيل_يرورس_فيكستور_فيناليزير_رد_نداء": "flake8_pytest_style.errors.FixtureFinalizerCallback",
    "فلاك_8_بيتيست_ستيل_يرورس_فيل_ويثاوت_ميساج": "flake8_pytest_style.errors.FailWithoutMessage",
    "فلاك_8_بيتيست_ستيل_يرورس_كومبوسيت_اسيرتيون": "flake8_pytest_style.errors.CompositeAssertion",
    "فلاك_8_بيتيست_ستيل_يرورس_ميسينج_فيكستور_اسم_ونديرسكور": "flake8_pytest_style.errors.MissingFixtureNameUnderscore",
    "فلاك_8_بيتيست_ستيل_يرورس_وارنس_تو_برود": "flake8_pytest_style.errors.WarnsTooBroad",
    "فلاك_8_بيتيست_ستيل_يرورس_وارنس_ويث_مولتيبل_ستاتيمينتس": "flake8_pytest_style.errors.WarnsWithMultipleStatements",
    "فلاك_8_بيتيست_ستيل_يرورس_وارنس_ويثاوت_استثناء": "flake8_pytest_style.errors.WarnsWithoutException",
    "فلاك_8_بيتيست_ستيل_يرورس_وس_فيكستوريس_ويثاوت_باراميتيرس": "flake8_pytest_style.errors.UseFixturesWithoutParameters",
    "فلاك_8_بيتيست_ستيل_يرورس_وسيليس_يلد_فيكستور": "flake8_pytest_style.errors.UselessYieldFixture",
    "فلاك_8_بيتيست_ستيل_يرورس_ونيتيست_اسيرتيون": "flake8_pytest_style.errors.UnittestAssertion",
    "فلاك_8_بيتيست_ستيل_يرورس_ونيتيست_ريسيس_اسيرتيون": "flake8_pytest_style.errors.UnittestRaisesAssertion",
    "فلاك_8_بيتيست_ستيل_يرورس_ونيسيساري_اسينسيو_مارك_عند_فيكستور": "flake8_pytest_style.errors.UnnecessaryAsyncioMarkOnFixture",
    "فلاك_8_بيتيست_ستيل_يرورس_يرونياوس_وس_فيكستوريس_عند_فيكستور": "flake8_pytest_style.errors.ErroneousUseFixturesOnFixture",
    "فلاك_8_بيتيست_ستيل_يرورس_يكسترانياوس_سكوب_فونكتيون": "flake8_pytest_style.errors.ExtraneousScopeFunction",
    "فلاك_8_بيتيست_ستيل_يرورس_ينكوريكت_بيتيست_يمبورت": "flake8_pytest_style.errors.IncorrectPytestImport",
    "فلاك_8_بيتيست_ستيل_يرورس_ينكوريكت_فيكستور_اسم_ونديرسكور": "flake8_pytest_style.errors.IncorrectFixtureNameUnderscore",
    "فلاك_8_بيتيست_ستيل_يرورس_ينكوريكت_فيكستور_بارينثيسيس_ستيل": "flake8_pytest_style.errors.IncorrectFixtureParenthesesStyle",
    "فلاك_8_بيتيست_ستيل_يرورس_ينكوريكت_مارك_بارينثيسيس_ستيل": "flake8_pytest_style.errors.IncorrectMarkParenthesesStyle",
}

FLAKE8_PYTEST_STYLE_CONSTS = {
}

IMPORT_MODULES = ['flake8_pytest_style', 'flake8_pytest_style.config', 'flake8_pytest_style.errors', 'flake8_pytest_style.plugin', 'flake8_pytest_style.utils', 'flake8_pytest_style.visitors.assertion', 'flake8_pytest_style.visitors.fail', 'flake8_pytest_style.visitors.fixtures', 'flake8_pytest_style.visitors.imports', 'flake8_pytest_style.visitors.marks', 'flake8_pytest_style.visitors.parametrize', 'flake8_pytest_style.visitors.patch', 'flake8_pytest_style.visitors.raises', 'flake8_pytest_style.visitors.t_functions', 'flake8_pytest_style.visitors.try_except', 'flake8_pytest_style.visitors.warns']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_pytest_style)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_PYTEST_STYLE_HELP = [
    "# flake8_pytest_style - مكتبة flake8_pytest_style للغة APL",
]

_FLAKE8_PYTEST_STYLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_pytest_style_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_PYTEST_STYLE_CONSTS:
        return FLAKE8_PYTEST_STYLE_CONSTS[word]
    if word in FLAKE8_PYTEST_STYLE_FUNCS:
        return FLAKE8_PYTEST_STYLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_PYTEST_STYLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_PYTEST_STYLE_TOKEN.sub(_flake8_pytest_style_replace, text)
