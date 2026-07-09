# FraudGuard AI --- Project Overview

## Agentic AI Fraud Investigation Platform for Real-Time Financial Transactions

### Project Vision

FraudGuard AI is a production-inspired, full-stack AI platform that
assists fraud analysts in investigating suspicious financial
transactions. Instead of only predicting whether a transaction is
fraudulent, the system performs an end-to-end investigation using
multiple AI agents, retrieves similar historical fraud cases, explains
the reasoning behind its recommendation, and enables human analysts to
make the final decision.

------------------------------------------------------------------------

# Problem Statement

Banks and fintech companies receive thousands of suspicious transaction
alerts every day. Traditional fraud systems often generate high
false-positive rates, forcing analysts to manually investigate
transactions.

FraudGuard AI aims to reduce investigation time while improving
explainability by combining machine learning, agentic AI,
retrieval-augmented generation (RAG), and modern full-stack engineering.

------------------------------------------------------------------------

# Primary User

Fraud Analysts working at banks, fintech companies, payment processors,
and credit card companies.

------------------------------------------------------------------------

# Goals

-   Detect suspicious financial transactions
-   Investigate transactions using specialized AI agents
-   Retrieve similar fraud cases and compliance policies
-   Generate explainable investigation reports
-   Assist analysts in making decisions
-   Store analyst feedback for future improvements
-   Demonstrate production-grade AI engineering practices

------------------------------------------------------------------------

# Tech Stack

  Layer                 Technology
  --------------------- ------------------------
  Frontend              Next.js + Tailwind CSS
  Frontend Deployment   Vercel
  Authentication        Clerk
  Backend               FastAPI
  Database              PostgreSQL (Supabase)
  Vector Database       ChromaDB
  Machine Learning      PyTorch
  LLM                   OpenAI
  Agent Framework       LangGraph
  Monitoring / LLMOps   LangSmith
  CI/CD                 GitHub Actions
  Containerization      Docker

------------------------------------------------------------------------

# High-Level Architecture

``` text
User
 ↓
Next.js Frontend
 ↓
Clerk Authentication
 ↓
FastAPI Backend
 ↓
LangGraph Agent Orchestrator
 ↓
PyTorch Fraud Detection Model
 ↓
OpenAI LLM
 ↓
ChromaDB Retrieval
 ↓
PostgreSQL Database
 ↓
LangSmith Monitoring
```

------------------------------------------------------------------------

# Core Features

-   Secure login using Clerk
-   Fraud analyst dashboard
-   Transaction simulation or ingestion
-   PyTorch fraud scoring
-   Multi-agent AI investigation
-   Retrieval of similar fraud cases using ChromaDB
-   Retrieval of bank policies for compliance
-   Explainable investigation reports generated with OpenAI
-   Analyst actions (Approve, Block, Verify, Escalate)
-   Analyst feedback storage
-   LangSmith monitoring for prompts, traces, latency, and cost

------------------------------------------------------------------------

# User Workflow

1.  Analyst logs into the application.
2.  Dashboard displays suspicious transactions.
3.  Analyst opens a fraud case.
4.  PyTorch predicts fraud probability.
5.  AI agents investigate the transaction.
6.  ChromaDB retrieves historical fraud cases and policies.
7.  OpenAI generates a structured investigation report.
8.  Analyst reviews findings and makes a decision.
9.  Feedback is stored for future model improvement.

------------------------------------------------------------------------

# Agent Architecture

## Transaction Agent

Checks amount, merchant, transaction velocity, frequency, and abnormal
spending.

## User Behavior Agent

Analyzes historical spending patterns, common merchants, preferred
locations, and spending times.

## Device Agent

Detects new devices, browser changes, suspicious IPs, VPNs, and device
mismatches.

## Location Agent

Detects impossible travel, unusual countries, and abnormal transaction
locations.

## Merchant Agent

Evaluates merchant reputation, chargeback history, fraud risk category,
and first-time merchant interactions.

## Historical Case Agent

Queries ChromaDB for similar historical fraud investigations.

## Compliance Agent

Retrieves bank fraud policies and verification rules.

## Decision Agent

Aggregates outputs from all agents and recommends: - Approve - Block -
Verify - Escalate

------------------------------------------------------------------------

# Machine Learning

## Framework

PyTorch

## Initial Model

Multi-Layer Perceptron (MLP)

## Future Models

-   TabTransformer
-   Autoencoder
-   Graph Neural Network

### Input Features

-   Transaction amount
-   Merchant category
-   Transaction hour
-   Device type
-   User spending history
-   Transaction velocity
-   Location
-   New device indicator
-   New merchant indicator
-   Previous fraud count

### Output

Fraud probability score.

------------------------------------------------------------------------

# Retrieval-Augmented Generation

ChromaDB stores:

-   Historical fraud investigations
-   Bank fraud policies
-   Merchant intelligence
-   Analyst notes

The Historical Case Agent and Compliance Agent retrieve relevant
information before OpenAI generates the final explanation.

------------------------------------------------------------------------

# OpenAI Usage

OpenAI is responsible for:

-   Explaining fraud reasoning
-   Summarizing evidence
-   Generating investigation reports

OpenAI does **not** determine fraud probability. That responsibility
remains with the PyTorch model.

------------------------------------------------------------------------

# Frontend Pages

-   Login
-   Dashboard
-   Case Details
-   Analytics
-   Settings

------------------------------------------------------------------------

# Backend APIs

## Authentication

-   POST /auth/sync-user

## Transactions

-   POST /transactions/score
-   GET /transactions
-   GET /transactions/{id}

## Investigations

-   POST /investigations/run
-   GET /investigations
-   GET /investigations/{id}

## Analyst Actions

-   POST /cases/{id}/approve
-   POST /cases/{id}/block
-   POST /cases/{id}/verify
-   POST /cases/{id}/escalate

## Analytics

-   GET /analytics/summary
-   GET /analytics/model-performance
-   GET /analytics/llm-cost

------------------------------------------------------------------------

# Database Design

Tables:

-   users
-   transactions
-   fraud_scores
-   investigations
-   agent_outputs
-   analyst_feedback

------------------------------------------------------------------------

# LangSmith Monitoring

Track:

-   Prompt versions
-   Agent traces
-   OpenAI latency
-   Token usage
-   API cost
-   Errors
-   Trace URLs

------------------------------------------------------------------------

# Deployment

Frontend: - Vercel

Backend: - FastAPI (Render/Railway initially)

Database: - Supabase PostgreSQL

Vector Database: - ChromaDB (Docker)

CI/CD: - GitHub Actions

Containerization: - Docker

------------------------------------------------------------------------

# Folder Structure

``` text
fraudguard-ai/
├── frontend/
├── backend/
├── ml/
├── rag/
├── docker/
└── README.md
```

------------------------------------------------------------------------

# Development Roadmap

## Phase 1

-   Project setup
-   Authentication
-   Database
-   Backend APIs

## Phase 2

-   Train PyTorch fraud model
-   Prediction API

## Phase 3

-   ChromaDB
-   RAG pipeline

## Phase 4

-   LangGraph agents

## Phase 5

-   Dashboard UI

## Phase 6

-   LangSmith monitoring

## Phase 7

-   Deployment and documentation

------------------------------------------------------------------------

# Expected Outcome

FraudGuard AI demonstrates:

-   Full-stack engineering
-   Agentic AI
-   Machine learning with PyTorch
-   Retrieval-Augmented Generation
-   LLMOps
-   Modern backend development
-   Cloud deployment
-   Production-inspired system design

It serves as a portfolio-quality project that mirrors the architecture
of real-world AI systems used in financial fraud investigation.
