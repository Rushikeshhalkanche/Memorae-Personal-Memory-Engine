# Memorae Personal Memory Engine

## Overview

This project implements a personal memory retrieval system over raw event streams.

Dataset:
memorae_mock_events.json

Current time:
2026-04-13T03:00:00Z

The system performs:

1 Source and signal selection
2 Context construction
3 Answer generation
4 Reasoning explanation

---

## Setup

Install:

pip install -r requirements.txt

Run:

python src/main.py

Outputs:

outputs/

---

## Queries Supported

What should I focus on today

What commitments am I at risk of missing

What have I been procrastinating on

Summarize everything related to the UIE proposal

---

## Architecture

Raw Events

↓

Signal Extraction

↓

Memory Classification

↓

Hybrid Retrieval

↓

Context Selection

↓

Answer Generation

↓

Reasoning
