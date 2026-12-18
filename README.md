# payshield-modernization
Cloud-native payment platform modernization project featuring AWS architecture, Apache Spark streaming design, Medallion Architecture, FastAPI prototypes, data modeling, security, and deployment strategies.  Tech Stack  AWS, Apache Spark, Kafka, Python, FastAPI, Pydantic, Pytest, Data Lakehouse, DevSecOps.

# PayShield Modernization

## Project Overview

PayShield Modernization is a cloud-based payment platform modernization project focused on real-time payment processing, fraud analytics, scalable data engineering, and secure API development.

The project designs a migration from legacy banking infrastructure to an AWS-based streaming and Medallion Lakehouse architecture.

## Key Features

- AWS Cloud Architecture Design
- Apache Spark Structured Streaming
- Kafka-based Event Streaming
- Bronze, Silver, and Gold Medallion Architecture
- Data Modeling and Historical Risk Analysis
- FastAPI Payment Analytics Prototype
- Pydantic Data Validation
- Security and DevSecOps Planning
- Deployment and Migration Strategy
- Architecture Decision Records (ADR)

## Tech Stack

- **Programming:** Python, SQL
- **Data Engineering:** Apache Spark, Kafka
- **Cloud:** AWS
- **API:** FastAPI, Pydantic
- **Testing:** Pytest
- **Architecture:** Data Lakehouse, Medallion Architecture, Star Schema

## Project Structure

```text
MILESTONE3_DA/
├── Task1/       # Cloud architecture and modernization design
├── Task2/       # Physical data modeling
├── Task3/       # Spark and data engineering strategy
├── Task4/       # FastAPI prototype and schema tests
├── Task5/       # Deployment and migration strategy
├── Task6/       # Security and DevSecOps design
└── Task7/       # Architecture decision records
```

## API Prototype

The FastAPI prototype provides a payment summary endpoint using mock data.

### Run Locally

Navigate to the `Task4` folder and install dependencies.

```powershell
python -m pip install fastapi uvicorn pytest httpx
python -m uvicorn app:app --reload
```

### API Documentation

Open in your browser

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/analytics/payment-summary?period=2026-09&country=IN

### Run Tests

```powershell
python -m pytest
```

## Architecture Highlights

- **Bronze:** Raw payment event ingestion
- **Silver:** Data cleansing, deduplication, and enrichment
- **Gold:** Curated payment KPIs and analytical models
- **Streaming:** Event-time processing and watermarking design
- **Security:** Access controls, encryption, and auditability planning

## Project Outcome

Designed a scalable payment modernization architecture and developed a payment analytics API prototype to demonstrate cloud-native data engineering, reporting, and validation concepts.

## Author

Shashank Singh
