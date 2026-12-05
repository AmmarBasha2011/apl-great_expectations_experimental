"""مولّد تلقائياً — مكتبة great_expectations_experimental لـ APL.

مكتبة great_expectations_experimental للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية great_expectations_experimental، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GREAT_EXPECTATIONS_EXPERIMENTAL_FUNCS = {
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_فوريجن_مفاتيح_ين_كولومن_ا_إلى_يكسيست_ين_كولومن_ب_فوريجن_مفاتيح_ين_كولومن_A_يكسيست_ين_كولومن_B": "great_expectations_experimental.expectations.expect_foreign_keys_in_column_a_to_exist_in_column_b.ForeignKeysInColumnAExistInColumnB",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_فوريجن_مفاتيح_ين_كولومن_ا_إلى_يكسيست_ين_كولومن_ب_يكسبيكت_فوريجن_مفاتيح_ين_كولومن_A_إلى_يكسيست_ين_كولومن_B": "great_expectations_experimental.expectations.expect_foreign_keys_in_column_a_to_exist_in_column_b.ExpectForeignKeysInColumnAToExistInColumnB",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_قيمة_عند_فهرس_كولومن_قيم_يملك_قيمة_فهرس": "great_expectations_experimental.expectations.expect_value_at_index.ColumnValuesHasValueIndex",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_قيمة_عند_فهرس_يكسبيكت_قيمة_عند_فهرس": "great_expectations_experimental.expectations.expect_value_at_index.ExpectValueAtIndex",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_بي_الفابيتيكال_كولومن_قيم_ار_الفابيتيكال": "great_expectations_experimental.expectations.expect_column_values_to_be_alphabetical.ColumnValuesAreAlphabetical",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_بي_الفابيتيكال_يكسبيكت_كولومن_قيم_إلى_بي_الفابيتيكال": "great_expectations_experimental.expectations.expect_column_values_to_be_alphabetical.ExpectColumnValuesToBeAlphabetical",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_تشانج_بيتوين_كولومن_قيم_إلى_تشانج_بيتوين": "great_expectations_experimental.expectations.expect_column_values_to_change_between.ColumnValuesToChangeBetween",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_تشانج_بيتوين_يكسبيكت_كولومن_قيم_إلى_تشانج_بيتوين": "great_expectations_experimental.expectations.expect_column_values_to_change_between.ExpectColumnValuesToChangeBetween",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_فولو_رول_كولومن_رول_فولويرس": "great_expectations_experimental.expectations.expect_column_values_to_follow_rule.ColumnRuleFollowers",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_فولو_رول_يكسبيكت_كولومن_قيم_إلى_فولو_رول": "great_expectations_experimental.expectations.expect_column_values_to_follow_rule.ExpectColumnValuesToFollowRule",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_نوت_بي_اوتليرس_كولومن_قيم_نوت_اوتليرس": "great_expectations_experimental.expectations.expect_column_values_to_not_be_outliers.ColumnValuesNotOutliers",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_نوت_بي_اوتليرس_يكسبيكت_كولومن_قيم_إلى_نوت_بي_اوتليرس": "great_expectations_experimental.expectations.expect_column_values_to_not_be_outliers.ExpectColumnValuesToNotBeOutliers",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_نوت_يحتوي_تشاراكتير_كولومن_قيم_إلى_نوت_يحتوي_تشاراكتير": "great_expectations_experimental.expectations.expect_column_values_to_not_contain_character.ColumnValuesToNotContainCharacter",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_إلى_نوت_يحتوي_تشاراكتير_يكسبيكت_كولومن_قيم_إلى_نوت_يحتوي_تشاراكتير": "great_expectations_experimental.expectations.expect_column_values_to_not_contain_character.ExpectColumnValuesToNotContainCharacter",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_رقم_من_ديسيمال_بلاسيس_إلى_يكوال_كولومن_قيم_ديسيمال_بلاسيس_يكوالس": "great_expectations_experimental.expectations.expect_column_values_number_of_decimal_places_to_equal.ColumnValuesDecimalPlacesEquals",
    "جريت_يكسبيكتاتيونس_يكسبيريمينتال_يكسبيكتاتيونس_يكسبيكت_كولومن_قيم_رقم_من_ديسيمال_بلاسيس_إلى_يكوال_يكسبيكت_كولومن_قيم_رقم_من_ديسيمال_بلاسيس_إلى_يكوال": "great_expectations_experimental.expectations.expect_column_values_number_of_decimal_places_to_equal.ExpectColumnValuesNumberOfDecimalPlacesToEqual",
}

GREAT_EXPECTATIONS_EXPERIMENTAL_CONSTS = {
}

IMPORT_MODULES = ['great_expectations_experimental', 'great_expectations_experimental.expectations.expect_column_values_number_of_decimal_places_to_equal', 'great_expectations_experimental.expectations.expect_column_values_to_be_alphabetical', 'great_expectations_experimental.expectations.expect_column_values_to_change_between', 'great_expectations_experimental.expectations.expect_column_values_to_follow_rule', 'great_expectations_experimental.expectations.expect_column_values_to_not_be_outliers', 'great_expectations_experimental.expectations.expect_column_values_to_not_contain_character', 'great_expectations_experimental.expectations.expect_foreign_keys_in_column_a_to_exist_in_column_b', 'great_expectations_experimental.expectations.expect_value_at_index']
IMPORT_CHECK = r"(?<![\w.])(?:great_expectations_experimental)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GREAT_EXPECTATIONS_EXPERIMENTAL_HELP = [
    "# great_expectations_experimental - مكتبة great_expectations_experimental للغة APL",
]

_GREAT_EXPECTATIONS_EXPERIMENTAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _great_expectations_experimental_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GREAT_EXPECTATIONS_EXPERIMENTAL_CONSTS:
        return GREAT_EXPECTATIONS_EXPERIMENTAL_CONSTS[word]
    if word in GREAT_EXPECTATIONS_EXPERIMENTAL_FUNCS:
        return GREAT_EXPECTATIONS_EXPERIMENTAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GREAT_EXPECTATIONS_EXPERIMENTAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GREAT_EXPECTATIONS_EXPERIMENTAL_TOKEN.sub(_great_expectations_experimental_replace, text)
