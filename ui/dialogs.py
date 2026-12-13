# -*- coding: utf-8 -*-
"""دیالوگ‌های برنامه: هشدار حروف لاتین و پنجره درباره."""

from typing import Dict
from qtpy import QtCore, QtWidgets

import core
from ui.theme import load_svg_icon


class LatinWarningDialog(QtWidgets.QDialog):
    """دیالوگ هشدار وجود حروف انگلیسی با سه انتخاب."""

    CHOICE_CANCEL = 0
    CHOICE_REMOVE = 1
    CHOICE_KEEP = 2

    def __init__(self, palette: Dict[str, str], parent: QtWidgets.QWidget = None):
        super().__init__(parent)
        self.choice = self.CHOICE_CANCEL
        self.setObjectName("LatinDialog")
        self.setWindowTitle("هشدار کاراکتر لاتین")
        self.setModal(True)
        self.setFixedSize(460, 290)
        self.setLayoutDirection(QtCore.Qt.RightToLeft)

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(12)

        # آیکون هشدار SVG
        lbl_icon = QtWidgets.QLabel()
        lbl_icon.setAlignment(QtCore.Qt.AlignCenter)
        icon = load_svg_icon("warning.svg", color=palette["error_text"], size=44)
        lbl_icon.setPixmap(icon.pixmap(44, 44))
        layout.addWidget(lbl_icon)

        # متن پیام
        lbl_msg = QtWidgets.QLabel(
            "متن حاوی حروف انگلیسی (لاتین) است!\n\n"
            "به دلیل باگ موتور متنی ادوبی، ترکیب همزمان\n"
            "فارسی و انگلیسی ممکن است باعث به‌هم‌ریختگی شود."
        )
        lbl_msg.setAlignment(QtCore.Qt.AlignCenter)
        lbl_msg.setWordWrap(True)
        lbl_msg.setStyleSheet("font-size: 10.5pt; background: transparent;")
        layout.addWidget(lbl_msg)

        layout.addStretch(1)

        # دکمه‌های اصلی
        btn_row = QtWidgets.QHBoxLayout()
        btn_row.setSpacing(10)

        btn_remove = QtWidgets.QPushButton("حذف انگلیسی و تبدیل")
        btn_remove.setObjectName("DangerBtn")
        btn_remove.setCursor(QtCore.Qt.PointingHandCursor)
        btn_remove.clicked.connect(self._on_remove)

        btn_keep = QtWidgets.QPushButton("تبدیل با حفظ انگلیسی")
        btn_keep.setObjectName("SecondaryBtn")
        btn_keep.setCursor(QtCore.Qt.PointingHandCursor)
        btn_keep.clicked.connect(self._on_keep)

        btn_row.addWidget(btn_remove)
        btn_row.addWidget(btn_keep)
        layout.addLayout(btn_row)

        btn_cancel = QtWidgets.QPushButton("انصراف")
        btn_cancel.setObjectName("SurfaceBtn")
        btn_cancel.setCursor(QtCore.Qt.PointingHandCursor)
        btn_cancel.clicked.connect(self.reject)
        layout.addWidget(btn_cancel)

    def _on_remove(self) -> None:
        self.choice = self.CHOICE_REMOVE
        self.accept()

    def _on_keep(self) -> None:
        self.choice = self.CHOICE_KEEP
        self.accept()


class AboutDialog(QtWidgets.QDialog):
    """پنجره درباره نرم‌افزار شامل کپی‌رایت اصلی و اطلاعیه LGPL برای Qt/PySide."""

    def __init__(self, palette: Dict[str, str], parent: QtWidgets.QWidget = None):
        super().__init__(parent)
        self.setWindowTitle("درباره نرم‌افزار")
        self.setModal(True)
        self.setFixedSize(480, 490)
        self.setLayoutDirection(QtCore.Qt.RightToLeft)

        root = QtWidgets.QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 16)
        root.setSpacing(12)

        # هدر دیالوگ
        hdr = QtWidgets.QFrame()
        hdr.setObjectName("HeaderFrame")
        hdr.setFixedHeight(50)
        hdr_lay = QtWidgets.QHBoxLayout(hdr)
        hdr_lay.setContentsMargins(16, 0, 16, 0)

        lbl_hdr = QtWidgets.QLabel("درباره YeReplacer")
        lbl_hdr.setObjectName("HeaderTitle")
        hdr_lay.addWidget(lbl_hdr)
        hdr_lay.addStretch(1)
        root.addWidget(hdr)

        # کارت محتوا
        card = QtWidgets.QFrame()
        card.setObjectName("CardFrame")
        card_lay = QtWidgets.QVBoxLayout(card)
        card_lay.setContentsMargins(20, 16, 20, 16)
        card_lay.setSpacing(10)

        lbl_name = QtWidgets.QLabel(core.APP_NAME)
        lbl_name.setAlignment(QtCore.Qt.AlignCenter)
        lbl_name.setStyleSheet(
            f"font-size: 18pt; font-weight: bold; color: {palette['primary']}; background: transparent;"
        )
        card_lay.addWidget(lbl_name)

        lbl_ver = QtWidgets.QLabel(
            f"نسخه {core.to_fa_num(core.APP_VERSION)}  |  ابزار اصلاح متون فارسی برای ادوبی"
        )
        lbl_ver.setObjectName("MetaLabel")
        lbl_ver.setAlignment(QtCore.Qt.AlignCenter)
        card_lay.addWidget(lbl_ver)

        sep1 = QtWidgets.QFrame()
        sep1.setFrameShape(QtWidgets.QFrame.HLine)
        sep1.setStyleSheet(f"color: {palette['border']};")
        card_lay.addWidget(sep1)

        lbl_cp_fa = QtWidgets.QLabel(core.COPYRIGHT_FA)
        lbl_cp_fa.setAlignment(QtCore.Qt.AlignCenter)
        lbl_cp_fa.setWordWrap(True)
        lbl_cp_fa.setStyleSheet("font-size: 9.5pt; background: transparent;")
        card_lay.addWidget(lbl_cp_fa)

        lbl_cp_en = QtWidgets.QLabel(core.COPYRIGHT_EN)
        lbl_cp_en.setObjectName("MetaLabel")
        lbl_cp_en.setAlignment(QtCore.Qt.AlignCenter)
        lbl_cp_en.setWordWrap(True)
        lbl_cp_en.setLayoutDirection(QtCore.Qt.LeftToRight)
        card_lay.addWidget(lbl_cp_en)

        sep2 = QtWidgets.QFrame()
        sep2.setFrameShape(QtWidgets.QFrame.HLine)
        sep2.setStyleSheet(f"color: {palette['border']};")
        card_lay.addWidget(sep2)

        lbl_lgpl_fa = QtWidgets.QLabel(core.LGPL_NOTICE_FA)
        lbl_lgpl_fa.setObjectName("MetaLabel")
        lbl_lgpl_fa.setAlignment(QtCore.Qt.AlignCenter)
        lbl_lgpl_fa.setWordWrap(True)
        card_lay.addWidget(lbl_lgpl_fa)

        lbl_lgpl_en = QtWidgets.QLabel(core.LGPL_NOTICE_EN)
        lbl_lgpl_en.setObjectName("MetaLabel")
        lbl_lgpl_en.setAlignment(QtCore.Qt.AlignCenter)
        lbl_lgpl_en.setWordWrap(True)
        lbl_lgpl_en.setLayoutDirection(QtCore.Qt.LeftToRight)
        card_lay.addWidget(lbl_lgpl_en)

        body_wrap = QtWidgets.QHBoxLayout()
        body_wrap.setContentsMargins(16, 0, 16, 0)
        body_wrap.addWidget(card)
        root.addLayout(body_wrap, 1)

        # دکمه بستن
        btn_close = QtWidgets.QPushButton("بستن")
        btn_close.setObjectName("PrimaryBtn")
        btn_close.setCursor(QtCore.Qt.PointingHandCursor)
        btn_close.setFixedWidth(130)
        btn_close.clicked.connect(self.accept)

        btn_wrap = QtWidgets.QHBoxLayout()
        btn_wrap.addStretch(1)
        btn_wrap.addWidget(btn_close)
        btn_wrap.addStretch(1)
        root.addLayout(btn_wrap)
