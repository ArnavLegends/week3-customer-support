import unittest
from core import answer,classify
class Tests(unittest.TestCase):
 def test_order(self): self.assertEqual(answer('track my order')[0],'order status')
 def test_unknown(self): self.assertEqual(answer('xyz')[0],'escalation')
 def test_finance(self): self.assertEqual(classify('invoice tax budget')[0],'Finance')
 def test_empty(self): self.assertEqual(classify('')[0],'Unclassified')
if __name__=='__main__': unittest.main()
