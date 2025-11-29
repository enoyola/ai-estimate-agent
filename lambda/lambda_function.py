import json
import boto3
import os

bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')
s3 = boto3.client('s3')

def lambda_handler(event, context):
    try:
        # Parse request
        body = json.loads(event.get('body', '{}'))
        user_query = body.get('query', '')
        
        if not user_query:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
                'body': json.dumps({'error': 'Query is required'})
            }
        
        # Get knowledge base from S3
        bucket_name = os.environ['ESTIMATES_BUCKET']
        response = s3.get_object(Bucket=bucket_name, Key='estimates_data.json')
        estimates_data = json.loads(response['Body'].read())
        
        knowledge_base = estimates_data['knowledge_base_text']
        
        # Create prompt for Claude
        prompt = f"""You are an expert Cloud Architect helping sales teams estimate implementation times for cloud resources.

Here is our historical knowledge base of implementation estimates:

{knowledge_base}

Based on this knowledge base, answer the following question from the sales team:
"{user_query}"

Instructions:
- Provide a clear, direct answer with the estimated time in hours
- If multiple similar resources exist, mention the range and factors that affect timing
- If the exact resource isn't in the knowledge base, find the closest match and explain any differences
- Always mention the complexity level
- Be concise but informative
- If you're not confident, say so and suggest contacting the engineering team

Answer:"""

        # Call Bedrock with Claude 4.5 Sonnet
        request_body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 1000,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.3
        }
        
        # Try this model ID first (Claude Sonnet 4.5)
        # If it doesn't work, try the alternatives below
        response = bedrock.invoke_model(
            modelId='arn:aws:bedrock:us-east-1:134635415966:inference-profile/global.anthropic.claude-sonnet-4-5-20250929-v1:0',  # Try this first
            # modelId='anthropic.claude-3-5-sonnet-20241022-v2:0',  # Alternative 1
            # modelId='anthropic.claude-3-5-sonnet-20240620-v1:0',  # Alternative 2
            body=json.dumps(request_body)
        )
        
        response_body = json.loads(response['body'].read())
        answer = response_body['content'][0]['text']
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'answer': answer,
                'query': user_query
            })
        }
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': str(e)})
        }