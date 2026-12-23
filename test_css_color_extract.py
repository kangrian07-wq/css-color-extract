import unittest
from css_color_extract import extract

CSS = """
/* brand #ff0000 in a comment must not count */
body { color: #333; background: #FFFFFF; }
a { color: #333333; border-color: rgb(10, 20, 30); }
.btn { background: hsl(210, 50%, 40%); color: white; }
"""
class TestExtract(unittest.TestCase):
    def test_hex_normalized_and_counted(self):
        c = extract(CSS)
        self.assertEqual(c["#333333"], 2)
        self.assertEqual(c["#ffffff"], 1)
        self.assertNotIn("#ff0000", c)
    def test_function_and_named(self):
        c = extract(CSS)
        self.assertEqual(c["rgb(10,20,30)"], 1)
        self.assertEqual(c["hsl(210,50%,40%)"], 1)
        self.assertEqual(c["white"], 1)
    def test_empty(self):
        self.assertEqual(sum(extract("p { margin: 0; }").values()), 0)

if __name__ == "__main__":
    unittest.main()
