import json
import boto3
from botocore.exceptions import ClientError
from openai import OpenAI

# Cache the OpenAI client to avoid recreating it on every invocation
_openai_client = None


def get_openai_client():
    """Get or create OpenAI client using API key from AWS Secrets Manager."""
    global _openai_client
    
    if _openai_client is None:
        # Get secret from AWS Secrets Manager
        secrets_client = boto3.client('secretsmanager', region_name='us-west-1')
        secret_name = 'openai/api_key'
        
        try:
            response = secrets_client.get_secret_value(SecretId=secret_name)
            api_key = response['SecretString']
            
            # Initialize OpenAI client with the API key
            _openai_client = OpenAI(api_key=api_key)
        except ClientError as e:
            error_code = e.response['Error']['Code']
            if error_code == 'ResourceNotFoundException':
                raise Exception(f"Secret '{secret_name}' not found in Secrets Manager")
            else:
                raise Exception(f"Failed to retrieve OpenAI API key from Secrets Manager: {error_code} - {str(e)}")
        except Exception as e:
            raise Exception(f"Failed to retrieve OpenAI API key from Secrets Manager: {str(e)}")
    
    return _openai_client


def lambda_handler(event, context):
    """
    A Lambda function that can ask OpenAI arithmetic questions.
    
    Args:
        event: Lambda event data (API Gateway event)
        context: Lambda context object
    
    Returns:
        dict: Response with statusCode and body
    """
    # Extract query parameters from API Gateway event
    query_params = event.get('queryStringParameters') or {}
    question = query_params.get('question', '')
    
    # Get OpenAI client (will retrieve secret on first call)
    openai_available = False
    error_message = None
    openai_response = None
    
    try:
        client = get_openai_client()
        openai_available = True
        
        # If a question is provided, ask OpenAI
        if question:
            try:
                print(f"Calling OpenAI with question: {question}")
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant that solves arithmetic problems. Provide clear, concise answers."},
                        {"role": "user", "content": question}
                    ],
                    temperature=0.3,
                    timeout=20.0
                )
                openai_response = response.choices[0].message.content
                print(f"OpenAI response received: {openai_response[:100]}...")
            except Exception as e:
                error_message = f"Failed to get OpenAI response: {str(e)}"
                print(f"Error calling OpenAI: {error_message}")
                import traceback
                print(traceback.format_exc())
    except Exception as e:
        error_message = str(e)
        # Log the error but don't fail the function
        print(f"Warning: Could not initialize OpenAI client: {error_message}")
    
    # Build response
    response_body = {
        'question': question if question else 'No question provided',
        'openai_available': openai_available
    }
    
    if openai_response:
        response_body['answer'] = openai_response
    elif error_message:
        response_body['error'] = error_message
    
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json'
        },
        'body': json.dumps(response_body)
    }

