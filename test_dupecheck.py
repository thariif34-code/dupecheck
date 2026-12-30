import tempfile
import unittest
from pathlib import Path
from dupecheck import find_duplicates


class DuplicateTests(unittest.TestCase):
    def test_matches_content_not_just_size(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, data in [('a', b'abc'), ('b', b'abc'), ('c', b'xyz'), ('d', b'longer')]:
                (root / name).write_bytes(data)
            groups, errors = find_duplicates(root)
            self.assertEqual(groups, [[root / 'a', root / 'b']])
            self.assertEqual(errors, [])

    def test_empty_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(find_duplicates(Path(directory)), ([], []))


if __name__ == '__main__':
    unittest.main()
