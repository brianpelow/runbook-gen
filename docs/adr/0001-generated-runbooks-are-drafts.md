# ADR 0001: Generated runbooks are drafts

**Status:** Accepted
**Date:** 2026-12-30

## Context

A runbook is followed by someone tired, at night. A step that a model made up can do damage.

## Decision

1. A model is told to use only the thresholds, contacts and commands found in the source, and to write TODO where one is missing.
2. Without a model the output is a template of TODO sections.
3. Text is escaped before it goes to Confluence.

## Consequences

Every runbook needs an owner to approve it.
