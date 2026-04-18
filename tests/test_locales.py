import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCALES_DIR = ROOT / "locales"


def flatten_keys(value, prefix=""):
    if isinstance(value, dict):
        keys = set()
        for key, child in value.items():
            next_prefix = f"{prefix}.{key}" if prefix else key
            keys.add(next_prefix)
            keys |= flatten_keys(child, next_prefix)
        return keys
    if isinstance(value, list):
        keys = {f"{prefix}[]"}
        if value:
            keys |= flatten_keys(value[0], f"{prefix}[]")
        return keys
    return set()


class LocaleStructureTest(unittest.TestCase):
    def load_locale(self, name):
        with (LOCALES_DIR / f"{name}.json").open("r", encoding="utf-8") as handle:
            return json.load(handle)

    def test_all_locales_match_english_key_structure(self):
        english_keys = flatten_keys(self.load_locale("en"))
        locale_names = sorted(path.stem for path in LOCALES_DIR.glob("*.json") if path.stem != "en")

        for locale_name in locale_names:
            with self.subTest(locale=locale_name):
                locale_keys = flatten_keys(self.load_locale(locale_name))
                self.assertEqual(english_keys, locale_keys)


if __name__ == "__main__":
    unittest.main()
