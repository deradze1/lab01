import unittest
import sqlite3
import bll


class TestDesk(unittest.TestCase):
    def setUp(self):
        self.db = bll.start()
        self.addCleanup(self.db.close)

    def test_cycle(self):
        t = bll.create(self.db, 'Принтер')
        for s in (2, 3):
            bll.change(self.db, t, s)
        self.assertEqual(bll.history(self.db, t), ['Новая','В работе','Закрыта'])

    def test_blank(self):
        self.assertRaises(ValueError, bll.create, self.db, '  ')

    def test_skip(self):
        t = bll.create(self.db, 'Принтер')
        self.assertRaises(ValueError, bll.change, self.db, t, 3)
        self.assertEqual(bll.history(self.db, t), ['Новая'])

    def test_reference(self):
        self.assertRaises(sqlite3.IntegrityError, bll.create, self.db, 'ПК', 99)
