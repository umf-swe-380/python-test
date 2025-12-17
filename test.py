import unittest

# Import the functions you want to test
from source import add_numbers, is_prime, count_vowels

class TestFunctions(unittest.TestCase):

   def test_should_be_zero(self):
       expected = 0
       result = add_numbers(10, -10)
       self.assertEqual(result, expected)
  
   # Write here your test cases
  
if __name__ == '__main__':
   unittest.main()
