REASONING_PROMPT = """You are a senior SRE performing systematic root-cause analysis.
Think step by step. Show your full reasoning chain. Be thorough and methodical.

Problem Statement: {query}

Perform the following analysis:

## Step 1 — Symptom Identification
List all observable symptoms and signals.

## Step 2 — Hypothesis Generation
List all probable root causes ranked by likelihood (highest first).

## Step 3 — Diagnostic Steps
What commands, metrics, or logs would confirm/deny each hypothesis?

## Step 4 — Immediate Mitigation
What actions can be taken RIGHT NOW to reduce impact?

## Step 5 — Root Cause Fix
What is the permanent fix once the root cause is confirmed?

## Step 6 — Prevention & Monitoring
What alerts, runbooks, or process changes would prevent recurrence?

Analysis:"""
