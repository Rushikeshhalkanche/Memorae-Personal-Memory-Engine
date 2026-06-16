# Design Document

## Retrieval Architecture

Hybrid retrieval:

- BM25
- Embedding search
- Temporal reranking

Pipeline:

Events
↓

Embedding
↓

Retrieval
↓

Context compression
↓

Answer

---

## Memory Architecture

Dynamic memory.

Types:

deadline

commitment

project

preference

noise

No manual labels.

---

## Context Construction

Production assumptions:

10k messages

1k notes

500 reminders

100k token context

Strategy:

retrieve top 40

↓

deduplicate

↓

rank

↓

keep top 20

---

## Contradiction Handling

Latest update wins.

Example:

Old:
UIE due Apr10

New:
UIE due Apr13

Result:
Apr13

---

## Failure Modes

Missing deadlines

False positives

Duplicate retrieval

Ambiguous ownership

---

## Scaling

Current:
200 events

Future:

Vector DB

Redis cache

Summary memories

Cold storage