import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the worker directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

# Mock the IPFS client to avoid connection issues during testing
import main
main.ipfs_client = MagicMock()

from main import evaluate_submission, calculate_final_score

class TestEvaluationWorker(unittest.TestCase):
    
    def test_calculate_final_score(self):
        """Test the final score calculation with different weights."""
        # Test case 1: All perfect scores
        score = calculate_final_score(100.0, 100.0, 100.0)
        self.assertEqual(score, 100.0)
        
        # Test case 2: Mixed scores
        score = calculate_final_score(80.0, 90.0, 70.0)
        expected = (80.0 * 0.6) + (90.0 * 0.2) + (70.0 * 0.2)
        self.assertEqual(score, expected)
        
        # Test case 3: Low scores
        score = calculate_final_score(50.0, 60.0, 40.0)
        expected = (50.0 * 0.6) + (60.0 * 0.2) + (40.0 * 0.2)
        self.assertEqual(score, expected)
    
    @patch('main.run_unit_tests')
    @patch('main.run_static_analysis')
    @patch('main.run_llm_review')
    @patch('main.run_plagiarism_check')
    @patch('main.upload_certificate_to_ipfs')
    def test_evaluate_submission_success(self, mock_upload, mock_plagiarism, mock_llm, mock_static, mock_tests):
        """Test successful submission evaluation."""
        # Mock return values
        mock_tests.return_value = (85.0, ["Test 1 passed", "Test 2 passed"])
        mock_static.return_value = "No issues found"
        mock_llm.return_value = (90.0, "Good code structure")
        mock_plagiarism.return_value = 100.0
        mock_upload.return_value = "QmCertificateCID123"
        
        # Test data
        submission_data = {
            "id": 123,
            "code": "print('Hello World')",
            "user_wallet": "0x123456789"
        }
        
        # Run evaluation
        result = evaluate_submission(submission_data)
        
        # Assertions
        self.assertEqual(result["submission_id"], 123)
        self.assertEqual(result["correctness_score"], 85.0)
        self.assertEqual(result["style_score"], 90.0)
        self.assertEqual(result["originality_score"], 100.0)
        self.assertEqual(result["certificate_cid"], "QmCertificateCID123")
        
        # Check final score calculation
        expected_final = (85.0 * 0.6) + (90.0 * 0.2) + (100.0 * 0.2)
        self.assertEqual(result["final_score"], expected_final)
        
        # Verify mocks were called
        mock_tests.assert_called_once_with(submission_data)
        mock_static.assert_called_once_with(submission_data)
        mock_llm.assert_called_once_with(submission_data)
        mock_plagiarism.assert_called_once_with(submission_data)
    
    @patch('main.run_unit_tests')
    def test_evaluate_submission_failure(self, mock_tests):
        """Test submission evaluation with failure."""
        # Mock a failure in unit tests
        mock_tests.side_effect = Exception("Test environment error")
        
        # Test data
        submission_data = {
            "id": 456,
            "code": "invalid code",
            "user_wallet": "0x987654321"
        }
        
        # Run evaluation
        result = evaluate_submission(submission_data)
        
        # Assertions
        self.assertEqual(result["submission_id"], 456)
        self.assertIn("error", result)
        self.assertEqual(result["final_score"], 0)

if __name__ == '__main__':
    unittest.main()