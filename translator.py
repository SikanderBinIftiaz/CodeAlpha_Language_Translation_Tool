# translator.py
# Premium AI Translation Engine

from deep_translator import GoogleTranslator
from datetime import datetime


class TranslatorEngine:
    def __init__(self):
        self.translator_class = GoogleTranslator
        self.history = []  # store translations in memory

    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        try:
            if not text.strip():
                return "⚠️ Please enter text to translate."

            if source_lang == target_lang:
                return "⚠️ Source and target languages are the same."

            translator = self.translator_class(
                source=source_lang,
                target=target_lang
            )

            result = translator.translate(text)

            # Save to history
            self.save_history(text, result, source_lang, target_lang)

            return result

        except Exception as e:
            return f"❌ Error: {str(e)}"

    def save_history(self, original, translated, source, target):
        self.history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source": source,
            "target": target,
            "original": original,
            "translated": translated
        })

    def get_history(self):
        return self.history

    def clear_history(self):
        self.history.clear()

    def get_supported_languages(self):
        return {
            "Auto Detect": "auto",
            "English": "en",
            "Urdu": "ur",
            "Hindi": "hi",
            "Spanish": "es",
            "French": "fr",
            "German": "de",
            "Chinese": "zh-CN",
            "Arabic": "ar",
            "Russian": "ru",
            "Turkish": "tr"
        }