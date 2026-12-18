import unittest
from xml.etree import ElementTree

from bot import app


class BotTests(unittest.TestCase):
    def test_reply(self):
        with app.test_client() as client:
            for message, expected in [("hello", "How are you"), ("2", "Life is great")]:
                with self.subTest(message=message):
                    response = client.post("/bot", data={"Body": message})
                    self.assertEqual(response.status_code, 200)
                    reply = ElementTree.fromstring(response.data)
                    self.assertIn(expected, "".join(reply.itertext()))
