# Code Review Checklist

Repository: `warehouse-voice-command-orchestrator`  
Domain: Voice AI & Speech Synthesis

Use this checklist when reviewing future pull requests.

## Correctness

- The change preserves the documented data contract.
- The core module still runs locally without hidden external services.
- Edge cases are covered for empty inputs, malformed payloads, and low-confidence outputs.

## Testing

- Smoke tests cover the primary execution path.
- New behavior includes focused tests or clearly documented manual validation.
- CI output is reviewed before merge.

## Security

- Secrets, tokens, raw sensitive records, and private paths are not committed.
- Logs avoid exposing confidential payload content.
- External inputs are validated before processing.

## Operations

- The change keeps observability fields stable.
- Rollback risk is described for production-facing changes.
- Any metric, threshold, or contract change is called out in the PR body.
