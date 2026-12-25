<img src="assets/hero.svg" width="100%" alt="David Tandoh. Lead AI Engineer, Agentic Systems, Fintech and Payments.">

**Lead AI Engineer.** I build agentic systems and production platforms across AI, fintech and payments.

<p>
  <a href="https://davidtandoh.com"><img src="assets/badges/website.svg" height="28" alt="Website: davidtandoh.com"></a>
  <a href="https://www.linkedin.com/in/davidtandoh"><img src="assets/badges/linkedin.svg" height="28" alt="LinkedIn"></a>
  <a href="https://x.com/tanoe09"><img src="https://img.shields.io/badge/%40tanoe09-1e1d19?style=for-the-badge&logo=x&logoColor=white" height="28" alt="X: @tanoe09"></a>
</p>

## Flagship systems

### [Keel](https://github.com/davidtandoh/keel)

A local-first control plane and Studio UI for running AI coding agents across your own machines. One Rust binary shows which agents need help, lets you take over a stuck session, and tests whether a change to your instructions fixed the problem.

```sh
brew install davidtandoh/tap/keel
```

<a href="https://github.com/davidtandoh/keel"><img src="assets/keel-demo.gif" width="100%" alt="Terminal demo: installing Keel with Homebrew, checking three machines with keel status, then listing Claude Code, Codex, Antigravity and Cursor workers. The Cursor worker is flagged as needing you."></a>

<sub>Illustrative fleet with sample data.</sub>

### [GuideX](https://lets.guidex.you)

A travel-tech experiences marketplace, "where the world books African destinations." Bookings, ticketing and international payments across iOS, Android and web.

### Cygnal

A real-time fraud intelligence platform for African banks and fintechs. ISO 8583 transactions, rules plus machine learning, and an examiner-grade audit trail.

### DXJ Signal Engine

A weekly AI equity-research engine. Deterministic screening picks the names; deep-research agents write the cited dossiers.

## Personal Agent OS

Keel runs the agents. The pieces around it supply their skills, their connections and their memory.

<img src="assets/agent-os.svg" width="100%" alt="Architecture diagram: Keel orchestrates Claude Code, Codex, Antigravity and Cursor, with keel-pack supplying skills and safety hooks, keel-adapters connecting tools, and a memory layer carrying decisions between sessions.">

The open-source parts:

| Repository | What it does |
| --- | --- |
| [keel](https://github.com/davidtandoh/keel) | Control plane for local and SSH agents: host admission governor, Studio takeover, paired evals, MCP |
| [keel-pack](https://github.com/davidtandoh/keel-pack) | Engineering skills, starter rules and safety hooks that work across agent harnesses |
| [keel-adapters](https://github.com/davidtandoh/keel-adapters) | Adapter recipes for terminals, knowledge stores and telemetry |
| [homebrew-tap](https://github.com/davidtandoh/homebrew-tap) | Homebrew formulae for Keel |
| [playbooks](https://github.com/davidtandoh/playbooks) | Checklist-driven playbooks for building things well |

## AI-native engineering

I run **Claude Code, Codex, Antigravity and Cursor** across a personal multi-machine fleet, coordinated with Keel.

- **Isolated:** each concurrent task gets its own git worktree, so agents never share a checkout.
- **Evaluated:** automated evals test changes to skills, rules and prompts.
- **Verified:** work ships on evidence from tests, checks and review, not on an agent's word.
- **Remembered:** a shared knowledge and memory layer carries decisions between sessions.

## Stack

<p>
  <img src="assets/badges/java.svg" height="28" alt="Java">
  <img src="assets/badges/kotlin.svg" height="28" alt="Kotlin">
  <img src="assets/badges/python.svg" height="28" alt="Python">
  <img src="https://img.shields.io/badge/Rust-1e1d19?style=for-the-badge&logo=rust&logoColor=F74C00" height="28" alt="Rust">
  <img src="assets/badges/typescript.svg" height="28" alt="TypeScript">
  <img src="assets/badges/flutter.svg" height="28" alt="Flutter">
</p>
<p>
  <img src="assets/badges/aws.svg" height="28" alt="AWS">
  <img src="assets/badges/azure.svg" height="28" alt="Azure">
  <img src="assets/badges/gcp.svg" height="28" alt="GCP">
  <img src="assets/badges/terraform.svg" height="28" alt="Terraform">
</p>
<p>
  <img src="assets/badges/docker.svg" height="28" alt="Docker">
  <img src="https://img.shields.io/badge/Kubernetes-1e1d19?style=for-the-badge&logo=kubernetes&logoColor=326CE5" height="28" alt="Kubernetes">
  <img src="assets/badges/github-actions.svg" height="28" alt="GitHub Actions">
  <img src="assets/badges/gitlab.svg" height="28" alt="GitLab CI/CD">
</p>
<p>
  <img src="https://img.shields.io/badge/Databricks-1e1d19?style=for-the-badge&logo=databricks&logoColor=FF3621" height="28" alt="Databricks">
  <img src="https://img.shields.io/badge/Spark-1e1d19?style=for-the-badge&logo=apachespark&logoColor=E25A1C" height="28" alt="Spark">
  <img src="assets/badges/snowflake.svg" height="28" alt="Snowflake">
  <img src="https://img.shields.io/badge/Kafka-1e1d19?style=for-the-badge&logo=apachekafka&logoColor=white" height="28" alt="Kafka">
  <img src="assets/badges/airflow.svg" height="28" alt="Airflow">
  <img src="assets/badges/postgresql.svg" height="28" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/MongoDB-1e1d19?style=for-the-badge&logo=mongodb&logoColor=47A248" height="28" alt="MongoDB">
</p>

- **AI:** multi-agent orchestration, RAG, tool calling, MCP, evals
- **Languages:** Java, Kotlin, Python, TypeScript, Rust, Dart
- **Product:** Spring Boot, FastAPI, React, Next.js, Flutter
- **Data:** Spark, Airflow, Kafka, Snowflake, Databricks, Postgres, Redis
- **Cloud:** GCP, AWS, Azure, Terraform, Kubernetes, Docker

*(Does syntax even matter anymore? Fundamentals and systems design over languages.)*

<!---
davidtandoh/davidtandoh is a ✨ special ✨ repository because its `README.md` (this file) appears on your GitHub profile.
You can click the Preview link to take a look at your changes.
--->
