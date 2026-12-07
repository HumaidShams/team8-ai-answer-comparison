# Experiment Protocol

## 1. Build the question set

Create a balanced set of programming and software-documentation questions. For every question, record the topic, expected answer, official source, source access date, and two independent reviewers when possible.

## 2. Define the two conditions

- **Standard:** ask the model the question without supplying the official documentation.
- **Documentation-grounded:** provide the relevant official documentation and ask the model to answer using that source.

Keep the wording, model settings, and date of each run in the experiment log.

## 3. Record responses

Save each response with its question ID, model name, condition, model/version, prompt, response text, run date, and any error message. Do not overwrite an earlier response when a prompt is rerun.

## 4. Human scoring

Use the team’s agreed rubric. At minimum, record correctness, completeness, unsupported claims, grounding, uncertainty, reviewer name, and notes. Have two team members independently review at least 20 percent of the questions and discuss disagreements.

## 5. Report results

Run `src/score_responses.py` after the scoring columns are completed. Include the number of responses scored, the comparison between models and conditions, reviewer agreement, limitations, and representative examples. Do not report placeholder rows as experimental findings.

## 6. Reproducibility checklist

- Record model names and versions.
- Record prompt text and documentation versions or URLs.
- Record run dates and failed requests.
- Keep raw responses separate from edited summaries.
- Keep the final chart numbers identical in the report and presentation.
