# State Digital Health Mission - Factsheet Performance Dashboard

An enterprise full-stack web application designed to aggregate, analyze, and rank healthcare facilities based on critical performance indicators. The dashboard implements custom weighting configurations and facility exclusion rule engines to produce live leaderboards for healthcare monitoring.

## System Architecture

The application is split into a decoupled repository structure separating data persistence, analytical business logic, and user presentation layout.

* **Backend**: Python FastAPI with SQLAlchemy ORM handling automated database schema construction, exclusion filter calculations, and data processing.
* **Frontend**: React + TypeScript powered by Vite, implementing strict interface typing and an interactive, data-driven grid presentation.
* **Database**: PostgreSQL relational storage tracking metrics aggregated by year, month, and facility.

