# looping agent
---
# 🔄 LoopAgent: LinkedIn Post Generation Pipeline

This repository features an advanced implementation of **Agentic AI** using the **ADK (Agent Development Kit)**. The system utilizes a hierarchical architecture to autonomously generate, critique, and improve technical content through iterative refinement.

## 🏗️ System Architecture

The workflow is orchestrated by a `SequentialAgent` divided into two primary phases:

### 1. Initial Content Generation
The **`initial_post_generator`** agent acts as the creative writer, transforming a technical prompt or raw idea into a structured draft optimized for LinkedIn's format.

### 2. Post-Refinement Loop (`PostRefinementLoop`)
The core innovation of this project is the implementation of a **`LoopAgent`**. Instead of a single-pass generation, it coordinates two specialized sub-agents in a continuous improvement cycle:

* **`post_reviewer` (The Critic):** Analyzes the draft to detect weak points, tone inconsistencies, or lack of depth, providing structured feedback.
* **`post_refiner` (The Editor):** Consumes the reviewer's feedback and rewrites specific sections to elevate the overall quality.

> **Loop Configuration:** The system supports up to **10 iterations** of review-and-refinement, ensuring the final output meets high-quality standards before exiting the pipeline.

---

## 🛠️ Technical Stack
* **Framework:** Google ADK (Agent Development Kit)
* **Design Patterns:** Sequential & Loop Architectures
* **Core Logic:** Python
* **Models:** Integration with advanced LLMs for reasoning and self-criticism.

## 🚀 Workflow Visualization

```mermaid
graph LR
    A[Initial Idea] --> B[initial_post_generator]
    B --> C{PostRefinementLoop}
    subgraph Quality Iteration
    C --> D[post_reviewer]
    D --> E[post_refiner]
    E --> C
    end
    C --> F[Final LinkedIn Post]

---

