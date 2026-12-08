import csv
import io
import unittest
from datetime import datetime, timedelta, timezone
from bibliocutm.models import Library, Loan
from bibliocutm.reports import active_loans_csv


class OverdueReportTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 7, 12, tzinfo=timezone.utc)
        self.library = Library()
        for name, offset, returned in [('late', -1, None), ('exact', 0, None),
                                       ('future', 1, None), ('returned', -1, self.now)]:
            self.library.loans[name] = Loan(name, 'r1', name, self.now - timedelta(days=14),
                                            self.now + timedelta(seconds=offset), returned)

    def rows(self, now, **kwargs):
        return list(csv.DictReader(io.StringIO(active_loans_csv(self.library, now, **kwargs))))

    def test_default_retains_all_active(self):
        self.assertEqual([r['loan_id'] for r in self.rows(self.now)], ['late', 'exact', 'future'])

    def test_filter_excludes_returned_and_not_due(self):
        rows = self.rows(self.now, overdue_only=True)
        self.assertEqual([r['loan_id'] for r in rows], ['late'])
        self.assertEqual(rows[0]['overdue'], 'True')

    def test_exact_boundary_and_immediately_after(self):
        rows = self.rows(self.now + timedelta(microseconds=1), overdue_only=True)
        self.assertEqual([r['loan_id'] for r in rows], ['late', 'exact'])

    def test_empty_result_keeps_header(self):
        self.assertEqual(self.rows(self.now - timedelta(days=1), overdue_only=True), [])
        self.assertEqual(active_loans_csv(Library(), self.now, True).strip(),
                         'loan_id,reader_id,inventory_id,due_at,overdue')

    def test_default_flags_are_correct(self):
        flags = {row['loan_id']: row['overdue'] for row in self.rows(self.now)}
        self.assertEqual(flags, {'late': 'True', 'exact': 'False', 'future': 'False'})

    def test_export_does_not_mutate_loan_records(self):
        from copy import deepcopy
        before = deepcopy(self.library.loans)
        self.rows(self.now, overdue_only=True)
        self.rows(self.now)
        self.assertEqual(self.library.loans, before)


if __name__ == '__main__':
    unittest.main()
