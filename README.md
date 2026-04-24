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
