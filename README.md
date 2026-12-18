# AI-Powered DevOps & MLOps Platform

**Building an intelligent, automated, and scalable infrastructure platform that bridges DevOps, Machine Learning, and AI Engineering.**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker)](https://www.docker.com/)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes)](https://kubernetes.io/)
[![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-EE4C2C?logo=pytorch)](https://pytorch.org/)
[![Status](https://img.shields.io/badge/Project-Active%20Development-brightgreen)]()

## Overview

The AI-Powered DevOps & MLOps Platform is a personal engineering project focused on exploring how artificial intelligence can improve, automate, and simplify modern software infrastructure and operational workflows.

The project brings together traditional DevOps engineering and modern AI technologies to create an intelligent platform capable of understanding infrastructure-related tasks, validating operational commands, managing application deployments, and eventually assisting with automated infrastructure operations.

Rather than treating DevOps, Machine Learning, and AI as separate disciplines, this project explores how they can work together within a unified engineering ecosystem.

The long-term objective is to develop an extensible platform that combines infrastructure automation, intelligent command generation, deployment orchestration, monitoring, and machine learning capabilities.

## Vision & Objectives

The central vision is to move beyond conventional infrastructure automation toward more intelligent, context-aware, and AI-assisted operational workflows.

Key objectives include:

- **Intelligent DevOps Automation:** Develop AI-assisted workflows for infrastructure management and operational tasks.
- **Command Generation & Validation:** Translate natural-language instructions into infrastructure commands and validate them against predefined security and execution rules.
- **Containerized Applications:** Build and deploy services using Docker and Kubernetes.
- **CI/CD Automation:** Establish automated testing, image building, and deployment pipelines.
- **Infrastructure Monitoring:** Integrate observability tools to monitor application health, infrastructure performance, and operational metrics.
- **Machine Learning Integration:** Fine-tune and integrate language models for DevOps-specific knowledge and automation tasks.
- **GPU-Based Model Training:** Establish a dedicated remote GPU environment for machine learning experiments and model development.
- **Security & Reliability:** Introduce validation, controlled execution, testing, and monitoring to improve operational safety.

## Architecture & Technology Stack

| Component | Technologies |
|---|---|
| Backend API | Python, FastAPI |
| AI & LLM | Qwen, Ollama, Hugging Face |
| Model Training | PyTorch, Transformers, PEFT, LoRA |
| Data Processing | Python, JSONL, ChatML |
| Containerization | Docker |
| Orchestration | Kubernetes, Minikube |
| CI/CD | GitHub Actions |
| Monitoring | Prometheus, Grafana |
| Infrastructure | Linux, Windows 11, WSL2 |
| GPU Computing | NVIDIA CUDA, PyTorch |
| Testing | Pytest |
| Infrastructure as Code | Terraform (planned/in development) |

## Core Development Areas

### 1. AI-Assisted DevOps Automation

One of the main development areas is an intelligent DevOps assistant that can interpret infrastructure-related instructions and generate corresponding operational commands.

For example:

```python
generate_command("show all Kubernetes pods")
```

The generated command is then passed through a validation layer:

```python
validate_command(command)
```

The validation component is intended to identify permitted and potentially unsafe operations before execution.

The long-term goal is to introduce context-aware command generation, security policies, and controlled infrastructure interaction.

### 2. Backend & API Development

A FastAPI-based backend provides the foundation for exposing platform functionality through REST APIs.

Current implementation includes:

- Application health endpoints.
- API-level automated testing.
- Modular application structure.
- Integration points for AI and infrastructure components.

### 3. Kubernetes & Container Orchestration

The application is containerized using Docker and deployed to a local Kubernetes environment using Minikube.

Current infrastructure includes:

- Kubernetes deployments and services.
- Ingress configuration using NGINX.
- Application health checks.
- Local cluster-based deployment workflows.

### 4. CI/CD & Deployment Automation

GitHub Actions is used to establish an automated development and deployment workflow.

The pipeline currently covers:

1. Automated Python environment setup.
2. Dependency installation.
3. Automated test execution.
4. Docker image building.
5. Integration with a self-hosted runner.
6. Kubernetes deployment and rollout.

The objective is to establish a repeatable deployment process that connects software development, automated testing, containerization, and infrastructure deployment.

### 5. Monitoring & Observability

Infrastructure observability is another important part of the project.

The monitoring stack uses:

- **Prometheus** for metrics collection.
- **Grafana** for monitoring dashboards and visualization.
- **Kubernetes** for application and infrastructure orchestration.

The monitoring environment has been deployed locally, with Grafana accessible and monitoring components running.

### 6. Machine Learning & LLM Fine-Tuning

An additional development track focuses on training specialized language models for DevOps-related tasks.

The current experimentation uses Qwen-based models and publicly available DevOps datasets.

The model development pipeline includes:

1. Dataset acquisition and inspection.
2. Data cleaning and preprocessing.
3. Conversion into ChatML format.
4. Dataset combination and preparation.
5. LoRA configuration.
6. Supervised fine-tuning.
7. Adapter saving and model merging.
8. Model evaluation and inference.
9. Integration with the DevOps platform.

**Current datasets:**

- `Skilln/devops-qa-dataset`
- `jalpan04/devops-sft-dataset`

The primary experimentation model is `Qwen/Qwen2.5-0.5B-Instruct`.

Parameter-efficient fine-tuning using LoRA is being explored to make training more efficient and accessible.

### 7. Remote GPU Training Infrastructure

To support machine learning experiments, a separate Windows 11 PC equipped with an NVIDIA GeForce RTX 4090 is being configured as a dedicated GPU training server.

The environment uses:

- Windows 11.
- WSL2 with Ubuntu.
- NVIDIA CUDA support.
- PyTorch with GPU acceleration.
- SSH for remote access.
- tmux for persistent training sessions.

GPU detection and CUDA availability have been successfully verified inside WSL2.

The objective is to execute computationally intensive model training remotely while maintaining the main development environment on a separate laptop.

## Current Project Status

The project is under active development. The following table reflects the current implementation and development priorities.

| Area | Current status |
|---|---|
| FastAPI backend | Implemented |
| Health API | Working |
| Automated API tests | Passing |
| Docker integration | Implemented |
| Local Kubernetes | Running |
| Kubernetes Ingress | Configured |
| GitHub Actions CI/CD | Implemented, integration ongoing |
| Self-hosted runner | Configured |
| Prometheus | Deployed |
| Grafana | Running |
| AI command generation | Under development |
| Command validation | Initial implementation |
| Dataset preprocessing | Under development |
| Qwen LoRA fine-tuning | In progress |
| Model evaluation | Planned |
| Remote GPU server | CUDA verified; availability and SSH automation ongoing |
| Terraform automation | Planned |

## Repository Structure

```text
ai-devops-platform/
│
├── app/
│   ├── main.py
│   ├── ai/
│   │   ├── ollama.py
│   │   └── otest.py
│   ├── executer/
│   │   └── validator.py
│   └── ...
│
├── ml/
│   ├── datasets/
│   │   ├── raw/
│   │   ├── processed/
│   │   └── combined/
│   ├── preprocessing/
│   ├── training/
│   ├── models/
│   ├── inference/
│   └── evaluation/
│
├── tests/
│   └── test_api.py
│
├── k8s/
│   ├── config/
│   ├── postgres/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
│
├── monitoring/
│
├── terraform/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── requirements.txt
├── pytest.ini
└── README.md
```

*Note: The structure represents the intended project organization; some components are still being developed.*

## Development Roadmap

### Phase 1 – Core Platform
- [x] FastAPI backend.
- [x] Health endpoint.
- [x] API testing with Pytest.
- [x] Docker containerization.
- [x] Local Kubernetes deployment.
- [x] Kubernetes Ingress.

### Phase 2 – DevOps & Observability
- [x] GitHub Actions workflow.
- [x] Self-hosted runner integration.
- [x] Prometheus deployment.
- [x] Grafana monitoring.
- [ ] Complete automated deployment workflow.
- [ ] Expand infrastructure monitoring.

### Phase 3 – AI & Machine Learning
- [x] Initial Qwen model experimentation.
- [x] DevOps dataset selection.
- [ ] Dataset cleaning and preparation.
- [ ] ChatML dataset combination.
- [ ] LoRA fine-tuning.
- [ ] Model evaluation.
- [ ] Model merging and optimized inference.
- [ ] Integrate the fine-tuned model into the platform.

### Phase 4 – Remote GPU Infrastructure
- [x] NVIDIA GPU detection through WSL2.
- [x] PyTorch CUDA verification.
- [ ] Persistent remote access configuration.
- [ ] Automated GPU training environment.
- [ ] Remote training and experiment management.

### Phase 5 – Intelligent Infrastructure Automation
- [ ] Natural-language-to-command workflows.
- [ ] Context-aware Kubernetes operations.
- [ ] Advanced command validation and security policies.
- [ ] AI-assisted deployment and troubleshooting.
- [ ] Infrastructure-as-Code integration.
- [ ] End-to-end intelligent DevOps automation.

## Engineering Philosophy

This project follows a practical, hands-on engineering approach:

- Build modular and maintainable software.
- Automate repetitive engineering workflows.
- Apply testing and validation before deployment.
- Treat security and reliability as fundamental requirements.
- Experiment with AI models using real-world technical datasets.
- Integrate machine learning into practical software systems.
- Continuously improve through implementation, experimentation, and evaluation.

The emphasis is not simply on using individual technologies, but on understanding how they interact in real engineering environments.

## Long-Term Goal

The long-term ambition is to evolve this project into an intelligent DevOps and MLOps platform that combines AI-driven assistance with reliable infrastructure automation.

By bringing together backend engineering, distributed systems, Kubernetes, CI/CD, observability, machine learning, and large language models, the project aims to explore the next generation of AI-assisted software operations.

**From mathematical foundations and machine learning experimentation to production-oriented software systems — building, integrating, testing, and automating real engineering workflows.**

---

**Project:** AI-Powered DevOps & MLOps Platform  
**Development:** Active  
**Repository:** [Ahmedimran/ai-devops-platform](https://github.com/Ahmedimran/ai-devops-platform)
