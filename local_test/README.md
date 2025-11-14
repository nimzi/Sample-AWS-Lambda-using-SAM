# Local OpenAI API Test Application

A simple Python application to test the OpenAI API key locally, either from AWS Secrets Manager or an environment variable.

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure AWS credentials** (if using Secrets Manager):
   ```bash
   aws configure
   ```

## Usage

### Option 1: Pass API key directly (Recommended for testing)

Pass the API key as a command-line argument:
```bash
python test_openai.py --api-key 'your-api-key-here'
```

Or with a custom question:
```bash
python test_openai.py --api-key 'your-api-key-here' "What is 123 + 456?"
```

### Option 2: Use API key from environment variable

Set the API key as an environment variable:
```bash
export OPENAI_API_KEY='your-api-key-here'
python test_openai.py
```

### Option 3: Use API key from AWS Secrets Manager

The script will automatically try to retrieve the key from Secrets Manager:
```bash
python test_openai.py
```

### Custom Questions

You can pass a custom question as a command line argument:
```bash
python test_openai.py "What is 123 + 456?"
python test_openai.py --api-key 'your-key' "Calculate 15 to the power of 3"
```

## Examples

```bash
# Default question (17 times 43)
python test_openai.py

# Custom arithmetic question
python test_openai.py "What is 25 multiplied by 37?"

# More complex question
python test_openai.py "What is the square root of 144?"
```

