import hashlib
import random
import tempfile
import unittest
from pathlib import Path
from tetravy.core import Minefield, Memory, file_sha256, city_time, CITIES

class CoreTests(unittest.TestCase):
    def test_known_digest(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/"sample"
            p.write_bytes(b"abc")
            self.assertEqual(file_sha256(p), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    def test_streamed_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/"sample"
            data=b"x"*1100000; p.write_bytes(data)
            self.assertEqual(file_sha256(p),hashlib.sha256(data).hexdigest())
    def test_memory_roundtrip_and_clear(self):
        with tempfile.TemporaryDirectory() as directory:
            m=Memory(Path(directory)/"nested"/"notes.json")
            self.assertEqual(m.load(),"")
            m.save("Test — review")
            self.assertEqual(m.load(),"Test — review")
            m.save("Updated")
            self.assertEqual(m.load(),"Updated")
            m.clear()
            self.assertEqual(m.load(),"")
    def test_bad_memory(self):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/"notes.json"; p.write_text('{"notes":3}')
            with self.assertRaises(ValueError):Memory(p).load()
    def test_first_cell_safe(self):
        f=Minefield(rng=random.Random(3));f.reveal((0,0))
        self.assertNotIn((0,0),f.mines);self.assertEqual(len(f.mines),10)
    def test_flag(self):
        f=Minefield();f.flag((0,0));f.reveal((0,0));self.assertIsNone(f.mines)
        f.flag((0,0));f.reveal((0,0));self.assertIsNotNone(f.mines)
    def test_win(self):
        f=Minefield(2,1,random.Random(0));f.reveal((0,0))
        for r in range(2):
            for c in range(2):
                if (r,c) not in f.mines:f.reveal((r,c))
        self.assertEqual(f.state,"won")
    def test_loss(self):
        f=Minefield(rng=random.Random(11));f.reveal((0,0));f.reveal(next(iter(f.mines)))
        self.assertEqual(f.state,"lost")
    def test_city_times(self):
        for c in CITIES:self.assertTrue(city_time(c))

if __name__=="__main__":unittest.main()
