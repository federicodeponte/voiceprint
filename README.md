# VoicePrint

**Remember who you met, without having to take notes.**

VoicePrint explores whether a wearable recorder can help someone reconstruct the people they encountered at an event, using local, consent-based speaker recognition. Instead of retaining a transcript of everything that happened, the proposed output is a small, editable recap of audible, opted-in contacts.

This is a research handoff, not a finished app or a validated identification system. The project is not actively maintained by its original creator. Contributions and independent replications are welcome.

## How the concept works

1. Participants explicitly opt in and provide a short enrollment recording.
2. The wearer starts a recording only in a setting where all affected people have agreed to it.
3. Local processing separates speakers, rejects overlapping or ambiguous evidence, and compares eligible speech to the event-specific opt-in roster.
4. The wearer reviews a tentative recap, corrects mistakes, and can delete recordings and results. Unrecognized speakers remain unknown.

Hearing a voice is not proof of a conversation, a meeting, a relationship, or physical proximity. Never interpret this output as attendance or social-network ground truth.

## What is included

- [Research concept and architecture](docs/CONCEPT.md)
- [Evidence and reproducibility protocol](docs/RESEARCH.md), including negative results
- [Privacy and consent requirements](docs/PRIVACY.md)
- An executable historical grouping-policy comparator operating on precomputed arrays, with synthetic-only tests. There is no recorder, enrollment database, trained model or audio-to-recap pipeline in this release.
- [Contribution guide](CONTRIBUTING.md) and MIT license for the included project code and documentation.

## Quick start

Requires Python 3.10+ and NumPy. No audio, network access at runtime, model downloads, credentials or real voice profiles are needed for the tests.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The included comparator is research code; passing synthetic tests does not establish recognition accuracy or safety on real recordings.

## Status

The December 7, 2026 development result was 3/4 recall and 3/3 precision for the retained comparator at roster size 40, across two public wearable development sessions. The sample is far too small to establish either metric in deployment. Independent wearer- and session-disjoint evaluation and physical recorder testing remain outstanding. **Do not deploy this as a reliable contact-recognition system.**

MIT licensed; third-party datasets and models are not included and retain their own terms.
