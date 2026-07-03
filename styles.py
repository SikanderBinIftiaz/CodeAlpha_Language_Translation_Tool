# styles.py
# Modern UI Style System for AI Language Translator App

class AppStyle:
    """
    Central styling system for the translator app.
    Keeps UI consistent and professional (internship-level design).
    """

    # Main Application Style
    MAIN_STYLE = """
        QWidget {
            background-color: #0f172a;
            color: #e2e8f0;
            font-family: Segoe UI;
            font-size: 14px;
        }
    """

    # Text Input / Output Box
    TEXT_BOX = """
        QTextEdit {
            background-color: #1e293b;
            border: 1px solid #334155;
            border-radius: 10px;
            padding: 10px;
            font-size: 14px;
            color: #f1f5f9;
        }

        QTextEdit:focus {
            border: 1px solid #3b82f6;
        }
    """

    # ComboBox (Language Selector)
    COMBO_BOX = """
        QComboBox {
            background-color: #1e293b;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 6px;
            color: #f1f5f9;
        }

        QComboBox:hover {
            border: 1px solid #3b82f6;
        }

        QComboBox::drop-down {
            border: none;
        }
    """

    # Primary Button (Translate)
    PRIMARY_BUTTON = """
        QPushButton {
            background-color: #2563eb;
            color: white;
            border-radius: 10px;
            padding: 10px;
            font-weight: bold;
        }

        QPushButton:hover {
            background-color: #1d4ed8;
        }

        QPushButton:pressed {
            background-color: #1e40af;
        }
    """

    # Secondary Button (Swap, Copy, Speak)
    SECONDARY_BUTTON = """
        QPushButton {
            background-color: #334155;
            color: #f1f5f9;
            border-radius: 8px;
            padding: 8px;
        }

        QPushButton:hover {
            background-color: #475569;
        }

        QPushButton:pressed {
            background-color: #1e293b;
        }
    """

    # Small Label Style
    LABEL = """
        QLabel {
            color: #94a3b8;
            font-size: 13px;
        }
    """