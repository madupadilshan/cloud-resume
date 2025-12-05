"""
Cloud Resume Challenge - Visitor Counter Lambda Function
AWS Lambda function to handle visitor counting with DynamoDB
Author: Madupa Dilshan
"""

import json
import boto3
from decimal import Decimal

# Initialize DynamoDB client
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('cloud-resume-visitor-counter')

def lambda_handler(event, context):
    """
    Lambda handler function for visitor counter.
    Increments the visitor count and returns the updated value.
    """
    
    try:
        # Update visitor count atomically using DynamoDB's atomic counter
        response = table.update_item(
            Key={
                'id': 'visitor_count'
            },
            UpdateExpression='SET visit_count = if_not_exists(visit_count, :start) + :inc',
            ExpressionAttributeValues={
                ':inc': 1,
                ':start': 0
            },
            ReturnValues='UPDATED_NEW'
        )
        
        # Get the updated count
        visitor_count = int(response['Attributes']['visit_count'])
        
        # Return success response with CORS headers
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST,GET'
            },
            'body': json.dumps({
                'visitor_count': visitor_count,
                'message': 'Visitor count updated successfully'
            })
        }
        
    except Exception as e:
        print(f"Error updating visitor count: {str(e)}")
        
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST,GET'
            },
            'body': json.dumps({
                'error': 'Failed to update visitor count',
                'message': str(e)
            })
        }


def get_visitor_count(event, context):
    """
    Alternative handler to just get the current count without incrementing.
    """
    
    try:
        response = table.get_item(
            Key={
                'id': 'visitor_count'
            }
        )
        
        if 'Item' in response:
            visitor_count = int(response['Item']['visit_count'])
        else:
            visitor_count = 0
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'OPTIONS,POST,GET'
            },
            'body': json.dumps({
                'visitor_count': visitor_count
            })
        }
        
    except Exception as e:
        print(f"Error getting visitor count: {str(e)}")
        
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': 'Failed to get visitor count',
                'message': str(e)
            })
        }
