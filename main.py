# main.py
# Entry point for AI Language Translator App

import sys
from PySide6.QtWidgets import QApplication

from ui import TranslatorUI


def main():
    """
    Main function to launch the application.
    """

    # Create application instance
    app = QApplication(sys.argv)

    # Create main window
    window = TranslatorUI()
    window.show()

    # Start application loop
    sys.exit(app.exec())


if __name__ == "__main__":
    main()