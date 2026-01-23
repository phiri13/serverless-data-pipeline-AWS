# Serverless ML Data Pipeline on AWS

A production-style, serverless data and machine learning pipeline built on AWS that ingests raw data, performs validation and transformation, executes batch ML inference, records operational metrics, and exposes system health through a live dashboard.

This project emphasizes **correctness, observability, and deployability** over model complexity.

---

## 🎯 Project Objective

The objective of this project is to design and operate an end-to-end serverless pipeline that:

- Ingests raw datasets from Amazon S3
- Validates data structure and basic quality constraints
- Transforms raw data into analytics-ready formats
- Executes batch machine learning inference at scale
- Persists predictions and metrics for auditability
- Orchestrates all stages reliably using managed AWS services
- Surfaces pipeline and ML performance through a monitoring dashboard

---

## 🏗️ Architecture Overview

The pipeline is fully serverless and event-driven, orchestrated using AWS Step Functions.

### Core AWS Services

- **Storage:** Amazon S3  
  - Raw data layer  
  - Processed data layer  
  - ML prediction outputs (Parquet)

- **Compute:** AWS Lambda (Python 3.11)  
  - Data validation  
  - Data transformation  
  - ML inference  
  - Metrics logging

- **Orchestration:** AWS Step Functions  
  - Validate → Transform → ML Predict → Log Metrics

- **Metrics Store:** Amazon DynamoDB  
  - Execution metadata  
  - ML performance metrics

- **Monitoring UI:** Streamlit  
  - Pipeline health  
  - ML accuracy trends

- **Cost Model:** AWS Free Tier–compatible, pay-per-use

---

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
ML Prediction Lambda
↓
Metrics Lambda → DynamoDB
↓
Streamlit Monitoring Dashboard



---

## 🤖 Machine Learning Component

- **Model type:** Lightweight linear regression (NumPy-based)
- **Features used:**
  - Trip distance
  - Trip duration
  - Pickup hour
- **Inference mode:** Batch prediction via AWS Lambda
- **Metrics recorded:**
  - Mean Absolute Error (MAE)
  - Root Mean Squared Error (RMSE)
  - Average predicted fare
  - Rows processed per run

The model is intentionally simple to ensure:
- Fast cold starts
- Minimal dependency footprint
- Reliable deployment in constrained serverless environments

---

## 🚀 Key Features

- **Fully Serverless Architecture**  
  No servers, clusters, or containers to provision or manage.

- **Event-Driven ETL & ML Inference**  
  Pipeline execution is triggered by data arrival and coordinated through Step Functions.

- **Failure Handling & Status Tracking**  
  Task-level failures are captured, and execution status is persisted for inspection.

- **Operational & ML Metrics**  
  Execution metadata and ML performance metrics are stored in DynamoDB for historical analysis.

- **Cost Awareness**  
  Designed to operate within AWS Free Tier constraints for learning and experimentation.

---

## 📊 Observability & Monitoring

Each pipeline execution records:

- Run ID
- Timestamp
- Source dataset
- Rows processed
- Execution status
- ML performance metrics (MAE, RMSE, average predicted fare)

Metrics are visualized in a Streamlit dashboard, enabling:

- Trend analysis across pipeline runs
- Monitoring of model prediction quality
- Rapid identification of failures or regressions

---

## 📚 Learning Outcomes

This project demonstrates hands-on experience with:

1. Serverless data engineering patterns on AWS  
2. Event-driven pipeline orchestration with Step Functions  
3. Dependency and size constraints in Lambda-based ML workloads  
4. Observability and metrics-driven pipeline monitoring  
5. Designing systems with operational and cost trade-offs in mind  

---

## 🛠️ Setup & Execution

Detailed setup instructions, including AWS resource creation and configuration, are provided here:

- [AWS Setup Guide](infrastructure/aws_setup_guide.md)

---

## 📖 Additional Documentation

- [Architecture Details](docs/architecture.md)
- [Lessons Learned](docs/lessons-learned.md)
- [References & Inspiration](docs/references.md)

---

## ⚠️ Notes
## Machine Learning Component

- **Model**: Lightweight linear regression (optimized for serverless constraints)
- **Performance**: MAE $3.24, RMSE $8.21 on 10K NYC taxi trips
- **Trade-off**: Model simplicity prioritized over accuracy to meet Lambda's 256MB layer limit
- **Production Focus**: Demonstrates ML deployment patterns, not model optimization

---

## 📄 License

MIT License — see the LICENSE file for details.




