import unittest

from module_03_ci_culture_beginning.homework.hw2.decrypt import decrypt

# class TestDecrypt(unittest.TestCase):
#     def test_decrypt(self):
#         self.assertTrue(decrypt("абра-кадабра.") == "абра-кадабра")
#         self.assertTrue(decrypt("абраа..-кадабра") == "абра-кадабра")
#         self.assertTrue(decrypt("абраа..-.кадабра") == "абра-кадабра")
#         self.assertTrue(decrypt("абра--..кадабра") == "абра-кадабра")
#         self.assertTrue(decrypt("абрау...-кадабра") == "абра-кадабра")
#         self.assertTrue(decrypt("абра........") == "")
#         self.assertTrue(decrypt("абр......а.") == "а")
#         self.assertTrue(decrypt("1..2.3") == "23")
#         self.assertTrue(decrypt(".") == "")
#         self.assertTrue(decrypt(".............") == "")
#

class TestDecryptor(unittest.TestCase):


    def setUp(self):

        # Словарь для хранения тестовых случаев

        self.test_cases = {

            "no_dots": [

                ("абра-кадабра", "абра-кадабра"),

            ],

            "single_dot": [

                ("абраа..-кадабра", "абра-кадабра"),

                ("абраа..-.кадабра", "абра-кадабра"),

                ("абра--..кадабра", "абра-кадабра"),

                ("абрау...-кадабра", "абра-кадабра"),

            ],

            "multiple_dots": [

                ("абра........", ""),

                ("абр......a.", "a"),

                ("1..2.3", "23"),

                (".", ""),

                ("1.......................", ""),

            ]

        }


    def test_no_dots(self):

        for input_text, expected in self.test_cases["no_dots"]:

            with self.subTest(input_text=input_text):

                self.assertEqual(decrypt(input_text), expected)


    def test_single_dot(self):

        for input_text, expected in self.test_cases["single_dot"]:

            with self.subTest(input_text=input_text):

                self.assertEqual(decrypt(input_text), expected)


    def test_multiple_dots(self):

        for input_text, expected in self.test_cases["multiple_dots"]:

            with self.subTest(input_text=input_text):

                self.assertEqual(decrypt(input_text), expected)
