# AI Answer Comparison and Fact-Checking Assistant

Team 8 project for CSC 659-859, Fall 2026.

## Project purpose

This repository contains the experiment materials for comparing two GenAI models on programming and software-documentation questions. The project checks model responses against a verified answer key and official documentation.

The evaluation focuses on:

- correctness;
- completeness;
- unsupported or contradicted claims;
- documentation grounding and citation quality;
- uncertainty or abstention; and
- agreement between the two models.

## Repository contents

```text
data/questions_template.csv     Question and answer-key template
data/responses_template.csv     Model-response and human-scoring template
src/score_responses.py          Metrics and comparison script
docs/experiment_protocol.md     Reproducible experiment procedure
requirements.txt                Python dependencies
```

## How to use

1. Copy `data/questions_template.csv` and add the team’s verified questions, expected answers, official sources, and source dates.
2. Copy `data/responses_template.csv` and add the responses from Model A and Model B.
3. Complete the human-review columns using the team’s scoring rubric.
4. Run:

```bash
python src/score_responses.py --input data/responses_template.csv
```

The script prints a summary table. It does not invent results and does not replace human verification. The final presentation and report should use only results produced from the team’s actual experiment.

## Team

- Humaid Shams Khan — team lead and report/presentation integration
- Nikita Shanker — questions, answer keys, documentation, and citations
- Mebrahtu Asfaha — rubric, scoring, metrics, charts, and review agreement
- Viraj Hingu — experiment pipeline, model-response logging, and reproducibility

## Important limitation

This is an evaluation prototype for the class project, not a production fact-checking system. Model versions, prompts, selected questions, source quality, and human scoring can affect the results.
