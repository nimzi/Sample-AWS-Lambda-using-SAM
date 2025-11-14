# AWS Lambda Function with SAM

A simple AWS Lambda function deployed using AWS SAM (Serverless Application Model). 
SAM drastically simplifies deployment and management of lambdas.

## Prerequisites

1. **AWS CLI** installed and configured
   ```bash
   aws configure
   ```

2. **AWS SAM CLI** [installed](https://github.com/aws/aws-sam-cli)
   
3. **Docker** (required for SAM build)

## Project Structure

```
.
├── hello_world/
│   └── app.py          # Lambda function code
├── template.yaml       # SAM template
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Local Testing

Build the application:
```bash
sam build
```

Test the function locally:
```bash
sam local invoke HelloWorldFunction
```

Test with event data:
```bash
sam local invoke HelloWorldFunction -e event.json
```

Start local API Gateway:
```bash
sam local start-api
# Then visit http://localhost:3000/hello
```

## Deployment

1. **Build the application:**
   ```bash
   sam build
   ```

2. **Deploy to AWS:**
   ```bash
   sam deploy --guided
   ```
   
   The `--guided` flag will prompt you for:
   - Stack name (e.g., `hello-world-lambda`)
   - AWS Region (e.g., `us-east-1`)
   - Confirm changes before deploy
   - Allow SAM CLI IAM role creation
   - Disable rollback
   - Save arguments to configuration file

3. **After first deployment**, you can use:
   ```bash
   sam deploy
   ```

## Testing the Deployed Function

After deployment, SAM will output the API Gateway URL. You can test it with:

```bash
curl <API_GATEWAY_URL>
```

Or test with a question to OpenAI:
```bash
curl -s "<API_GATEWAY_URL>/hello?question=What%20is%20123%20plus%20456?" | python3 -m json.tool
```

## Cleanup

To delete the stack and all resources:
```bash
sam delete
```

## Customization

- Edit `hello_world/app.py` to modify the Lambda function logic
- Edit `template.yaml` to change configuration (memory, timeout, etc.)
- Add dependencies to `requirements.txt` if needed

