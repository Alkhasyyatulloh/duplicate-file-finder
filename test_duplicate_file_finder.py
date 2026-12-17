import pathlib, tempfile, unittest
from duplicate_file_finder import find_duplicates
class T(unittest.TestCase):
    def test_finds_pair(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d)
            (root/"a.txt").write_text("same"); (root/"b.txt").write_text("same")
            (root/"c.txt").write_text("diff!")
            groups=find_duplicates(root)
            self.assertEqual(len(groups),1); self.assertEqual(len(groups[0][2]),2)
if __name__=="__main__": unittest.main()
