# ui.py
# AI Translator Pro - FINAL CLEAN + SAFE VOICE VERSION

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTextEdit,
    QPushButton, QLabel, QComboBox, QApplication,
    QListWidget
)
from PySide6.QtCore import Qt

import pyttsx3
import threading

from styles import AppStyle
from translator import TranslatorEngine


class TranslatorUI(QWidget):
    def __init__(self):
        super().__init__()

        self.engine = TranslatorEngine()

        # ================= SAFE VOICE INIT =================
        try:
            self.speaker = pyttsx3.init()   # ✅ FIXED (NO sapi5)
        except Exception as e:
            print("Voice init failed:", e)
            self.speaker = None

        self.voice_enabled = True
        self.is_speaking = False

        self.setWindowTitle("AI Translator Pro")
        self.setMinimumSize(1200, 700)
        self.setStyleSheet(AppStyle.MAIN_STYLE)

        self.init_ui()

    # ================= UI =================
    def init_ui(self):
        root = QHBoxLayout()

        # LEFT PANEL
        left_panel = QVBoxLayout()

        title = QLabel("AI Translator Pro")
        title.setStyleSheet("font-size:20px; font-weight:bold; color:#38bdf8;")
        left_panel.addWidget(title)

        # Languages
        lang_row = QHBoxLayout()

        self.source_lang = QComboBox()
        self.target_lang = QComboBox()

        langs = self.engine.get_supported_languages()

        for name, code in langs.items():
            self.source_lang.addItem(name, code)
            self.target_lang.addItem(name, code)

        self.source_lang.setCurrentIndex(1)
        self.target_lang.setCurrentIndex(2)

        self.source_lang.setStyleSheet(AppStyle.COMBO_BOX)
        self.target_lang.setStyleSheet(AppStyle.COMBO_BOX)

        self.swap_btn = QPushButton("⇄")
        self.swap_btn.setStyleSheet(AppStyle.SECONDARY_BUTTON)
        self.swap_btn.clicked.connect(self.swap_languages)

        lang_row.addWidget(self.source_lang)
        lang_row.addWidget(self.swap_btn)
        lang_row.addWidget(self.target_lang)

        left_panel.addLayout(lang_row)

        # Input
        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Enter text...")
        self.input_text.setStyleSheet(AppStyle.TEXT_BOX)
        self.input_text.textChanged.connect(self.update_word_count)

        left_panel.addWidget(self.input_text)

        # Word count
        self.word_label = QLabel("Words: 0")
        self.word_label.setStyleSheet(AppStyle.LABEL)
        left_panel.addWidget(self.word_label)

        # Output
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setStyleSheet(AppStyle.TEXT_BOX)

        left_panel.addWidget(self.output_text)

        # BUTTONS
        btn_row = QHBoxLayout()

        self.translate_btn = QPushButton("Translate")
        self.translate_btn.setStyleSheet(AppStyle.PRIMARY_BUTTON)
        self.translate_btn.clicked.connect(self.translate_text)

        self.copy_btn = QPushButton("Copy")
        self.copy_btn.setStyleSheet(AppStyle.SECONDARY_BUTTON)
        self.copy_btn.clicked.connect(self.copy_text)

        self.speak_btn = QPushButton("🔊 Speak")
        self.speak_btn.setStyleSheet(AppStyle.SECONDARY_BUTTON)
        self.speak_btn.clicked.connect(self.speak_text)

        self.voice_toggle_btn = QPushButton("🔊 Voice ON")
        self.voice_toggle_btn.setStyleSheet(AppStyle.SECONDARY_BUTTON)
        self.voice_toggle_btn.clicked.connect(self.toggle_voice)

        btn_row.addWidget(self.translate_btn)
        btn_row.addWidget(self.copy_btn)
        btn_row.addWidget(self.speak_btn)
        btn_row.addWidget(self.voice_toggle_btn)

        left_panel.addLayout(btn_row)

        # RIGHT PANEL (HISTORY)
        right_panel = QVBoxLayout()

        history_title = QLabel("Translation History")
        history_title.setStyleSheet("font-size:16px; color:#94a3b8;")
        right_panel.addWidget(history_title)

        self.history_list = QListWidget()
        self.history_list.setStyleSheet("""
            QListWidget {
                background-color:#1e293b;
                border-radius:10px;
                color:white;
            }
        """)

        right_panel.addWidget(self.history_list)

        self.save_btn = QPushButton("Save History")
        self.save_btn.setStyleSheet(AppStyle.SECONDARY_BUTTON)
        self.save_btn.clicked.connect(self.save_history)

        self.clear_history_btn = QPushButton("Clear History")
        self.clear_history_btn.setStyleSheet(AppStyle.SECONDARY_BUTTON)
        self.clear_history_btn.clicked.connect(self.clear_history)

        right_panel.addWidget(self.save_btn)
        right_panel.addWidget(self.clear_history_btn)

        root.addLayout(left_panel, 3)
        root.addLayout(right_panel, 1)

        self.setLayout(root)

    # ================= FUNCTIONS =================

    def translate_text(self):
        text = self.input_text.toPlainText()

        source = self.source_lang.currentData()
        target = self.target_lang.currentData()

        result = self.engine.translate_text(text, source, target)

        self.output_text.setPlainText(result)
        self.refresh_history()

    def swap_languages(self):
        i = self.source_lang.currentIndex()
        j = self.target_lang.currentIndex()
        self.source_lang.setCurrentIndex(j)
        self.target_lang.setCurrentIndex(i)

    def copy_text(self):
        QApplication.clipboard().setText(self.output_text.toPlainText())

    # ================= SAFE SPEECH =================
    def speak_text(self):
        if not self.speaker:
            return

        text = self.output_text.toPlainText().strip()

        if not text or not self.voice_enabled:
            return

        threading.Thread(target=self._speak_worker, args=(text,), daemon=True).start()

    def _speak_worker(self, text):
        if self.is_speaking:
            return

        self.is_speaking = True
        try:
            self.speaker.stop()
            self.speaker.say(text)
            self.speaker.runAndWait()
        except Exception as e:
            print("Voice Error:", e)
        finally:
            self.is_speaking = False

    def toggle_voice(self):
        self.voice_enabled = not self.voice_enabled

        if self.voice_enabled:
            self.voice_toggle_btn.setText("🔊 Voice ON")
        else:
            self.voice_toggle_btn.setText("🔇 Voice OFF")
            if self.speaker:
                self.speaker.stop()

    def update_word_count(self):
        text = self.input_text.toPlainText()
        count = len(text.split()) if text.strip() else 0
        self.word_label.setText(f"Words: {count}")

    # ================= HISTORY =================

    def refresh_history(self):
        self.history_list.clear()
        for item in self.engine.get_history():
            self.history_list.addItem(
                f"{item['time']} | {item['source']} → {item['target']}"
            )

    def save_history(self):
        with open("translation_history.txt", "w", encoding="utf-8") as f:
            for item in self.engine.get_history():
                f.write(str(item) + "\n")

    def clear_history(self):
        self.engine.clear_history()
        self.history_list.clear()