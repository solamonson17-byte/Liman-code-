import unittest

from model_gateway import (
    ModelNotConfigured,
    get_model_settings,
)


class ModelSettingsTests(unittest.TestCase):
    def test_uses_shared_server_model_when_version_override_missing(self):
        settings = get_model_settings(
            "2.6",
            {
                "LIMAN_MODEL_BASE_URL": "http://model.internal/v1/",
                "LIMAN_MODEL_NAME": "liman-base",
                "LIMAN_MODEL_TOKEN": "",
            },
        )
        self.assertEqual(
            settings,
            ("http://model.internal/v1", "liman-base", ""),
        )

    def test_uses_version_specific_model_override(self):
        settings = get_model_settings(
            "142.45",
            {
                "LIMAN_MODEL_BASE_URL": "http://model.internal/v1",
                "LIMAN_MODEL_NAME": "shared-model",
                "LIMAN_MODEL_142": "premium-model",
            },
        )
        self.assertEqual(settings[1], "premium-model")

    def test_missing_server_configuration_is_explicit(self):
        with self.assertRaises(ModelNotConfigured):
            get_model_settings("3.2", {})

    def test_unknown_version_is_rejected(self):
        with self.assertRaises(ValueError):
            get_model_settings("9.9", {})


if __name__ == "__main__":
    unittest.main()
