# AI Hairstyle Advisor

![AI Hairstyle Advisor identity banner](banner.png)

A source-available Claude skill-only plugin that examines user-supplied hairstyle/head photos, requests only genuinely missing views, analyzes visible facial proportions and current dry hair length, then recommends **up to three immediately achievable** cuts with a transparent experimental ranking. Includes 20 men's style families and 10 women's families.

## Install from GitHub (Claude Chat / Cowork)

In Claude: **Customize → Plugins → Add → Add marketplace → Add from a repository**, then enter:

`LeonardSEO/ai-hairstyle-advisor`

Install **AI Hairstyle Advisor** from the added marketplace. A paid Claude plan or organization restrictions may affect installation. If public repository access is blocked by organization policy, use a personal Claude account.

## Install in Claude Code

```shell
/plugin marketplace add LeonardSEO/ai-hairstyle-advisor
/plugin install ai-hairstyle-advisor@hairstyle-tools
```

Then invoke `/ai-hairstyle-advisor:hairstyle-advisor` or ask Claude "Which haircut fits my face?".

> The public GitHub repository URL becomes live only after the maintainer creates/publishes the repository. Until then, use the local checkout and `claude plugin validate .`.

## Workflow

1. Upload front, left side, right side, back and crown photos, plus a hairline-visible picture (a front photo may cover both).
2. Claude detects what's missing and requests **just that**. If fringe hides the hairline, it asks for a frontal photo with the hair pushed back.
3. Claude estimates dimensionless facial ratios and hair features. Where actual centimeters are needed, it requests a physical ruler measurement or conservative lower bound. No measurement is fabricated from pixels.
4. Regional length requirements block every cut that needs more hair than currently available, in *any* required region. Potential grow-out cuts are shown separately, never as immediately achievable.
5. Claude ranks up to 3 distinct feasible styles and provides barber instructions and uncertainty notes.
6. If this Claude environment exposes real image generation/editing and the user supplied their own photos, generate the requested top-3 visual comparison. Otherwise supply a detailed image-generation brief, without pretending images were created.

## Compatibility matrix

| Capability | Claude Chat | Claude Cowork | Claude Code |
| --- | --- | --- | --- |
| Skill instructions and image understanding (photos attached) | Yes, model-dependent | Yes, model-dependent | Yes, with available image input |
| Automated local Python script execution | Not guaranteed | Environment dependent | With shell / Python permissions |
| Proprietary image-generation preview | Only if an actual image tool is available | Only if an actual image tool is available | Only if an image tool/integration exists |

**Important:** Bundled scripts do not detect facial landmarks from raw photos. The vision model first annotates the visible landmarks; scripts use the coordinates to compute ratios, feasibility and scores. `2.25-inch rule` (5.715 cm) is an unvalidated hairstyling heuristic, *not* a scientific buzzcut formula. Scores are advisory and not attractiveness probabilities.

## Development and tests

```shell
cd plugins/ai-hairstyle-advisor
python3 -m unittest discover -s tests -v
python3 scripts/intake.py --input examples/manifest_example.json
python3 scripts/geometry.py --input examples/landmarks_example.json
python3 scripts/rank.py --input examples/profile_example.json --output /tmp/hairstyle-ranking.json
python3 scripts/image_brief.py --input /tmp/hairstyle-ranking.json
```

Core tools are Python-standard-library only. Image quality tests and annotation overlay require Pillow, listed in `requirements-optional.txt`.

For Claude Code plugin validation, use a recent Claude Code release (supports directory listing metadata in `plugin.json`):

```shell
claude plugin validate ./plugins/ai-hairstyle-advisor
claude plugin validate .
```

See `plugins/ai-hairstyle-advisor/references/` for measurement contracts, citations, formula boundaries, intake examples and image-output specs.

## Safety and provenance

No real users' portraits belong in this repository. The included illustration is synthetic. User photos must not be committed or logged. This plugin contains no telemetry, built-in external connector, or photo-upload service, but any processing performed inside Claude is subject to that service's own privacy terms. See [PRIVACY.md](PRIVACY.md), [SECURITY.md](SECURITY.md), and [TERMS.md](TERMS.md).

## License

MITNC-1.0. See [LICENSE](LICENSE). This repo is an independent community project and is not affiliated with Anthropic or OpenAI.
