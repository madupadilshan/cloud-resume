"""
Unit tests for the Visitor Counter Lambda function
"""

import unittest
import json
from unittest.mock import patch, MagicMock

# Import the lambda function
import lambda_function


class TestVisitorCounter(unittest.TestCase):
    """Test cases for visitor counter Lambda function"""
    
    @patch('lambda_function.table')
    def test_lambda_handler_success(self, mock_table):
        """Test successful visitor count increment"""
        
        # Mock DynamoDB response
        mock_table.update_item.return_value = {
            'Attributes': {
                'visit_count': 42
            }
        }
        
        # Call the handler
        event = {}
        context = {}
        response = lambda_function.lambda_handler(event, context)
        
        # Assert response
        self.assertEqual(response['statusCode'], 200)
        
        body = json.loads(response['body'])
        self.assertEqual(body['visitor_count'], 42)
        self.assertEqual(body['message'], 'Visitor count updated successfully')
        
        # Assert CORS headers
        self.assertEqual(response['headers']['Access-Control-Allow-Origin'], '*')
    
    @patch('lambda_function.table')
    def test_lambda_handler_error(self, mock_table):
        """Test error handling in Lambda function"""
        
        # Mock DynamoDB error
        mock_table.update_item.side_effect = Exception('DynamoDB Error')
        
        # Call the handler
        event = {}
        context = {}
        response = lambda_function.lambda_handler(event, context)
        
        # Assert error response
        self.assertEqual(response['statusCode'], 500)
        
        body = json.loads(response['body'])
        self.assertIn('error', body)
    
    @patch('lambda_function.table')
    def test_get_visitor_count_success(self, mock_table):
        """Test getting visitor count without increment"""
        
        # Mock DynamoDB response
        mock_table.get_item.return_value = {
            'Item': {
                'id': 'visitor_count',
                'visit_count': 100
            }
        }
        
        # Call the handler
        event = {}
        context = {}
        response = lambda_function.get_visitor_count(event, context)
        
        # Assert response
        self.assertEqual(response['statusCode'], 200)
        
        body = json.loads(response['body'])
        self.assertEqual(body['visitor_count'], 100)
    
    @patch('lambda_function.table')
    def test_get_visitor_count_empty(self, mock_table):
        """Test getting visitor count when table is empty"""
        
        # Mock empty DynamoDB response
        mock_table.get_item.return_value = {}
        
        # Call the handler
        event = {}
        context = {}
        response = lambda_function.get_visitor_count(event, context)
        
        # Assert response
        self.assertEqual(response['statusCode'], 200)
        
        body = json.loads(response['body'])
        self.assertEqual(body['visitor_count'], 0)


if __name__ == '__main__':
    unittest.main()
