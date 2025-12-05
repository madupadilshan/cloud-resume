# Cloud Resume Challenge - AWS Serverless

![AWS](https://img.shields.io/badge/AWS-%23FF9900.svg?style=for-the-badge&logo=amazon-aws&logoColor=white)
![Terraform](https://img.shields.io/badge/terraform-%235835CC.svg?style=for-the-badge&logo=terraform&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![GitHub Actions](https://img.shields.io/badge/github%20actions-%232671E5.svg?style=for-the-badge&logo=githubactions&logoColor=white)

## 🎯 Overview

This project implements the **Cloud Resume Challenge** - a serverless resume website built entirely on AWS, demonstrating DevOps and Cloud Engineering skills.

**Live Website:** [madupadilshancv.me](https://madupadilshancv.me)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                              USERS                                   │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     Cloudflare (DNS)                                 │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    CloudFront (CDN + HTTPS)                          │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
            ┌───────────────────┴───────────────────┐
            │                                       │
            ▼                                       ▼
┌───────────────────────┐               ┌───────────────────────┐
│    S3 Bucket          │               │    API Gateway        │
│  (Static Website)     │               │   (REST API)          │
│  - index.html         │               └───────────┬───────────┘
│  - styles.css         │                           │
│  - script.js          │                           ▼
└───────────────────────┘               ┌───────────────────────┐
                                        │    Lambda Function    │
                                        │    (Python 3.11)      │
                                        └───────────┬───────────┘
                                                    │
                                                    ▼
                                        ┌───────────────────────┐
                                        │    DynamoDB           │
                                        │  (Visitor Counter)    │
                                        └───────────────────────┘
```

## 📁 Project Structure

```
cloud-resume/
├── frontend/
│   ├── index.html          # Resume HTML
│   ├── styles.css          # CSS styling
│   └── script.js           # Visitor counter JS
├── backend/
│   ├── lambda_function.py  # Lambda function code
│   ├── test_lambda.py      # Unit tests
│   └── requirements.txt    # Python dependencies
├── terraform/
│   ├── main.tf             # Provider configuration
│   ├── variables.tf        # Input variables
│   ├── outputs.tf          # Output values
│   ├── s3.tf               # S3 bucket config
│   ├── cloudfront.tf       # CloudFront distribution
│   ├── dynamodb.tf         # DynamoDB table
│   ├── lambda.tf           # Lambda function
│   └── api_gateway.tf      # API Gateway config
├── .github/workflows/
│   ├── frontend-deploy.yml # Frontend CI/CD
│   ├── backend-deploy.yml  # Backend CI/CD
│   └── terraform.yml       # Infrastructure CI/CD
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- [AWS CLI](https://aws.amazon.com/cli/) configured with credentials
- [Terraform](https://www.terraform.io/downloads) >= 1.0.0
- [Python](https://www.python.org/) >= 3.11
- [Git](https://git-scm.com/)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/madupadilshan/cloud-resume.git
cd cloud-resume
```

### 2️⃣ Deploy Infrastructure with Terraform

```bash
cd terraform

# Initialize Terraform
terraform init

# Preview changes
terraform plan

# Apply changes
terraform apply
```

### 3️⃣ Update Frontend with API URL

After deployment, get the API Gateway URL:

```bash
terraform output api_gateway_url
```

Update `frontend/script.js` with your API URL:

```javascript
const API_ENDPOINT = 'https://YOUR_API_GATEWAY_URL/prod/visitor';
```

### 4️⃣ Upload Frontend Files

```bash
aws s3 sync frontend/ s3://YOUR_BUCKET_NAME
```

## 🔧 GitHub Actions Setup

### Required Secrets

Add these secrets to your GitHub repository:

| Secret | Description |
|--------|-------------|
| `AWS_ACCESS_KEY_ID` | AWS IAM Access Key |
| `AWS_SECRET_ACCESS_KEY` | AWS IAM Secret Key |
| `S3_BUCKET_NAME` | S3 bucket name |
| `CLOUDFRONT_DISTRIBUTION_ID` | CloudFront distribution ID |
| `CLOUDFRONT_DOMAIN` | CloudFront domain name |
| `LAMBDA_FUNCTION_NAME` | Lambda function name |

## 💰 Cost Estimation

This project uses AWS Free Tier eligible services:

| Service | Free Tier | Estimated Cost |
|---------|-----------|----------------|
| S3 | 5GB storage | $0.00/month |
| CloudFront | 1TB transfer | $0.00/month |
| Lambda | 1M requests | $0.00/month |
| DynamoDB | 25GB storage | $0.00/month |
| API Gateway | 1M requests | $0.00/month |
| **Total** | | **$0.00/month** |

## 🧪 Testing

### Run Lambda Tests

```bash
cd backend
python -m pytest test_lambda.py -v
```

### Test API Endpoint

```bash
curl -X POST https://YOUR_API_GATEWAY_URL/prod/visitor
```

## 📚 Technologies Used

- **Frontend:** HTML5, CSS3, JavaScript
- **Backend:** Python 3.11, AWS Lambda
- **Database:** Amazon DynamoDB
- **Infrastructure:** Terraform, AWS CloudFormation
- **CI/CD:** GitHub Actions
- **CDN:** Amazon CloudFront
- **DNS:** Cloudflare

## 🏆 Skills Demonstrated

- ✅ Static Website Hosting (S3 + CloudFront)
- ✅ Serverless Computing (Lambda)
- ✅ NoSQL Database (DynamoDB)
- ✅ REST API Design (API Gateway)
- ✅ Infrastructure as Code (Terraform)
- ✅ CI/CD Pipelines (GitHub Actions)
- ✅ DNS Management
- ✅ Security Best Practices (IAM, CORS)

## 👤 Author

**Madupa Dilshan**

- 🌐 Portfolio: [madupadilshan.live](https://madupadilshan.live)
- 💼 LinkedIn: [madupa-dilshan](https://www.linkedin.com/in/madupa-dilshan-3226711b1)
- 🐙 GitHub: [madupadilshan](https://github.com/madupadilshan)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If you found this project helpful, please give it a star!
