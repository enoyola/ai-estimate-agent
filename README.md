# 🚀 Implementation Estimates AI Agent

An AI-powered web application that provides instant cloud resource deployment time estimates using AWS Bedrock (Claude) and a custom knowledge base using RAG (Retrieval-Augmented Generation).

## What Does This Project Do?

This project helps sales and engineering teams quickly estimate implementation times for cloud resources across AWS, Azure, and GCP. Users ask natural language questions like "How long to deploy PostgreSQL on AWS?" and receive AI-generated estimates based on historical data.

### Key Features

- **AI-Powered Estimates**: Uses AWS Bedrock with Claude 4.5 Sonnet to provide intelligent responses
- **Knowledge Base**: Maintains a database of 14+ cloud resource deployment estimates
- **Multi-Cloud Support**: Covers AWS, Azure, and GCP resources
- **Simple Web Interface**: Clean, responsive UI for easy querying
- **Serverless Architecture**: Built on AWS Lambda and API Gateway for scalability

## Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐      ┌──────────┐
│   Website   │─────▶│ API Gateway  │─────▶│   Lambda    │─────▶│ Bedrock  │
│  (Static)   │      │              │      │  Function   │      │ (Claude) │
└─────────────┘      └──────────────┘      └─────────────┘      └──────────┘
                                                   │
                                                   ▼
                                            ┌─────────────┐
                                            │  S3 Bucket  │
                                            │ (Knowledge) │
                                            └─────────────┘
```

## Project Structure

```
.
├── website/
│   └── index.html              # Frontend web interface
├── lambda/
│   └── lambda_function.py      # AWS Lambda handler
├── iam-policies/
│   ├── BedrockAndS3Access.json # IAM policy for Lambda
│   └── AWSLambdaBasicExecutionRole.json
├── excel_converter.py          # Converts Excel data to JSON
├── estimates.xlsx              # Source data (cloud resource estimates)
└── estimates_data.json         # Generated knowledge base
```

## How It Works

1. **Data Management**: Cloud resource estimates are maintained in `estimates.xlsx`
2. **Data Conversion**: Run `excel_converter.py` to convert Excel data to JSON format
3. **Knowledge Base**: The JSON file is uploaded to S3 and used as the AI's knowledge base
4. **User Query**: Users ask questions through the web interface
5. **AI Processing**: Lambda function retrieves the knowledge base and queries Claude via Bedrock
6. **Response**: AI provides contextual estimates based on historical data

## Setup & Deployment

### Prerequisites

- Python 3.x
- AWS Account with:
  - Bedrock access (Claude model enabled)
  - Lambda function
  - API Gateway
  - S3 bucket
  - Appropriate IAM roles

### Local Development

1. **Convert Excel data to JSON**:
   ```bash
   pip3 install pandas openpyxl
   python3 excel_converter.py
   ```

2. **Upload knowledge base to S3**:
   ```bash
   aws s3 cp estimates_data.json s3://your-bucket-name/
   ```

3. **Deploy Lambda function**:
   - Upload `lambda/lambda_function.py` to AWS Lambda
   - Set environment variable: `ESTIMATES_BUCKET=your-bucket-name`
   - Attach IAM policies from `iam-policies/` directory

4. **Configure API Gateway**:
   - Create REST API endpoint
   - Connect to Lambda function
   - Enable CORS

5. **Deploy Website**:
   - Update `API_ENDPOINT` in `website/index.html`
   - Host on S3, CloudFront, or any static hosting service

## Usage

### Adding New Estimates

1. Edit `estimates.xlsx` with new cloud resource data
2. Run `python3 excel_converter.py`
3. Upload the new `estimates_data.json` to S3
4. The AI will immediately use the updated knowledge base

### Example Queries

- "How long to deploy PostgreSQL on AWS?"
- "What is the implementation time for a Kubernetes cluster on Azure?"
- "Compare deployment time for MySQL on AWS vs Azure"
- "How much time for a Redis cache on GCP?"

## Technologies Used

- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **Backend**: AWS Lambda (Python 3.x)
- **AI**: AWS Bedrock (Claude 4.5 Sonnet)
- **Storage**: AWS S3
- **API**: AWS API Gateway
- **Data Processing**: Pandas

## IAM Permissions

The Lambda function requires:
- S3 read access to the knowledge base bucket
- Bedrock invoke model permissions
- CloudWatch Logs for monitoring

See `iam-policies/` directory for complete policy definitions.

## License

This project is for internal use.
