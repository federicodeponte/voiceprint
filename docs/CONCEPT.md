# Concept

The problem: after a conference or gathering, people often cannot remember everyone they encountered. VoicePrint asks whether a private, consent-based wearable event recap can reduce that memory burden without storing conversational content indefinitely.

Proposed system: explicit opt-in roster -> visible recording start/stop -> local speech segmentation and diarization -> solo-speech evidence -> conservative roster matching or unknown -> human review -> local deletion.

The current code starts at the precomputed segmentation and embeddings stage only. The proposed recorder, local model integration, enrollment, review interface, consent workflow and deletion lifecycle are not part of this release.

Product constraints:
- Optimize for correct tentative contacts, not maximum names.
- Treat overlap as insufficient identity evidence.
- Do not search public voice databases or identify people outside the opt-in roster.
- Do not infer who spoke directly to the wearer merely from audible presence.
- Allow a user to correct or discard the entire recap.
- No passive all-day recording, hidden recording, workplace surveillance or attendance enforcement.

Open work: independent accuracy validation, robust unknown rejection, target hardware validation, usable consent UX, encrypted storage and verified deletion.
