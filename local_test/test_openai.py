#!/usr/bin/env python3
"""
Local test application to test OpenAI API key.
Can retrieve the key from AWS Secrets Manager or use an environment variable.
"""

import os
import sys
import boto3
from botocore.exceptions import ClientError
from openai import OpenAI


def get_api_key_from_secrets_manager():
    """Retrieve OpenAI API key from AWS Secrets Manager."""
    try:
        secrets_client = boto3.client('secretsmanager', region_name='us-west-1')
        secret_name = 'openai/api_key'
        
        response = secrets_client.get_secret_value(SecretId=secret_name)
        return response['SecretString']
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'ResourceNotFoundException':
            print(f"Error: Secret '{secret_name}' not found in Secrets Manager")
        else:
            print(f"Error retrieving secret: {error_code} - {str(e)}")
        return None
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def get_api_key(provided_key=None):
    """Get API key from provided key, environment variable, or AWS Secrets Manager."""
    # First, try provided key (from command line)
    if provided_key:
        print("Using API key provided as command-line argument")
        return provided_key
    
    # Second, try environment variable
    api_key = os.getenv('OPENAI_API_KEY')
    
    if api_key:
        print("Using API key from OPENAI_API_KEY environment variable")
        return api_key
    
    # If not in environment, try AWS Secrets Manager
    print("Attempting to retrieve API key from AWS Secrets Manager...")
    api_key = get_api_key_from_secrets_manager()
    
    if api_key:
        print("Successfully retrieved API key from Secrets Manager")
        return api_key
    
    print("\nError: Could not retrieve API key.")
    print("Please either:")
    print("  1. Pass it as argument: python test_openai.py --api-key 'your-key'")
    print("  2. Set OPENAI_API_KEY environment variable: export OPENAI_API_KEY='your-key'")
    print("  3. Ensure AWS credentials are configured and the secret 'openai/api_key' exists")
    return None


def test_openai(question="What is 17 times 43?", api_key=None):
    """Test OpenAI API with an arithmetic question."""
    api_key = get_api_key(api_key)
    
    if not api_key:
        sys.exit(1)
    
    print(f"\nTesting OpenAI API with question: {question}")
    print("-" * 60)
    
    try:
        client = OpenAI(api_key=api_key)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant that solves arithmetic problems. Provide clear, concise answers."
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.3,
            timeout=20.0
        )
        
        answer = response.choices[0].message.content
        
        print(f"Question: {question}")
        print(f"Answer: {answer}")
        print("-" * 60)
        print("✓ OpenAI API test successful!")
        
        return answer
        
    except Exception as e:
        print(f"\n✗ Error calling OpenAI API: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    # Parse command line arguments
    api_key = None
    question = "What is 17 times 43?"
    
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg in ['--api-key', '-k']:
            if i + 1 < len(sys.argv):
                api_key = sys.argv[i + 1]
                i += 2
            else:
                print("Error: --api-key requires a value")
                sys.exit(1)
        elif arg.startswith('--api-key='):
            api_key = arg.split('=', 1)[1]
            i += 1
        elif not arg.startswith('-'):
            # Treat as question if it's not a flag
            question = arg
            i += 1
        else:
            i += 1
    
    test_openai(question, api_key)

