# -*- coding: utf-8 -*-
"""تنها ماژول مجاز برای کدهای اختصاصی سیستم‌عامل."""

import os
import sys
import platform

OS_NAME = platform.system()  # 'Windows', 'Darwin', 'Linux'


def is_windows() -> bool:
    return OS_NAME == "Windows"


def is_macos() -> bool:
    return OS_NAME == "Darwin"


def is_linux() -> bool:
    return OS_NAME == "Linux"


def mod_label() -> str:
    """برچسب کلید کنترل برای نمایش در نوار وضعیت."""
    return "Cmd" if is_macos() else "Ctrl"


def get_base_dir() -> str:
    """مسیر پایه فایل‌های برنامه (در حالت سورس یا باندل PyInstaller)."""
    if hasattr(sys, "_MEIPASS"):
        return str(getattr(sys, "_MEIPASS"))
    return os.path.dirname(os.path.abspath(__file__))


def get_asset_path(*parts: str) -> str:
    """ساخت مسیر کامل برای فایل‌های داخل پوشه assets."""
    return os.path.join(get_base_dir(), "assets", *parts)


def setup_platform_before_app(app_id: str) -> None:
    """تنظیمات سیستم‌عاملی قبل از ساخت QApplication (مثل AppUserModelID در ویندوز)."""
    if is_windows():
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
        except Exception:
            pass
