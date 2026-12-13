# -*- coding: utf-8 -*-
"""پنجره اصلی YeReplacer با پشتیبانی کامل از RTL، تم روشن/تاریک و میانبرهای فارسی."""

import os
from typing import Dict
from qtpy import QtCore, QtGui, QtWidgets

import core
import platform_utils
from ui.theme import DARK, LIGHT, build_stylesheet, load_svg_icon
from ui.dialogs import AboutDialog, LatinWarningDialog


def _configure_rtl_editor(editor: QtWidgets.QPlainTextEdit) -> None:
    """تنظیم راست‌به‌چپ واقعی برای کادرهای متنی در Qt."""
    editor.setLayoutDirection(QtCore.Qt.RightToLeft)
    opt = editor.document().defaultTextOption()
    opt.setTextDirection(QtCore.Qt.RightToLeft)
    opt.setAlignment(QtCore.Qt.AlignRight)
    editor.document().setDefaultTextOption(opt)


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, font_family: str):
        super().__init__()
        self.font_family = font_family
        self.dark = True
        self.palette_map: Dict[str, str] = DARK

        self.setWindowTitle(f"{core.APP_NAME}  |  ی ← ي")
        self.setMinimumSize(780, 560)
        self.resize(1024, 700)
        self.setLayoutDirection(QtCore.Qt.RightToLeft)

        self._build_ui()
        self._apply_theme()

        # نصب فیلتر رویداد برای پشتیبانی از میانبرها حتی در کیبورد فارسی
        QtWidgets.QApplication.instance().installEventFilter(self)

    # ── ساخت رابط کاربری ──────────────────────────────────────────────────────
    def _build_ui(self) -> None:
        central = QtWidgets.QWidget()
        self.setCentralWidget(central)

        root = QtWidgets.QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ۱. هدر
        self.frm_header = QtWidgets.QFrame()
        self.frm_header.setObjectName("HeaderFrame")
        self.frm_header.setFixedHeight(54)
        hdr_lay = QtWidgets.QHBoxLayout(self.frm_header)
        hdr_lay.setContentsMargins(16, 0, 16, 0)
        hdr_lay.setSpacing(8)

        self.lbl_title = QtWidgets.QLabel(
            f"{core.APP_NAME}  |  اصلاح «ی» برای نرم‌افزارهای ادوبی"
        )
        self.lbl_title.setObjectName("HeaderTitle")
        hdr_lay.addWidget(self.lbl_title)
        hdr_lay.addStretch(1)

        self.btn_about = QtWidgets.QPushButton("درباره")
        self.btn_about.setObjectName("HeaderAboutBtn")
        self.btn_about.setCursor(QtCore.Qt.PointingHandCursor)
        self.btn_about.clicked.connect(self._show_about)
        hdr_lay.addWidget(self.btn_about)

        self.btn_theme = QtWidgets.QPushButton()
        self.btn_theme.setObjectName("HeaderIconBtn")
        self.btn_theme.setCursor(QtCore.Qt.PointingHandCursor)
        self.btn_theme.setFixedWidth(40)
        self.btn_theme.setToolTip("تغییر تم (روشن / تاریک)")
        self.btn_theme.clicked.connect(self._toggle_theme)
        hdr_lay.addWidget(self.btn_theme)

        root.addWidget(self.frm_header)

        # ۲. بدنه اصلی
        body = QtWidgets.QWidget()
        body_lay = QtWidgets.QVBoxLayout(body)
        body_lay.setContentsMargins(16, 10, 16, 10)
        body_lay.setSpacing(10)

        # ردیف چک‌باکس‌ها (چیدمان شبکه‌ای منظم و بدون بریدگی در 1366x768 و کوچک‌تر)
        opts_lay = QtWidgets.QHBoxLayout()
        opts_lay.setSpacing(14)

        self.chk_live = QtWidgets.QCheckBox("تبدیل خودکار (لحظه‌ای)")
        self.chk_live.setChecked(True)
        self.chk_live.setCursor(QtCore.Qt.PointingHandCursor)
        self.chk_live.stateChanged.connect(self._on_option_change)

        self.chk_kaf = QtWidgets.QCheckBox("تبدیل «ک» به «ك»")
        self.chk_kaf.setChecked(False)
        self.chk_kaf.setCursor(QtCore.Qt.PointingHandCursor)
        self.chk_kaf.stateChanged.connect(self._on_option_change)

        self.chk_latin = QtWidgets.QCheckBox("جلوگیری از حروف انگلیسی")
        self.chk_latin.setChecked(True)
        self.chk_latin.setCursor(QtCore.Qt.PointingHandCursor)
        self.chk_latin.stateChanged.connect(self._on_option_change)

        self.chk_autocopy = QtWidgets.QCheckBox("کپی خودکار پس از تبدیل دستی")
        self.chk_autocopy.setChecked(False)
        self.chk_autocopy.setCursor(QtCore.Qt.PointingHandCursor)

        opts_lay.addWidget(self.chk_live)
        opts_lay.addWidget(self.chk_kaf)
        opts_lay.addWidget(self.chk_latin)
        opts_lay.addWidget(self.chk_autocopy)
        opts_lay.addStretch(1)
        body_lay.addLayout(opts_lay)

        # ۳. کارت ورودی
        card_in = QtWidgets.QFrame()
        card_in.setObjectName("CardFrame")
        in_lay = QtWidgets.QVBoxLayout(card_in)
        in_lay.setContentsMargins(12, 10, 12, 8)
        in_lay.setSpacing(6)

        lbl_in_title = QtWidgets.QLabel("متن ورودی (فارسی)")
        lbl_in_title.setObjectName("CardTitle")
        in_lay.addWidget(lbl_in_title)

        self.txt_in = QtWidgets.QPlainTextEdit()
        self.txt_in.setPlaceholderText("متن فارسی خود را اینجا بنویسید یا جای‌گذاری کنید...")
        _configure_rtl_editor(self.txt_in)
        self.txt_in.textChanged.connect(self._on_input_change)
        self.txt_in.setContextMenuPolicy(QtCore.Qt.CustomContextMenu)
        self.txt_in.customContextMenuRequested.connect(self._show_input_context_menu)
        in_lay.addWidget(self.txt_in, 1)

        self.lbl_chars = QtWidgets.QLabel(
            "کاراکترها: ۰  |  قابل تبدیل («ی» فارسی): ۰  |  «ي» عربی موجود: ۰"
        )
        self.lbl_chars.setObjectName("MetaLabel")
        self.lbl_chars.setAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
        in_lay.addWidget(self.lbl_chars)

        body_lay.addWidget(card_in, 1)

        # ۴. کارت خروجی
        card_out = QtWidgets.QFrame()
        card_out.setObjectName("CardFrame")
        out_lay = QtWidgets.QVBoxLayout(card_out)
        out_lay.setContentsMargins(12, 10, 12, 8)
        out_lay.setSpacing(6)

        lbl_out_title = QtWidgets.QLabel("متن خروجی (اصلاح‌شده برای ادوبی)")
        lbl_out_title.setObjectName("CardTitle")
        out_lay.addWidget(lbl_out_title)

        self.txt_out = QtWidgets.QPlainTextEdit()
        self.txt_out.setReadOnly(True)
        _configure_rtl_editor(self.txt_out)
        self.txt_out.setContextMenuPolicy(QtCore.Qt.CustomContextMenu)
        self.txt_out.customContextMenuRequested.connect(self._show_output_context_menu)
        out_lay.addWidget(self.txt_out, 1)

        self.lbl_count = QtWidgets.QLabel("جایگزینی انجام‌شده: ۰")
        self.lbl_count.setObjectName("SuccessMetaLabel")
        self.lbl_count.setAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
        out_lay.addWidget(self.lbl_count)

        body_lay.addWidget(card_out, 1)

        # ۵. ردیف دکمه‌های عملیاتی (هم‌اندازه و انعطاف‌پذیر)
        btns_lay = QtWidgets.QHBoxLayout()
        btns_lay.setSpacing(8)

        self.btn_convert = QtWidgets.QPushButton("تبدیل متن")
        self.btn_convert.setObjectName("PrimaryBtn")
        self.btn_convert.clicked.connect(lambda: self._convert(manual=True))

        self.btn_copy = QtWidgets.QPushButton("کپی خروجی")
        self.btn_copy.setObjectName("SecondaryBtn")
        self.btn_copy.clicked.connect(self._copy_output)

        self.btn_paste = QtWidgets.QPushButton("جای‌گذاری و تبدیل")
        self.btn_paste.setObjectName("SurfaceBtn")
        self.btn_paste.clicked.connect(self._paste_and_convert)

        self.btn_clear = QtWidgets.QPushButton("پاک‌کردن")
        self.btn_clear.setObjectName("WarningBtn")
        self.btn_clear.clicked.connect(self._clear)

        self.btn_save = QtWidgets.QPushButton("ذخیره فایل")
        self.btn_save.setObjectName("SuccessBtn")
        self.btn_save.clicked.connect(self._save_file)

        self.btn_load = QtWidgets.QPushButton("باز کردن فایل")
        self.btn_load.setObjectName("SecondaryBtn")
        self.btn_load.clicked.connect(self._load_file)

        for btn in (
            self.btn_convert,
            self.btn_copy,
            self.btn_paste,
            self.btn_clear,
            self.btn_save,
            self.btn_load,
        ):
            btn.setCursor(QtCore.Qt.PointingHandCursor)
            btn.setMinimumHeight(38)
            btn.setSizePolicy(
                QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed
            )
            btns_lay.addWidget(btn)

        body_lay.addLayout(btns_lay)
        root.addWidget(body, 1)

        # ۶. نوار وضعیت
        self.frm_status = QtWidgets.QFrame()
        self.frm_status.setObjectName("StatusFrame")
        self.frm_status.setFixedHeight(32)
        stat_lay = QtWidgets.QHBoxLayout(self.frm_status)
        stat_lay.setContentsMargins(14, 0, 14, 0)

        self.lbl_status = QtWidgets.QLabel("● آماده")
        self.lbl_status.setObjectName("StatusRight")
        stat_lay.addWidget(self.lbl_status)

        stat_lay.addStretch(1)

        mod = platform_utils.mod_label()
        self.lbl_stat_info = QtWidgets.QLabel(
            f"{core.APP_NAME} v{core.APP_VERSION}  |  فونت: {self.font_family}  |  "
            f"{mod}+Enter: تبدیل  |  {mod}+Shift+C: کپی  |  {mod}+L: پاک‌کردن"
        )
        self.lbl_stat_info.setObjectName("StatusLeft")
        stat_lay.addWidget(self.lbl_stat_info)

        root.addWidget(self.frm_status)

    # ── پشتیبانی از میانبرها حتی در حالت کیبورد فارسی ─────────────────────────
    def eventFilter(self, obj: QtCore.QObject, event: QtCore.QEvent) -> bool:
        if event.type() == QtCore.QEvent.KeyPress and self.isActiveWindow():
            mods = event.modifiers()
            ctrl = bool(mods & QtCore.Qt.ControlModifier)
            shift = bool(mods & QtCore.Qt.ShiftModifier)
            key = event.key()
            text = event.text()

            if ctrl:
                # Ctrl/Cmd + Enter
                if key in (QtCore.Qt.Key_Return, QtCore.Qt.Key_Enter):
                    self._convert(manual=True)
                    return True

                # Ctrl/Cmd + Shift + C (لاتین یا ز/ژ در کیبورد فارسی)
                if shift and (key == QtCore.Qt.Key_C or text in ("\u0632", "\u0698")):
                    self._copy_output()
                    return True

                # Ctrl/Cmd + L (لاتین یا م/ة در کیبورد فارسی)
                if not shift and (key == QtCore.Qt.Key_L or text in ("\u0645", "\u0629")):
                    self._clear()
                    return True

        return super().eventFilter(obj, event)

    # ── تم و آیکون‌های SVG ───────────────────────────────────────────────────
    def _apply_theme(self) -> None:
        self.palette_map = DARK if self.dark else LIGHT
        c = self.palette_map
        qss = build_stylesheet(c, self.font_family)
        QtWidgets.QApplication.instance().setStyleSheet(qss)

        alt_icon_color = c["btn_text_alt"]
        self.btn_theme.setIcon(
            load_svg_icon("sun.svg" if self.dark else "moon.svg", "#FFFFFF", 18)
        )
        self.btn_about.setIcon(load_svg_icon("info.svg", alt_icon_color, 16))
        self.btn_convert.setIcon(load_svg_icon("convert.svg", "#FFFFFF", 17))
        self.btn_copy.setIcon(load_svg_icon("copy.svg", "#FFFFFF", 17))
        self.btn_paste.setIcon(load_svg_icon("paste.svg", alt_icon_color, 17))
        self.btn_clear.setIcon(load_svg_icon("clear.svg", "#FFFFFF", 17))
        self.btn_save.setIcon(load_svg_icon("save.svg", "#FFFFFF", 17))
        self.btn_load.setIcon(load_svg_icon("open.svg", "#FFFFFF", 17))

    def _toggle_theme(self) -> None:
        self.dark = not self.dark
        self._apply_theme()

    def _status(self, msg: str, role: str = "subtext") -> None:
        c = self.palette_map
        color_map = {
            "success": c["success"],
            "warning": c["warning"],
            "error":   c["error_text"],
            "subtext": c["subtext"],
        }
        color = color_map.get(role, c["subtext"])
        self.lbl_status.setText(msg)
        self.lbl_status.setStyleSheet(
            f"color: {color}; font-size: 9.5pt; font-weight: bold; background: transparent;"
        )

    # ── منوهای کلیک‌راست ──────────────────────────────────────────────────────
    def _show_input_context_menu(self, pos: QtCore.QPoint) -> None:
        menu = QtWidgets.QMenu(self)
        menu.setLayoutDirection(QtCore.Qt.RightToLeft)
        menu.addAction("برش (Cut)", self.txt_in.cut)
        menu.addAction("کپی (Copy)", self.txt_in.copy)
        menu.addAction("جای‌گذاری (Paste)", self.txt_in.paste)
        menu.addSeparator()
        menu.addAction("انتخاب همه (Select All)", self.txt_in.selectAll)
        menu.exec_(self.txt_in.mapToGlobal(pos))

    def _show_output_context_menu(self, pos: QtCore.QPoint) -> None:
        menu = QtWidgets.QMenu(self)
        menu.setLayoutDirection(QtCore.Qt.RightToLeft)
        menu.addAction("کپی کل خروجی", self._copy_output)
        menu.addAction("کپی بخش انتخاب‌شده", self.txt_out.copy)
        menu.addSeparator()
        menu.addAction("انتخاب همه (Select All)", self.txt_out.selectAll)
        menu.exec_(self.txt_out.mapToGlobal(pos))

    # ── منطق تبدیل و رویدادها ─────────────────────────────────────────────────
    def _on_option_change(self) -> None:
        self._on_input_change()

    def _on_input_change(self) -> None:
        text = self.txt_in.toPlainText()
        n_chars = len(text)
        result, replaced_cnt, arabic_ye_cnt = core.analyze_and_replace(
            text, self.chk_kaf.isChecked()
        )

        self.lbl_chars.setText(
            f"کاراکترها: {core.to_fa_num(n_chars)}  |  "
            f"قابل تبدیل («ی» فارسی): {core.to_fa_num(replaced_cnt)}  |  "
            f"«ي» عربی موجود در متن: {core.to_fa_num(arabic_ye_cnt)}"
        )

        if self.chk_live.isChecked():
            if not text.strip():
                self.txt_out.setPlainText("")
                self.lbl_count.setText("جایگزینی انجام‌شده: ۰")
                return

            if self.chk_latin.isChecked() and core.has_latin_letters(text):
                self._status(
                    "متن حاوی حروف انگلیسی است! (برای جزئیات روی تبدیل کلیک کنید)",
                    "error",
                )
                return

            self.txt_out.setPlainText(result)
            total_ready = replaced_cnt + arabic_ye_cnt
            self.lbl_count.setText(
                f"جایگزینی جدید: {core.to_fa_num(replaced_cnt)}  |  "
                f"مجموع «ي» آماده برای ادوبی: {core.to_fa_num(total_ready)}"
            )
            self._status("● تبدیل خودکار انجام شد", "success")

    def _convert(self, manual: bool = False) -> None:
        text = self.txt_in.toPlainText()
        if not text.strip():
            self._status("ورودی خالی است!", "warning")
            return

        if self.chk_latin.isChecked() and core.has_latin_letters(text):
            dlg = LatinWarningDialog(self.palette_map, self)
            dlg.exec_()
            if dlg.choice == LatinWarningDialog.CHOICE_REMOVE:
                cleaned = core.strip_latin_letters(text)
                self.txt_in.setPlainText(cleaned)
                text = cleaned
                if not text.strip():
                    return
            elif dlg.choice == LatinWarningDialog.CHOICE_KEEP:
                self.chk_latin.setChecked(False)
            else:
                return

        result, replaced_cnt, arabic_ye_cnt = core.analyze_and_replace(
            text, self.chk_kaf.isChecked()
        )
        self.txt_out.setPlainText(result)
        total_ready = replaced_cnt + arabic_ye_cnt
        self.lbl_count.setText(
            f"جایگزینی جدید: {core.to_fa_num(replaced_cnt)}  |  "
            f"مجموع «ي» آماده برای ادوبی: {core.to_fa_num(total_ready)}"
        )

        if manual and self.chk_autocopy.isChecked():
            QtWidgets.QApplication.clipboard().setText(result)
            self._status(
                f"{core.to_fa_num(replaced_cnt)} مورد جایگزین شد "
                f"({core.to_fa_num(total_ready)} آماده) و کپی شد",
                "success",
            )
        else:
            self._status(
                f"{core.to_fa_num(replaced_cnt)} جایگزین شد "
                f"(مجموع «ي» استاندارد: {core.to_fa_num(total_ready)})",
                "success",
            )

    def _paste_and_convert(self) -> None:
        clip = QtWidgets.QApplication.clipboard().text()
        if not clip:
            self._status("کلیپ‌بورد خالی است!", "warning")
            return
        self.txt_in.setPlainText(clip)
        self._convert(manual=True)

    def _clear(self) -> None:
        self.txt_in.clear()
        self.txt_out.clear()
        self.lbl_count.setText("جایگزینی انجام‌شده: ۰")
        self.lbl_chars.setText(
            "کاراکترها: ۰  |  قابل تبدیل («ی» فارسی): ۰  |  «ي» عربی موجود: ۰"
        )
        self._status("پاک شد", "subtext")

    def _copy_output(self) -> None:
        text = self.txt_out.toPlainText()
        if not text.strip():
            self._status("خروجی خالی است!", "warning")
            return
        QtWidgets.QApplication.clipboard().setText(text)
        self._status("خروجی در کلیپ‌بورد کپی شد", "success")

    def _load_file(self) -> None:
        path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self,
            "انتخاب فایل متنی",
            "",
            "Text & Subtitle Files (*.txt *.srt);;Text Files (*.txt);;Subtitle Files (*.srt);;All Files (*)",
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            self.txt_in.setPlainText(content)
            if not self.chk_live.isChecked():
                self._convert(manual=False)
            self._status(f"بارگذاری شد: {os.path.basename(path)}", "success")
        except Exception as exc:
            self._status(f"خطا در بارگذاری: {exc}", "error")

    def _save_file(self) -> None:
        text = self.txt_out.toPlainText()
        if not text.strip():
            self._status("خروجی برای ذخیره وجود ندارد!", "warning")
            return
        path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "ذخیره فایل خروجی",
            "",
            "Text Files (*.txt);;Subtitle Files (*.srt);;All Files (*)",
        )
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            self._status(f"ذخیره شد: {os.path.basename(path)}", "success")
        except Exception as exc:
            self._status(f"خطا در ذخیره: {exc}", "error")

    def _show_about(self) -> None:
        dlg = AboutDialog(self.palette_map, self)
        dlg.exec_()
