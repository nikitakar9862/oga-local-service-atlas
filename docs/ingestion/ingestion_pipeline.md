# Official Dataset Ingestion Pipeline

## Design Principles
- Ingestion is separate from validation
- Raw data is never mutated
- Normalization is deterministic
- All assets remain traceable to source

## High-Level Flow

Source URL
  → Raw Fetch
  → Parse
  → Normalize
  → InfrastructureAsset
  → Audit Metadata Stored

## What ingestion does NOT do
- Does not verify correctness of data
- Does not override citizen reports
- Does not infer missing fields