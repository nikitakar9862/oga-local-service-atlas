# Official Infrastructure Datasets

This document defines how official infrastructure datasets are represented,
tracked, and ingested into the Local Service Atlas.

## What qualifies as an official dataset?
- Published by a government authority or mandated institution
- Has a stable source URL
- Has a stated update frequency
- Has a clear license or terms of use

## Why datasets are first-class entities
Official datasets are treated as first-class records to ensure:
- Traceability of infrastructure assets
- Legal clarity for reuse
- Repeatable ingestion
- Long-term auditability

# OfficialDataset Data Model

Represents a single authoritative dataset published by an institution.

## Fields

- id (UUID)
- name
- source_url
- data_owner
- update_frequency
- license
- last_ingested_at
- created_at

## Notes
- This model does NOT represent infrastructure assets
- It represents the dataset itself