import unittest
from streamlit.testing.v1 import AppTest
class TestDemoUI(unittest.TestCase):
    def test_default_and_roundtrip(self):
        app = AppTest.from_file("app.py").run()
        self.assertFalse(app.exception)
        self.assertIn("Mock", app.radio[0].value)
        app.chat_input[0].set_value("What is the demo?").run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.chat_message), 2)
        app.button[0].click().run()
        self.assertEqual(len(app.chat_message), 0)
