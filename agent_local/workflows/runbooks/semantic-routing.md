# Compare semantic skill routing

The project-local wrapper compares classifier suggestions with the existing
router. Use the comparison to inspect ambiguous requests while retaining the
agent's responsibility to select the applicable workflows.

Run from the repository root:

```sh
python3 tools/route_compare.py "Brief task description"
python3 tools/route_compare.py "Brief task description" --offline
```

The first command sends the supplied task description and the canonical skill
names and descriptions to classifier.dev. Supply a concise summary suitable
for that service. The wrapper reads the shared and project-local catalog used
by `agentctl`; harness-only installations are not automatically added to it.
It sends no manuscript files, diffs, credentials, or conversation history.

Comparison is the only mode. The JSON contains:

- `baseline`: the existing router's selected skills and dependency profiles.
- `explicit_requirements`: named skills and every matching local/shared rule,
  including matches the existing first-match router may omit in compound tasks.
- `classifier.suggestions`: applicable skills above the confidence threshold.
- `classifier.review`: uncertain decisions, including missing confidence.

Each skill receives an independent applicable, not-applicable, or unclear
decision in one batch request. This permits multiple suggestions or no applicable
skill. A default threshold of 0.8 determines which decisions need review; this
value has not been calibrated on this repository. The agent must interpret
matching rules in context and apply the repository's instruction hierarchy.

Classifier suggestions authorize no actions and do not change the baseline.
The wrapper never provisions dependencies, edits the shared router, or executes
a selected skill. Network errors, malformed results, and the default five-second
request timeout preserve the baseline and report `fallback`. Offline mode
makes no request. Use `--timeout` and `--threshold` to adjust these settings.

## Evaluate routing

The small synthetic fixture covers unrelated requests, paraphrases, named
skills, mandatory workflows, and compound tasks. Its expected skill sets are
initial review targets; revise them when the intended workflow changes.

```sh
python3 tools/route_compare.py --evaluate tools/fixtures/routing_cases.json --offline
python3 tools/route_compare.py --evaluate tools/fixtures/routing_cases.json --record
python3 -m unittest discover -s tools/tests -p test_route_compare.py -v
```

Live evaluation sends one batch per task. The report compares raw classifier
suggestions and baseline selections with the expected sets, using exact matches,
precision, and recall. It excludes unavailable classifier responses from
classifier metrics and reports the evaluated count. Review decisions remain
visible but are not counted as confident suggestions. These measurements assess
candidate selection, not an automatic routing policy.

`--record` appends JSON to
`.agent-runtime/routing/comparisons.jsonl`. Records contain query and catalog
hashes, skill selections, scores, serving model metadata, and elapsed time.
They omit raw task descriptions and skill descriptions. The runtime directory
is ignored by Git. Repeat live evaluations to assess model variability before
considering automatic integration.
