# Serverless Data Pipeline on AWS

A production-aligned, cost-efficient serverless data pipeline built on AWS to ingest, validate, transform, and monitor real-world datasets using event-driven ETL patterns.

## 🎯 Project Objective

The objective of this project is to design and operate an end-to-end serverless ETL pipeline that:

- Ingests raw datasets from Amazon S3
- Validates basic data quality and structure
- Transforms data using Python-based serverless compute
- Stores processed results back to S3 in optimized format
- Records execution metrics for observability
- Exposes pipeline health through a lightweight monitoring dashboard

## 🏗️ Architecture


### Core Services
- **Storage:** Amazon S3 (raw and processed data layers)
- **Compute:** AWS Lambda (Python 3.10)
- **Orchestration:** AWS Step Functions
- **Metrics Store:** Amazon DynamoDB
- **Monitoring UI:** Streamlit
- **Cost Model:** AWS Free Tier–compatible, pay-per-use

## 📊 Pipeline Flow

CSV Dataset
↓
S3 (Raw Bucket)
↓
Validation Lambda
↓
Step Functions Orchestration
↓
Transformation Lambda (Pandas)
↓
Parquet Output → S3 (Processed Bucket)
↓
Metrics Lambda → DynamoDB
↓
Streamlit Monitoring Dashboard


## 🚀 Key Features

- **Serverless Architecture**  
  No servers or clusters to provision or manage.

- **Event-Driven ETL**  
  Pipeline execution is triggered by data arrival and coordinated through Step Functions.

- **Failure Handling & Retries**  
  Task-level failure capture with execution status persisted for inspection.

- **Operational Metrics**  
  Execution metadata (status, duration, rows processed) stored in DynamoDB.

- **Cost Awareness**  
  Designed to operate entirely within AWS Free Tier constraints for learning and experimentation.

## 📚 Learning Outcomes

This project demonstrates practical experience with:

1. Serverless data engineering patterns on AWS
2. Event-driven pipeline orchestration
3. Dependency management in Lambda-based workloads
4. Basic observability for data pipelines
5. Designing systems with operational trade-offs in mind

## 🛠️ Setup & Execution

Detailed setup instructions, including AWS resource creation and configuration, are provided here:

- [AWS Setup Guide](infrastructure/aws_setup_guide.md)

## 📖 Additional Documentation

- [Architecture Details](docs/architecture.md)
- [Lessons Learned](docs/lessons-learned.md)
- [References & Inspiration](docs/references.md)

## 🙏 Acknowledgments

This project was inspired by:
- DataCamp’s *Building Scalable Data Pipelines* webinar (Ciro Greco)
- AWS documentation and public best practices
- Community-driven data engineering examples

## ⚠️ Notes

This is a hands-on learning project built from first principles to explore serverless data pipeline design. While production-aligned, additional components such as CI/CD, alerting, and stricter IAM policies would be required for deployment in regulated or mission-critical environments.

## 📄 License

MIT License — see the LICENSE file for details.





