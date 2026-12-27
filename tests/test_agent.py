import json, unittest
from unittest.mock import Mock
from agent import answer, Demo, FMC, safe_items
class Tests(unittest.TestCase):
    def test_demo(self):
        result=json.loads(answer("List devices", Demo()))
        self.assertEqual(result["inventory"]["devices"][0]["name"],"branch-fw")
    def test_sanitize(self):
        self.assertEqual(safe_items([{"name":"x","secret":"s"}]),[{"name":"x"}])
    def test_invalid_url(self):
        with self.assertRaises(ValueError): FMC("http://example.com","u","p","00000000-0000-0000-0000-000000000000")
    def test_model(self):
        m=Mock(); m.responses.create.return_value.output_text="one device"
        self.assertEqual(answer("count",Demo(),m),"one device")
        self.assertEqual(m.responses.create.call_count,1)
    def test_reject_blank(self):
        with self.assertRaises(ValueError): answer(" ",Demo())
if __name__=="__main__": unittest.main()
