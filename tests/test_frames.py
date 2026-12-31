"""Exercise the Perfetto query with synthetic rows, never device measurements."""
from pathlib import Path
import sqlite3
import unittest


class FrameQueryTest(unittest.TestCase):
    def test_nearest_rank_and_layer_deduplication(self):
        query = Path(__file__).with_name('frames.sql').read_text()
        db = sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        db.executescript("""
            CREATE TABLE process(upid INTEGER, name TEXT);
            CREATE TABLE actual_frame_timeline_slice(
                upid INTEGER, surface_frame_token INTEGER, dur INTEGER, present_type TEXT
            );
            INSERT INTO process VALUES (1, 'com.mochy.mochymusic.debug'),
                (2, 'com.mochy.mochymusic.debug'), (3, 'other');
        """)
        self.assertEqual(db.execute(query).fetchall(), [])
        rows = [(1, i, i * 1_000_000, 'On-time Present') for i in range(1, 21)]
        rows += [
            (1, 1, 500_000, 'Late Present'), (1, 1, 500_000, 'Late Present'),
            (1, 21, -1, 'Late Present'), (1, 0, 99, 'Late Present'),
            (1, 22, 8_000_000, 'Dropped Frame'), (1, 23, 10_000_000, None),
            (2, 1, 1_250_000, 'Early Present'), (3, 1, 10, 'Late Present'),
        ]
        db.executemany('INSERT INTO actual_frame_timeline_slice VALUES (?,?,?,?)', rows)
        self.assertEqual(db.execute(query).fetchall(), [
            ('com.mochy.mochymusic.debug', 1, 10.0, 19.0, 1, 20),
            ('com.mochy.mochymusic.debug', 2, 1.25, 1.25, 0, 1),
        ])


if __name__ == '__main__':
    unittest.main()
