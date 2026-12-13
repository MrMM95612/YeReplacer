# -*- coding: utf-8 -*-
"""پالت‌های رنگی، استایل QSS یکپارچه (Fusion) و بارگذاری آیکون‌های SVG."""

import os
from typing import Dict
from qtpy import QtCore, QtGui, QtWidgets

import platform_utils

DARK: Dict[str, str] = {
    "bg":            "#12121F",
    "surface":       "#1B1B2F",
    "surface2":      "#1E2A4A",
    "surface2_hov":  "#273761",
    "primary":       "#E94560",
    "primary_dark":  "#C73652",
    "primary_press": "#A82841",
    "secondary":     "#3D2C8D",
    "secondary_hov": "#4D38AD",
    "success":       "#2ECC71",
    "success_dark":  "#27AE60",
    "warning":       "#F39C12",
    "warning_dark":  "#D68910",
    "border":        "#2A2A4A",
    "border_focus":  "#E94560",
    "text":          "#F0F0F5",
    "subtext":       "#9A9AB0",
    "header_bg":     "#0D0D17",
    "status_bg":     "#0D0D17",
    "title_text":    "#E94560",
    "input_bg":      "#151525",
    "error_bg":      "#2D0A0A",
    "error_text":    "#FF6B6B",
    "scroll_bg":     "#151525",
    "scroll_handle": "#33335A",
    "scroll_hov":    "#4A4A7A",
    "btn_text_alt":  "#FFFFFF",
}

LIGHT: Dict[str, str] = {
    "bg":            "#F4F6F9",
    "surface":       "#FFFFFF",
    "surface2":      "#E8EAF6",
    "surface2_hov":  "#D6DAF0",
    "primary":       "#3F51B5",
    "primary_dark":  "#303F9F",
    "primary_press": "#283593",
    "secondary":     "#5C6BC0",
    "secondary_hov": "#4A5AB0",
    "success":       "#43A047",
    "success_dark":  "#388E3C",
    "warning":       "#FB8C00",
    "warning_dark":  "#E07B00",
    "border":        "#D0D5DD",
    "border_focus":  "#3F51B5",
    "text":          "#1A1A2E",
    "subtext":       "#667085",
    "header_bg":     "#3F51B5",
    "status_bg":     "#E4E7EC",
    "title_text":    "#FFFFFF",
    "input_bg":      "#F9FAFB",
    "error_bg":      "#FFF0F0",
    "error_text":    "#D92D20",
    "scroll_bg":     "#F0F2F5",
    "scroll_handle": "#C0C7D4",
    "scroll_hov":    "#9AA4B8",
    "btn_text_alt":  "#1A1A2E",
}


def load_svg_icon(name: str, color: str = "#FFFFFF", size: int = 18) -> QtGui.QIcon:
    """بارگذاری آیکون SVG از assets/icons و رنگ‌آمیزی آن با رنگ دلخواه."""
    path = platform_utils.get_asset_path("icons", name)
    if not os.path.exists(path):
        return QtGui.QIcon()

    try:
        with open(path, "r", encoding="utf-8") as f:
            svg_data = f.read().replace("currentColor", color)
    except Exception:
        return QtGui.QIcon()

    pixmap = QtGui.QPixmap()
    pixmap.loadFromData(svg_data.encode("utf-8"), "SVG")
    if pixmap.isNull():
        return QtGui.QIcon(path)

    scaled = pixmap.scaled(
        size,
        size,
        QtCore.Qt.KeepAspectRatio,
        QtCore.Qt.SmoothTransformation,
    )
    return QtGui.QIcon(scaled)


def build_stylesheet(c: Dict[str, str], font_family: str) -> str:
    """تولید QSS کامل و یکسان برای تمام سیستم‌عامل‌ها."""
    return f"""
    QWidget {{
        font-family: "{font_family}", "Tahoma", sans-serif;
        color: {c["text"]};
    }}

    QMainWindow, QDialog {{
        background-color: {c["bg"]};
    }}

    /* ── هدر ── */
    QFrame#HeaderFrame {{
        background-color: {c["header_bg"]};
        border-bottom: 1px solid {c["border"]};
    }}

    QLabel#HeaderTitle {{
        color: {c["title_text"]};
        font-size: 15pt;
        font-weight: bold;
        background: transparent;
    }}

    /* ── کارت‌های ورودی و خروجی ── */
    QFrame#CardFrame {{
        background-color: {c["surface"]};
        border: 1px solid {c["border"]};
        border-radius: 10px;
    }}

    QLabel#CardTitle {{
        color: {c["subtext"]};
        font-size: 9.5pt;
        font-weight: bold;
        background: transparent;
    }}

    QLabel#MetaLabel {{
        color: {c["subtext"]};
        font-size: 9pt;
        background: transparent;
    }}

    QLabel#SuccessMetaLabel {{
        color: {c["success"]};
        font-size: 9pt;
        font-weight: bold;
        background: transparent;
    }}

    /* ── کادرهای متن ── */
    QPlainTextEdit {{
        background-color: {c["input_bg"]};
        color: {c["text"]};
        border: 1px solid {c["border"]};
        border-radius: 8px;
        padding: 8px 10px;
        font-size: 12pt;
        selection-background-color: {c["primary"]};
        selection-color: #FFFFFF;
    }}

    QPlainTextEdit:focus {{
        border: 1.5px solid {c["border_focus"]};
    }}

    /* ── چک‌باکس‌ها ── */
    QCheckBox {{
        spacing: 8px;
        font-size: 9.5pt;
        color: {c["text"]};
        background: transparent;
        padding: 4px 2px;
    }}

    QCheckBox::indicator {{
        width: 18px;
        height: 18px;
        border-radius: 5px;
        border: 1.5px solid {c["border"]};
        background-color: {c["surface"]};
    }}

    QCheckBox::indicator:hover {{
        border-color: {c["primary"]};
    }}

    QCheckBox::indicator:checked {{
        background-color: {c["primary"]};
        border-color: {c["primary"]};
    }}

    /* ── دکمه‌های عمومی ── */
    QPushButton {{
        border: none;
        border-radius: 8px;
        padding: 8px 14px;
        font-size: 10pt;
        font-weight: bold;
    }}

    QPushButton:focus {{
        outline: none;
    }}

    QPushButton#PrimaryBtn {{
        background-color: {c["primary"]};
        color: #FFFFFF;
    }}
    QPushButton#PrimaryBtn:hover {{
        background-color: {c["primary_dark"]};
    }}
    QPushButton#PrimaryBtn:pressed {{
        background-color: {c["primary_press"]};
    }}

    QPushButton#SecondaryBtn {{
        background-color: {c["secondary"]};
        color: #FFFFFF;
    }}
    QPushButton#SecondaryBtn:hover {{
        background-color: {c["secondary_hov"]};
    }}
    QPushButton#SecondaryBtn:pressed {{
        background-color: {c["primary"]};
    }}

    QPushButton#SurfaceBtn {{
        background-color: {c["surface2"]};
        color: {c["btn_text_alt"]};
    }}
    QPushButton#SurfaceBtn:hover {{
        background-color: {c["surface2_hov"]};
    }}

    QPushButton#WarningBtn {{
        background-color: {c["warning"]};
        color: #FFFFFF;
    }}
    QPushButton#WarningBtn:hover {{
        background-color: {c["warning_dark"]};
    }}

    QPushButton#SuccessBtn {{
        background-color: {c["success"]};
        color: #FFFFFF;
    }}
    QPushButton#SuccessBtn:hover {{
        background-color: {c["success_dark"]};
    }}

    QPushButton#DangerBtn {{
        background-color: {c["error_text"]};
        color: #FFFFFF;
    }}
    QPushButton#DangerBtn:hover {{
        background-color: {c["primary_dark"]};
    }}

    QPushButton#HeaderIconBtn {{
        background-color: {c["secondary"]};
        color: #FFFFFF;
        padding: 6px 10px;
        border-radius: 7px;
    }}
    QPushButton#HeaderIconBtn:hover {{
        background-color: {c["primary"]};
    }}

    QPushButton#HeaderAboutBtn {{
        background-color: {c["surface2"]};
        color: {c["btn_text_alt"]};
        padding: 6px 12px;
        border-radius: 7px;
        font-size: 9.5pt;
    }}
    QPushButton#HeaderAboutBtn:hover {{
        background-color: {c["primary"]};
        color: #FFFFFF;
    }}

    /* ── نوار وضعیت ── */
    QFrame#StatusFrame {{
        background-color: {c["status_bg"]};
        border-top: 1px solid {c["border"]};
    }}

    QLabel#StatusLeft {{
        color: {c["subtext"]};
        font-size: 9pt;
        background: transparent;
    }}

    QLabel#StatusRight {{
        color: {c["subtext"]};
        font-size: 9.5pt;
        font-weight: bold;
        background: transparent;
    }}

    /* ── اسکرول‌بار باریک و مدرن ── */
    QScrollBar:vertical {{
        background: {c["scroll_bg"]};
        width: 8px;
        margin: 2px 0 2px 0;
        border-radius: 4px;
    }}

    QScrollBar::handle:vertical {{
        background: {c["scroll_handle"]};
        min-height: 28px;
        border-radius: 4px;
    }}

    QScrollBar::handle:vertical:hover {{
        background: {c["scroll_hov"]};
    }}

    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
    }}

    /* ── منوی کلیک‌راست ── */
    QMenu {{
        background-color: {c["surface"]};
        color: {c["text"]};
        border: 1px solid {c["border"]};
        border-radius: 8px;
        padding: 4px;
    }}

    QMenu::item {{
        padding: 6px 18px;
        border-radius: 5px;
    }}

    QMenu::item:selected {{
        background-color: {c["primary"]};
        color: #FFFFFF;
    }}

    /* ── دیالوگ خطای لاتین ── */
    QDialog#LatinDialog {{
        background-color: {c["error_bg"]};
        border: 2px solid {c["error_text"]};
    }}
    """
