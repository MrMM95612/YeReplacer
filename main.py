# -*- coding: utf-8 -*-
"""نقطه ورود برنامه YeReplacer با پشتیبانی از High-DPI، فونت داخلی و --smoke-test."""

import argparse
import os
import sys
from qtpy import QtCore, QtGui, QtWidgets

import core
import platform_utils
from ui.main_window import MainWindow


def _load_bundled_font() -> str:
    """بارگذاری فونت Vazirmatn-Regular.ttf از پوشه assets بدون دانلود در زمان اجرا."""
    font_path = platform_utils.get_asset_path("Vazirmatn-Regular.ttf")
    if os.path.exists(font_path):
        font_id = QtGui.QFontDatabase.addApplicationFont(font_path)
        if font_id != -1:
            families = QtGui.QFontDatabase.applicationFontFamilies(font_id)
            if families:
                return families[0]
    return "Tahoma"


def _load_app_icon() -> QtGui.QIcon:
    """بارگذاری آیکون برنامه از پوشه assets."""
    for name in ("icon.png", "favicon.ico"):
        path = platform_utils.get_asset_path(name)
        if os.path.exists(path):
            icon = QtGui.QIcon(path)
            if not icon.isNull():
                return icon
    return QtGui.QIcon()


def main() -> int:
    parser = argparse.ArgumentParser(description="YeReplacer")
    parser.add_argument(
        "--smoke-test",
        nargs="?",
        const="smoke_test.png",
        default=None,
        help="اجرای تست دود: باز کردن پنجره، ذخیره اسکرین‌شات و خروج با کد ۰",
    )
    args, qt_args = parser.parse_known_args()

    # تنظیمات اختصاصی سیستم‌عامل قبل از ساخت QApplication
    platform_utils.setup_platform_before_app(f"MrMM95612.{core.APP_NAME}.{core.APP_VERSION}")

    # تنظیمات High-DPI برای Qt5 (در Qt6 به صورت پیش‌فرض فعال است)
    if hasattr(QtCore.Qt, "AA_EnableHighDpiScaling"):
        QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    if hasattr(QtCore.Qt, "AA_UseHighDpiPixmaps"):
        QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)

    app = QtWidgets.QApplication([sys.argv[0]] + qt_args)
    app.setApplicationName(core.APP_NAME)
    app.setApplicationVersion(core.APP_VERSION)
    app.setStyle("Fusion")
    app.setLayoutDirection(QtCore.Qt.RightToLeft)

    font_family = _load_bundled_font()
    app_icon = _load_app_icon()
    if not app_icon.isNull():
        app.setWindowIcon(app_icon)

    win = MainWindow(font_family=font_family)
    if not app_icon.isNull():
        win.setWindowIcon(app_icon)

    if args.smoke_test:
        # درج متن نمونه فارسی برای بررسی شکل‌دهی حروف و RTL در اسکرین‌شات CI
        win.resize(1280, 720)
        win.txt_in.setPlainText("سلام! این یک متن آزمایشی فارسی برای بررسی شکل‌دهی حروف «ی» و «ک» در ادوبی است.")
        win.show()

        def _capture_and_quit() -> None:
            pixmap = win.grab()
            pixmap.save(args.smoke_test, "PNG")
            app.quit()

        QtCore.QTimer.singleShot(800, _capture_and_quit)
    else:
        win.showMaximized()

    return app.exec_()


if __name__ == "__main__":
    sys.exit(main())
