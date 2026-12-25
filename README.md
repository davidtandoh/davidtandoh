<img src="assets/hero.svg" width="100%" alt="David Tandoh. Lead AI Engineer, Agentic Systems, Fintech and Payments.">

**Lead AI Engineer.** I build agentic systems and production platforms across AI, fintech and payments.

<p>
  <a href="https://davidtandoh.com"><img src="https://img.shields.io/badge/davidtandoh.com-1e1d19?style=for-the-badge" height="28" alt="Website: davidtandoh.com"></a>
  <a href="https://www.linkedin.com/in/davidtandoh"><img src="https://img.shields.io/badge/LinkedIn-1e1d19?style=for-the-badge" height="28" alt="LinkedIn"></a>
  <a href="https://x.com/tanoe09"><img src="https://img.shields.io/badge/%40tanoe09-1e1d19?style=for-the-badge&logo=x&logoColor=e9b36a" height="28" alt="X: @tanoe09"></a>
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

A travel-tech experiences marketplace, "where the world books Africa." Bookings, ticketing and international payments across iOS, Android and web.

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
  <img src="https://img.shields.io/badge/Python-1e1d19?style=for-the-badge&logo=python&logoColor=e9b36a" height="28" alt="Python">
  <img src="https://img.shields.io/badge/Rust-1e1d19?style=for-the-badge&logo=rust&logoColor=e9b36a" height="28" alt="Rust">
  <img src="https://img.shields.io/badge/Kotlin-1e1d19?style=for-the-badge&logo=kotlin&logoColor=e9b36a" height="28" alt="Kotlin">
  <img src="https://img.shields.io/badge/TypeScript-1e1d19?style=for-the-badge&logo=typescript&logoColor=e9b36a" height="28" alt="TypeScript">
  <img src="https://img.shields.io/badge/Flutter-1e1d19?style=for-the-badge&logo=flutter&logoColor=e9b36a" height="28" alt="Flutter">
  <img src="https://img.shields.io/badge/Kafka-1e1d19?style=for-the-badge&logo=apachekafka&logoColor=e9b36a" height="28" alt="Kafka">
  <img src="https://img.shields.io/badge/Kubernetes-1e1d19?style=for-the-badge&logo=kubernetes&logoColor=e9b36a" height="28" alt="Kubernetes">
</p>

- **AI:** multi-agent orchestration, RAG, tool calling, MCP, evals
- **Languages:** Python, Kotlin, TypeScript, Rust, Dart
- **Product:** Spring Boot, FastAPI, React, Next.js, Flutter
- **Data:** Spark, Airflow, Kafka, Snowflake, Databricks, Postgres, Redis
- **Cloud:** GCP, AWS, Azure, Terraform, Kubernetes, Docker

<!---
davidtandoh/davidtandoh is a ✨ special ✨ repository because its `README.md` (this file) appears on your GitHub profile.
You can click the Preview link to take a look at your changes.
--->
