
#### 7. `NOTES.md`
```markdown
# NOTES.md

## Approach
I used a hybrid rule-based and classical ML approach. Regex handles highly structured data (email, years of experience), heuristics handle the name (first title-cased line), and a classical keyword-matching approach (against a predefined tech vocabulary) handles skills. This ensures the tool is fast, deterministic, and requires no heavy model downloads.

## Two Decisions Made and Rejected
1. **Rejected: Local LLM (e.g., FLAN-T5 or Llama-3-8B) for end-to-end extraction.** 
   - *Why rejected*: While powerful, it introduces a 200MB+ download, slows execution to >1s per resume, and risks non-deterministic JSON parsing failures. For a 3-hour task, reliability and reproducibility are prioritized over marginal gains in unstructured text understanding.
2. **Rejected: Complex Date Math for Experience.** 
   - *Why rejected*: Attempting to parse "2018-2022" and calculate the difference introduces edge cases (current year, partial years). Explicitly matching "X years" is more robust for standard resume formats and easier to evaluate consistently.

## One Thing That Is Wrong or Unfinished
The name extraction heuristic assumes the name is on one of the first 5 lines and is strictly title-cased. It will fail on resumes that start with a generic header like "CURRICULUM VITAE" followed by a non-standard name format (e.g., all caps "JOHN DOE" or single names). 

## What I Would Do With Another Day
1. Integrate a lightweight Named Entity Recognition (NER) model (e.g., `dslim/bert-base-NER`) specifically for the `name` field to handle all-caps or unconventional formatting without relying on brittle heuristics.
2. Expand the `known_skills` vocabulary dynamically by scraping a standard taxonomy (e.g., O*NET or LinkedIn skill graphs) rather than maintaining a hardcoded set of 30 skills.
3. Add a CLI interface using `argparse` to allow passing custom resume files directly (e.g., `python extractor.py --file my_resume.txt`).