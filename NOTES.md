# NOTES.md

## Approach

I used a lightweight, hybrid rule-based information extraction approach.

- **Regex:** Extracts structured information such as email addresses and explicitly stated years of experience.
- **Heuristics:** Identifies the candidate's name by examining title-cased lines near the beginning of the resume.
- **Dictionary-based keyword matching:** Extracts technical skills by matching resume content against a predefined technology vocabulary.

This approach prioritizes speed, deterministic results, reproducibility, and minimal dependencies. It also avoids downloading or loading large language models for a relatively straightforward extraction task.

## Two Decisions Made and Rejected

1. **Rejected: Using a local LLM (e.g., FLAN-T5 or Llama) for end-to-end extraction.**

   - **Why rejected:** Although LLMs can handle unstructured text and varied resume formats better, they introduce additional dependencies, model storage requirements, memory consumption, and inference latency. They can also produce inconsistent output formats, requiring additional validation and error handling. Given the limited scope and three-hour development window, a deterministic approach was more practical.

2. **Rejected: Calculating experience using employment dates.**

   - **Why rejected:** Parsing employment periods such as `2018–2022` and calculating total experience introduces additional complexity, including overlapping employment periods, gaps, ongoing positions, and partial dates. For this implementation, extracting explicitly stated experience (e.g., "3 years of experience") provides a simpler and more predictable approach.

## One Thing That Is Wrong or Unfinished

The name extraction heuristic assumes that the candidate's name appears within the first five lines and follows title-case formatting.

This can fail when resumes begin with generic headings such as "CURRICULUM VITAE", or when names use all-uppercase formatting (e.g., "JOHN DOE"), non-standard capitalization, or single-word formats.

As a result, name extraction is currently less reliable than the regex-based email extraction.

## What I Would Do With Another Day

1. **Improve name extraction:** Evaluate a lightweight Named Entity Recognition (NER) model, such as `dslim/bert-base-NER`, against a more diverse resume dataset. Compare its performance with the existing heuristic before deciding whether the additional dependency is justified.

2. **Expand the skills vocabulary:** Extend the predefined skills dictionary using established taxonomies such as O*NET. Add support for skill aliases, variations, and common abbreviations to improve matching coverage.

3. **Add a CLI interface:** Integrate Python's `argparse` module to support custom resume files and make the extractor easier to use from the command line (e.g., `python extractor.py --file my_resume.txt`).