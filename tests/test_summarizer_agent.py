import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestSummarizerAgent(unittest.TestCase):
    def test_imports(self):
        import summarizer_agent
        self.assertTrue(hasattr(summarizer_agent, 'synthesize_sources'))

if __name__ == '__main__':
    unittest.main()
