# -*- coding: utf-8 -*-
"""منطق اصلی پردازش متن YeReplacer — بدون هیچ وابستگی به Qt یا UI."""

import re
from typing import Tuple

APP_NAME = "YeReplacer"
APP_VERSION = "2.2.0"

COPYRIGHT_FA = (
    "حق نشر © ۲۰۲۶  Mr.M.M95612\n"
    "تمامی حقوق محفوظ است.\n\n"
    "هرگونه کپی‌برداری، توزیع، تغییر، یا استفادهٔ غیرمجاز\n"
    "از این نرم‌افزار ممنوع است."
)

COPYRIGHT_EN = (
    "Copyright © 2026  Mr.M.M95612\n"
    "All rights reserved.\n\n"
    "Unauthorized copying, distribution, modification,\n"
    "or use of this software is strictly prohibited."
)

LGPL_NOTICE_FA = (
    "این نرم‌افزار از کتابخانه‌های Qt و PySide تحت مجوز LGPL v3 استفاده می‌کند.\n"
    "کد منبع کتابخانه‌های Qt و PySide از طریق وب‌سایت رسمی qt.io در دسترس است."
)

LGPL_NOTICE_EN = (
    "This software uses Qt and PySide libraries licensed under LGPL v3.\n"
    "Source code for Qt and PySide is available at https://www.qt.io"
)

# کاراکترهای هدف: ی فارسی (06CC)، ى مقصوره (0649)، فرم‌های نمایشی ی (FBFC..FBFF)
YE_VARIANTS = ("\u06cc", "\u0649", "\ufbfc", "\ufbfd", "\ufbfe", "\ufbff")
ARABIC_YE = "\u064a"
PERSIAN_KAF = "\u06a9"
ARABIC_KAF = "\u0643"

_FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
_LATIN_RE = re.compile(r"[A-Za-z]")
_LATIN_STRIP_RE = re.compile(r"[A-Za-z]+")


def to_fa_num(val: object) -> str:
    """تبدیل ارقام انگلیسی در یک مقدار به ارقام فارسی."""
    return str(val).translate(_FA_DIGITS)


def analyze_and_replace(text: str, replace_kaf: bool = False) -> Tuple[str, int, int]:
    """
    تبدیل «ی» فارسی (و معادل‌های آن) به «ي» عربی و در صورت فعال بودن، «ک» به «ك».

    خروجی:
        (متن تبدیل‌شده، تعداد تبدیل‌های جدید، تعداد «ي» عربی که از قبل در متن بود)
    """
    already_arabic_ye = text.count(ARABIC_YE)
    replaced_count = sum(text.count(ch) for ch in YE_VARIANTS)

    result = text
    for ch in YE_VARIANTS:
        if ch in result:
            result = result.replace(ch, ARABIC_YE)

    if replace_kaf:
        kaf_cnt = result.count(PERSIAN_KAF)
        replaced_count += kaf_cnt
        if kaf_cnt:
            result = result.replace(PERSIAN_KAF, ARABIC_KAF)

    return result, replaced_count, already_arabic_ye


def has_latin_letters(text: str) -> bool:
    """بررسی وجود حروف لاتین (A-Z, a-z) در متن."""
    return bool(_LATIN_RE.search(text))


def strip_latin_letters(text: str) -> str:
    """حذف تمام حروف لاتین از متن."""
    return _LATIN_STRIP_RE.sub("", text)
