import unittest
from retry_demo import retry, TransientError
class RetryTest(unittest.TestCase):
    def test_recovery(self):
        calls=[]; delays=[]
        def fn():
            calls.append(1)
            if len(calls)<3: raise TransientError()
            return 'ok'
        self.assertEqual(retry(fn,sleep=delays.append),'ok')
        self.assertEqual(delays,[.25,.5])
    def test_no_retry_permanent(self):
        delays=[]
        def fn(): raise ValueError('permanent')
        with self.assertRaises(ValueError): retry(fn,sleep=delays.append)
        self.assertEqual(delays,[])
    def test_exhausted(self):
        def fn(): raise TransientError()
        with self.assertRaises(TransientError): retry(fn,attempts=2,sleep=lambda _:None)
