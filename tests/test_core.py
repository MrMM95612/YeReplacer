# -*- coding: utf-8 -*-
"""تست‌های واحد برای ماژول core.py."""

import core


def test_replace_persian_ye_basic():
    text = "سلام خوبی؟ فارسی"
    result, replaced, already = core.analyze_and_replace(text, replace_kaf=False)
    assert result == "سلام خوبي؟ فارسي"
    assert replaced == 2
    assert already == 0


def test_replace_preserves_and_counts_existing_arabic_ye():
    text = "خوبي و خوبی"
    result, replaced, already = core.analyze_and_replace(text, replace_kaf=False)
    assert result == "خوبي و خوبي"
    assert replaced == 1
    assert already == 1


def test_replace_alef_maksura_and_presentation_forms():
    text = "موسى \ufbfc\ufbfd\ufbfe\ufbff"
    result, replaced, already = core.analyze_and_replace(text, replace_kaf=False)
    assert result == "موسي يييي"
    assert replaced == 5
    assert already == 0


def test_replace_kaf_toggle():
    text = "کتاب فارسی"
    res_no_kaf, cnt_no_kaf, _ = core.analyze_and_replace(text, replace_kaf=False)
    assert res_no_kaf == "کتاب فارسي"
    assert cnt_no_kaf == 1

    res_with_kaf, cnt_with_kaf, _ = core.analyze_and_replace(text, replace_kaf=True)
    assert res_with_kaf == "كتاب فارسي"
    assert cnt_with_kaf == 2


def test_empty_string():
    result, replaced, already = core.analyze_and_replace("", replace_kaf=True)
    assert result == ""
    assert replaced == 0
    assert already == 0


def test_latin_detection_and_stripping():
    assert core.has_latin_letters("سلام Adobe") is True
    assert core.has_latin_letters("سلام ۱۲۳۴ 1234") is False
    assert core.strip_latin_letters("سلام Adobe Premiere!") == "سلام  !"


def test_to_fa_num():
    assert core.to_fa_num(0) == "۰"
    assert core.to_fa_num(1234567890) == "۱۲۳۴۵۶۷۸۹۰"
    assert core.to_fa_num("v2.2.0") == "v۲.۲.۰"
