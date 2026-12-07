# Research handoff

## December 7, 2026: exploratory development results

Two public wearable development sessions, roster size 40. Counts are pooled observations, not independent trials.

| Metric | Retained comparator | Denser speech windows |
| --- | ---: | ---: |
| Audible-contact precision | 3/3 | 3/4 |
| Audible-contact recall | 3/4 | 3/4 |
| Unenrolled solo turns falsely named | 0/17 | 2/17 |
| Contacts added solely on overlap, paired edits | 0/4 | 0/4 |

Denser windows did not recover any additional contacts and introduced false positives. The previous comparator was retained. These figures come from the recorded project checkpoint, not a rerun in this repository; the exact evaluation artifacts and latest full pipeline are not included. Neither method has established generalization. Five software recorder preflight checks passed, but authorized physical recorder testing remained pending.

## Proposed evaluation protocol

Use appropriately licensed, consented public wearable speech with ground truth, and a disjoint evaluation set at the intended roster size. Separate enrollment, development and evaluation, including wearer identities and conversation families. Freeze models, preprocessing, thresholds and scoring code before evaluation. Report numerators, denominators, sample sizes, session-level uncertainty, failures and sensitivity to roster size. Do not treat correlated frames as independent participants.

Original release targets: at least 95% audible-contact precision and 85% recall; no more than 1% falsely named unenrolled solo turns; zero overlap-only contact additions in the evaluation. A zero observed error in a small sample is not proof of zero underlying risk. Also require authorized end-to-end testing on intended recording hardware, opt-in, review, withdrawal and deletion.

Historical comparator parameters: merge floor 0.84, score floor 0.25, minimum solo evidence 6 seconds, identity margin 0.05. These are development settings, not validated production defaults. The comparator assumes normalized embeddings, a roster of at least two entries, aligned boolean activity and 10 ms frames. It is not the entire frozen scorer.

## Dataset leads (not redistributed)

- EasyCom: https://github.com/facebookresearch/EasyComDataset ; Donley et al., https://arxiv.org/abs/2107.04174 . Dataset CC BY-NC 4.0; check current terms. Session-local role IDs do not establish cross-session wearer identity.
- EgoCom: https://github.com/facebookresearch/EgoCom-Dataset . Check media access and data-specific rights separately from repository licensing.
- MMCSG: https://www.chimechallenge.org/challenges/chime8/task3/data . Access and dataset agreement required.
- GiN: https://github.com/ImperialCollegeLondon/sap-ic-gin . Verify acquisition, rights and timing truth.

No audio, transcripts, personal identities, embeddings, raw annotations, third-party models or private pilot artifacts are distributed. Independent reproduction requires obtaining authorized datasets and reconstructing the missing evaluation adapter. Synthetic tests establish only basic comparator behavior.
