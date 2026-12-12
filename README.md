<div align="center">
  <img src="./profile/header.svg" alt="Abstract dark blue and violet banner with a geometric network motif" width="100%" />

  <h1>Clvtch720</h1>
  <p><strong>Full-Stack AI Engineer | AI Product Builder | Automation Developer</strong></p>
  <p>I'm a full-stack developer focused on building modern web applications, AI-powered products, and intelligent business automation solutions.</p>
  <p>
    <a href="https://github.com/Clvtch720">GitHub Profile</a>
    &nbsp;·&nbsp;
    <a href="https://github.com/Clvtch720/Clvtch720">Profile Repository</a>
  </p>
  <p>
    <a href="#about-me">About</a>
    &nbsp;·&nbsp;
    <a href="#technology-stack">Stack</a>
    &nbsp;·&nbsp;
    <a href="#featured-projects">Projects</a>
    &nbsp;·&nbsp;
    <a href="#github-statistics">Activity</a>
    &nbsp;·&nbsp;
    <a href="#contact">Contact</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&amp;logo=fastapi&amp;logoColor=white" alt="FastAPI" />
    <img src="https://img.shields.io/badge/Next.js-111111?style=flat-square&amp;logo=next.js&amp;logoColor=white" alt="Next.js" />
    <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&amp;logo=typescript&amp;logoColor=white" alt="TypeScript" />
  </p>
</div>

## About Me

I build end-to-end web products, from Python and FastAPI services to React and TypeScript interfaces. My work spans AI-powered applications, LLM integrations, RAG and agent workflows, SaaS architecture, and business automation with n8n and APIs, with a focus on practical features and maintainable systems.

## Technology Stack

**Languages:** ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=222222) ![SQL](https://img.shields.io/badge/SQL-4169E1?style=flat-square)

**Frontend:** ![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![Next.js](https://img.shields.io/badge/Next.js-111111?style=flat-square&logo=next.js&logoColor=white)

**Backend:** ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)

**AI Engineering:** ![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white) ![LangGraph](https://img.shields.io/badge/LangGraph-4B6BFB?style=flat-square&logo=langgraph&logoColor=white) ![RAG](https://img.shields.io/badge/RAG-6D5EF8?style=flat-square)

**Automation:** ![n8n](https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white) ![Webhooks](https://img.shields.io/badge/Webhooks-465FFF?style=flat-square) ![API Integrations](https://img.shields.io/badge/API_Integrations-7C3AED?style=flat-square)

**Database:** ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=flat-square&logo=supabase&logoColor=white) ![Prisma](https://img.shields.io/badge/Prisma-2D3748?style=flat-square&logo=prisma&logoColor=white)

**DevOps:** ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![Vercel](https://img.shields.io/badge/Vercel-111111?style=flat-square&logo=vercel&logoColor=white)

## Featured Projects

### [Document RAG System](https://github.com/Clvtch720/doc-rag-system)

A full-stack document Q&A application with a FastAPI backend and Next.js frontend. It retrieves and reranks document passages, then streams citation-backed answers through a LangGraph workflow.

- Multi-format document ingestion with Pinecone vector search and PostgreSQL full-text retrieval.
- Reranking, retrieval grading, and query retries in the LangGraph answer workflow.
- Server-sent event responses with inline citations, persistent sessions, and response evaluation.

**Stack:** Python · FastAPI · Next.js · React · TypeScript · LangChain · LangGraph · PostgreSQL · Supabase · Pinecone · Google Gemini

### [SaaS Dashboard](https://github.com/Clvtch720/saas_dashboard)

A self-hosted SaaS for digital products and subscriptions, combining storefront checkout with product, customer, and revenue management.

- Stripe checkout for one-time purchases and recurring subscriptions; product, pricing, customer, and refund management.
- Revenue and product analytics, protected content delivery, and license validation.
- REST/OpenAPI and MCP APIs, with Supabase PostgreSQL, authentication, and Row Level Security.
- Ready-made n8n workflows for sales reporting, lead follow-up, invoices, and webhook handling.

**Stack:** Next.js · React · TypeScript · Supabase · PostgreSQL · Stripe · Vitest · Playwright

<details>
  <summary>View dashboard screenshot</summary>
  <p align="center">
    <a href="https://github.com/Clvtch720/saas_dashboard">
      <img src="https://raw.githubusercontent.com/Clvtch720/saas_dashboard/f49aa89fcc20ef39b25a4eb24f8556ed6f28f3cd/admin-panel/public/screenshots/dashboard.png" alt="SaaS Dashboard admin interface showing product navigation and sales analytics" width="760" loading="lazy" />
    </a>
  </p>
</details>

### [Nodify AI Workflow](https://github.com/Clvtch720/nodify-ai-workflow)

A visual workflow platform built around a React Flow canvas, configurable nodes, and AI-powered workflow steps.

- Drag-and-drop workflows with triggers, actions, logic, loops, and HTTP nodes.
- Custom node builder plus AI agent, text-generation, memory, and AI tool nodes.
- Webhook, scheduled, and manual execution with history and node-level debugging.
- Firebase Authentication, Firestore, and credential storage with user-scoped security rules.

**Stack:** Next.js · React · TypeScript · React Flow · Firebase · Genkit · Google Gemini · SQLite

### [Ecommerce Platform](https://github.com/Clvtch720/ecommerce-platform)

A full-stack ecommerce application for product management, catalog imports, carts, checkout, and orders, built with a FastAPI backend and React frontend.

- Clean Architecture backend with PostgreSQL, SQLAlchemy, and Alembic migrations.
- Product search, server-side pagination, and CSV import with validation and row-level results.
- Cart and checkout APIs with server-calculated totals, simulated payments, and idempotent order creation.
- OpenAPI documentation and unit, integration, and API test suites; Docker Compose for local development.

**Stack:** Python · FastAPI · SQLAlchemy · React · TypeScript · PostgreSQL · Alembic · Docker · Pytest · Vitest

## GitHub Statistics

Generated from GitHub's GraphQL API on pushes to `main` and every six hours. Stars and repository counts cover public repositories; commits, pull requests, issues, and contributions are rolling 12-month counts.

<p align="center">
  <img src="./profile/stats-detailed.svg" alt="GitHub statistics: public repository stars and count, plus commits, pull requests, issues, and total contributions over the past 12 months" width="100%" />
</p>

If the card says **Refresh pending**, [run the statistics workflow](https://github.com/Clvtch720/Clvtch720/actions/workflows/detailed-github-stats.yml). Otherwise, [view my public GitHub profile](https://github.com/Clvtch720).

## Contribution Activity

<p align="center">
  <img src="./profile/contribution-activity.svg" alt="Clvtch720's GitHub contribution activity over the past 12 months, in a dark blue and purple theme" width="100%" />
</p>

This borderless graph is generated from GitHub's contribution calendar by the stats workflow, avoiding reliance on an unavailable hosted graph service. GitHub does not provide a stable, documented embed URL for its native graph; [view my profile](https://github.com/Clvtch720) if the generated image is unavailable.

## Contribution Snake

The snake is generated from the contribution calendar and published to the `output` branch by [`.github/workflows/snake.yml`](.github/workflows/snake.yml).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Clvtch720/Clvtch720/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/Clvtch720/Clvtch720/output/github-contribution-grid-snake.svg" alt="Animated snake traversing Clvtch720's GitHub contribution calendar" width="100%" />
</picture>

If the generated image is unavailable, view the [native GitHub contribution history](https://github.com/Clvtch720).

## Contact

For project inquiries and collaboration, find me on [GitHub](https://github.com/Clvtch720).

---

<p align="center"><strong>Build. Automate. Innovate.</strong></p>
