import unittest
from hashTable import HashTable

class HashTableTests(unittest.TestCase):
        
    #1.1 make hash for element
    def test_hash(self):
        h = HashTable(5, 3) 
        self.assertEqual(h.hash_fun('3'), 1)
    
    #1.2 seek slot for hash table
    def test_seek_hash(self):
        h = HashTable(5, 3) 
        self.assertEqual(h.hash_fun('3'), 1)


if __name__ == '__main__':
    unittest.main()
