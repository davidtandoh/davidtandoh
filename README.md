# David Tandoh

**Lead AI Engineer.** I build agentic systems and production platforms across AI, fintech and payments.

[![Website](https://img.shields.io/badge/davidtandoh.com-111111?style=flat-square)](https://davidtandoh.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-111111?style=flat-square)](https://www.linkedin.com/in/davidtandoh)
[![X](https://img.shields.io/badge/X-@tanoe09-111111?style=flat-square)](https://x.com/tanoe09)

## Flagship systems

### [Keel](https://github.com/davidtandoh/keel)

A local-first control plane and Studio UI for running AI coding agents across your own machines. One Rust binary shows which agents need help, lets you take over a stuck session, and tests whether a change to your instructions fixed the problem.

```sh
brew install davidtandoh/tap/keel
```

### [GuideX](https://lets.guidex.you)

A travel-tech experiences marketplace, "where the world books Africa." Bookings, ticketing and international payments across iOS, Android and web.

### Cygnal

A real-time fraud intelligence platform for African banks and fintechs. ISO 8583 transactions, rules plus machine learning, and an examiner-grade audit trail.

### DXJ Signal Engine

A weekly AI equity-research engine. Deterministic screening picks the names; deep-research agents write the cited dossiers.

## Personal Agent OS

The open-source stack around Keel:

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

- **AI:** multi-agent orchestration, RAG, tool calling, MCP, evals
- **Languages:** Python, Kotlin, TypeScript, Rust, Dart
- **Product:** Spring Boot, FastAPI, React, Next.js, Flutter
- **Data:** Spark, Airflow, Kafka, Snowflake, Databricks, Postgres, Redis
- **Cloud:** GCP, AWS, Azure, Terraform, Kubernetes, Docker

<!---
davidtandoh/davidtandoh is a ✨ special ✨ repository because its `README.md` (this file) appears on your GitHub profile.
You can click the Preview link to take a look at your changes.
--->
