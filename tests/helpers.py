import os
import tempfile
import unittest

import database


class TempDatabaseTest(unittest.TestCase):
    """Base class: every test gets its own empty database file.

    This keeps tests away from your real expenses.db.
    """

    def setUp(self):
        handle, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(handle)
        self.real_db_file = database.DB_FILE
        database.DB_FILE = self.db_path  # point the app at the temp file
        database.init_db()

    def tearDown(self):
        database.DB_FILE = self.real_db_file
        os.remove(self.db_path)
