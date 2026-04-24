# AWS Secrets Manager Migration Tool 🔐

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![AWS: Secrets Manager](https://img.shields.io/badge/AWS-Secrets%20Manager-orange.svg)](https://aws.amazon.com/secrets-manager/)

A high-performance, CLI-based utility designed to streamline the transition from local `.env` files to **AWS Secrets Manager**. Built for engineering teams looking to implement a "Zero Trust" architecture and eliminate hardcoded credentials.

## 🚀 Why This Tool?

Modern security standards require moving secrets out of codebases and into managed vaults. This tool automates that transition, providing a safe, repeatable, and verifiable migration path.

- **Class-Based Architecture:** Modular and extensible Python design.
- **Safety First:** Built-in `--dry-run` mode to preview changes before they hit AWS.
- **Enterprise Ready:** Uses standard logging and robust error handling for `ResourceExists` conflicts.
- **CLI-Driven:** Fully configurable via command-line arguments.

## 🛠 Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/zainalihashmi/aws-secrets-migrator.git](https://github.com/zainalihashmi/aws-secrets-migrator.git)
   cd aws-secrets-migrator
   ```

2. **Install dependencies:**
Ensure you have Python 3.8+ installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure AWS Credentials:**
Ensure you have the AWS CLI installed and configured with the necessary permissions:
   ```bash
   aws configure
   ```

💻 **Usage**
   
**Basic Migration**
Push your local .env values to a secret named prod/api/backend in the default region:
```bash
python migrate_secrets.py --name prod/api/backend
```

**Dry Run (Recommended)**
Preview the payload in your console without making any actual changes to AWS. This is perfect for verifying your .env parsing:

```bash
python migrate_secrets.py --name prod/api/backend --dry-run
```

**Custom Region & Path**
Specify a custom environment file or a different AWS region:

```bash
python migrate_secrets.py --name staging/app --env .env.staging --region us-west-2
```

🏗 **Project Structure**
   * migrate_secrets.py: Core migration logic and CLI entry point.

   * requirements.txt: Minimal dependencies (boto3, python-dotenv).

   * .gitignore: Pre-configured to prevent accidental leakage of local .env files.

🛡 **Security Note**
This tool interacts with your AWS environment via boto3. To ensure successful execution, the IAM identity (User or Role) executing this script must have the following permissions:

   * secretsmanager:CreateSecret

   * secretsmanager:PutSecretValue

   * secretsmanager:DescribeSecret

👤 **Author**
Zain Ali Hashmi
