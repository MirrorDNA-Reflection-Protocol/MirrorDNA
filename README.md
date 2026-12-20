# ⟡ MirrorDNA

**The first message says 60 guests. The correction says 40. What will the next session see?**

MirrorDNA records both events so your application can recover the correction and show where it came from. The example below saves a timeline, then opens it in a fresh Python process.

[Try Active Mirror](https://activemirror.ai/try/) · [Change one digit in a saved record](https://github.com/MirrorDNA-Reflection-Protocol/activemirror-journey#the-one-digit-test) · [Read the standard](https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA-Standard)

## Try a restart

Run these commands in a POSIX shell with Python 3.11 or 3.12. The example uses the local package and fictional data. No model or API key is required.

```sh
git clone --depth 1 https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA.git
cd MirrorDNA
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
python examples/replay_correction.py
```

```text
First process saved a plan for 60 and a correction to 40.
Fresh process recovered both records.
Current headcount from the correction: 40
```

The [timeline](src/mirrordna/timeline.py) saves events in order. The [example](examples/replay_correction.py) decides to use the organiser's latest correction. A real application must decide who may correct a record and how to handle conflicting instructions.

## What the protocol covers

MirrorDNA includes Python and TypeScript code for identity, event history and state snapshots. The application controls storage and decides which records to trust.

| Component | Job |
| --- | --- |
| [Timeline](src/mirrordna/timeline.py) | Record events and load them from a JSON file. |
| [State snapshots](src/mirrordna/state_snapshot.py) | Capture and compare state at two points in time. |
| [Configuration](src/mirrordna/config_loader.py) | Load a master citation or vault configuration. |
| [Checksums](src/mirrordna/checksum.py) | Compare data against a trusted reference. |

## Protocol Schemas

MirrorDNA defines nine JSON Schemas (Draft-07) covering the full protocol surface:

**Core protocol** -- `master_citation`, `vault_entry`, `timeline_event`, `glyphtrail_entry`, `agent_link`

**Extensions** -- `identity`, `memory`, `continuity`, `agent`

All schemas are self-contained and can be validated with any JSON Schema implementation.

## SDKs

### Python

The [Python package](setup.py) imports PyYAML to load configuration. Its public API exposes [Timeline, ConfigLoader and the snapshot helpers](src/mirrordna/__init__.py). See the [examples](examples/) for individual tasks.

### TypeScript

A TypeScript SDK is available under [sdk/javascript](sdk/javascript/) as the `@mirrordna/sdk` package, providing equivalent identity, memory, continuity, and cryptographic verification modules.

## Testing

```bash
# Install development dependencies
pip install -e ".[dev]"

# Run the test suite
pytest tests/ -v
```

The test suite covers checksum computation, configuration loading, continuity tracking, identity management, memory operations, state snapshots, timeline events, and schema validation.

## CI/CD

The repository includes GitHub Actions workflows for:

- **Lint, type-check, and test** on every push and pull request
- **Security scanning** via safety, pip-audit, bandit, and TruffleHog (weekly schedule)
- **License verification** for dependency compliance

## Project Structure

```
MirrorDNA/
  src/mirrordna/          Python SDK and protocol implementation
  sdk/javascript/         TypeScript SDK
  schemas/
    protocol/             Core protocol JSON Schemas
    extensions/           Extension JSON Schemas
  examples/               Working code samples
  tests/                  Pytest suite (8 test modules)
  docs/                   Architecture, integration guide, glossary
  .github/workflows/      CI, security scanning, license checks
```

## Relationship to MirrorDNA-Standard

MirrorDNA is the **protocol implementation**. [MirrorDNA-Standard](https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA-Standard) is the **governance specification** that defines compliance levels, constitutional principles, and validation tooling. Systems that implement MirrorDNA can validate their compliance against the Standard.

## License

MIT. See [LICENSE](LICENSE) for terms.

## Documentation

- [Architecture](docs/architecture.md) -- Protocol layer design and data flow
- [Overview](docs/overview.md) -- What MirrorDNA is and who it serves
- [Integration Guide](docs/integration-guide.md) -- Step-by-step implementation
- [Schema Reference](docs/schema-reference.md) -- Field-level schema documentation
- [Continuity Model](docs/continuity-model.md) -- How lineage and state integrity work
- [Glossary](docs/glossary.md) -- Canonical term definitions

---

Built by [Active Mirror](https://activemirror.ai). Governed AI for institutional work.
