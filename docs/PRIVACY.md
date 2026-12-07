# Privacy requirements

Voice recordings and speaker embeddings can identify people and must be treated as sensitive. The following are design requirements, not features implemented by this release.

- Obtain explicit, informed consent for recording and separately for voice enrollment from all affected people. Do not record if agreement is absent or withdrawn.
- Keep a limited, event-specific opt-in roster; never perform open-world identification, identity lookup or nonconsensual tracking.
- Use visible recording status and accessible stop/withdrawal controls.
- Process locally; minimize retention; encrypt recordings, embeddings and recaps at rest. Do not upload or share by default.
- Allow inspection, correction, withdrawal and deletion of recordings, embeddings, caches and derived results. Verify deletion behavior, including backups.
- Use synthetic or appropriately licensed and consented research fixtures for development. Do not commit voices, real identifiers, secrets or participant records.
- Review local recording, data protection and biometric rules before any real-world study.

This repository contains no participant data and makes no compliance or deployment-readiness claim.
