
import unittest

from config_manager import (
    add_setting,
    update_setting,
    delete_setting,
    view_settings
)


class TestUserConfigurationManager(unittest.TestCase):

    def setUp(self):
        self.settings = {
            "theme": "light",
            "language": "english",
            "notifications": "enabled"
        }

    # ADD SETTING TESTS

    def test_add_new_setting(self):
        result = add_setting(self.settings, ("volume", "high"))

        self.assertEqual(
            result,
            "Setting 'volume' added with value 'high' successfully!"
        )

        self.assertEqual(self.settings["volume"], "high")

    def test_add_existing_setting(self):
        result = add_setting(self.settings, ("theme", "dark"))

        self.assertEqual(
            result,
            "Setting 'theme' already exists! "
            "Cannot add a new setting with this name."
        )

    def test_add_setting_lowercase(self):
        add_setting(self.settings, ("VOLUME", "HIGH"))

        self.assertIn("volume", self.settings)
        self.assertEqual(self.settings["volume"], "high")

    # UPDATE SETTING TESTS

    def test_update_existing_setting(self):
        result = update_setting(self.settings, ("theme", "dark"))

        self.assertEqual(
            result,
            "Setting 'theme' updated to 'dark' successfully!"
        )

        self.assertEqual(self.settings["theme"], "dark")

    def test_update_non_existing_setting(self):
        result = update_setting(self.settings, ("volume", "high"))

        self.assertEqual(
            result,
            "Setting 'volume' does not exist! "
            "Cannot update a non-existing setting."
        )

    def test_update_setting_lowercase(self):
        update_setting(self.settings, ("THEME", "DARK"))

        self.assertEqual(self.settings["theme"], "dark")

    # DELETE SETTING TESTS

    def test_delete_existing_setting(self):
        result = delete_setting(self.settings, "theme")

        self.assertEqual(
            result,
            "Setting 'theme' deleted successfully!"
        )

        self.assertNotIn("theme", self.settings)

    def test_delete_non_existing_setting(self):
        result = delete_setting(self.settings, "volume")

        self.assertEqual(result, "Setting not found!")

    def test_delete_setting_lowercase(self):
        delete_setting(self.settings, "THEME")

        self.assertNotIn("theme", self.settings)

    # VIEW SETTING TESTS

    def test_view_empty_settings(self):
        result = view_settings({})

        self.assertEqual(result, "No settings available.")

    def test_view_non_empty_settings(self):
        result = view_settings(self.settings)

        expected = (
            "Current User Settings:\n"
            "Theme: light\n"
            "Language: english\n"
            "Notifications: enabled\n"
        )

        self.assertEqual(result, expected)

    def test_view_settings_ends_with_newline(self):
        result = view_settings(self.settings)

        self.assertTrue(result.endswith("\n"))

    def test_view_setting_names_capitalized(self):
        result = view_settings({"theme": "dark"})

        self.assertIn("Theme: dark", result)


if __name__ == "__main__":
    unittest.main()
