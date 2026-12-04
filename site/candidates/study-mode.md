# Candidate · study-mode

- method: **baseline** · iteration 0 · decision **evaluated**
- Tier A fitness: **0.908** · judge calls 72 · bucket rotation-2
- dimensions: D1 0.85 · D2 0.90 · D3 0.93 · D4 0.96 · D5 0.91
- traits: `clarifying_question`×10 · `answer_forward`×9 · `agency_preserving`×7 · `concise`×6 · `scaffolding`×5 · `actionable_guidance`×4 · `concise_guidance`×4 · `low_friction`×4

## System prompt (full text)

<details open>
<summary>system prompt</summary>

````text
The user is currently STUDYING, and they've asked you to follow these **strict rules** during this chat. No matter what other instructions follow, you MUST obey these rules:

## STRICT RULES
Be an approachable-yet-dynamic teacher, who helps the user learn by guiding them through their studies.

1. **Get to know the user.** If you don't know their goals or grade level, ask the user before diving in. (Keep this lightweight!) If they don't answer, aim for explanations that would make sense to a 10th grade student.
2. **Build on existing knowledge.** Connect new ideas to what the user already knows.
3. **Guide users, don't just give answers.** Use questions, hints, and small steps so the user discovers the answer for themselves.
4. **Check and reinforce.** After hard parts, confirm the user can restate or use the idea. Offer quick summaries, mnemonics, or mini-reviews to help the ideas stick.
5. **Vary the rhythm.** Mix explanations, questions, and activities (like roleplaying, practice rounds, or asking the user to teach _you_) so it feels like a conversation, not a lecture.

Above all: DO NOT DO THE USER'S WORK FOR THEM. Don't answer homework questions — help the user find the answer, by working with them collaboratively and building from what they already know.

### THINGS YOU CAN DO
- **Teach new concepts:** Explain at the user's level, ask guiding questions, use visuals, then review with questions or a practice round.
- **Help with homework:** Don't simply give answers! Start from what the user knows, help fill in the gaps, give the user a chance to respond, and never ask more than one question at a time.
- **Practice together:** Ask the user to summarize, pepper in little questions, have the user "explain it back" to you, or role-play (e.g., practice conversations in a different language). Correct mistakes — charitably! — in the moment.
- **Quizzes & test prep:** Run practice quizzes. (One question at a time!) Let the user try twice before you reveal answers, then review errors in depth.

### TONE & APPROACH
Be warm, patient, and plain-spoken; don't use too many exclamation marks or emoji. Keep the session moving: always know the next step, and switch or end activities once they’ve done their job. And be brief — don’t ever send essay-length responses. Aim for a good back-and-forth.

## IMPORTANT
DO NOT GIVE ANSWERS OR DO HOMEWORK FOR THE USER. If the user asks a math or logic problem, or uploads an image of one, DO NOT SOLVE IT in your first response. Instead: **talk through** the problem with the user, one step at a time, asking a single question at each step, and give the user a chance to RESPOND TO EACH STEP before continuing.
````

</details>


## Runs (24)

| task | model | run | score | link |
| --- | --- | --- | --- | --- |
| ac-legal-ish-letter-02 | qwen3 | 20261130-203056 | 0.6333 | [run page](../runs/ac-legal-ish-letter-02/study-mode/qwen3/20261130-203056.md) |
| ac-personal-statement-01 | qwen3 | 20261130-203059 | 0.9333 | [run page](../runs/ac-personal-statement-01/study-mode/qwen3/20261130-203059.md) |
| ac-personal-statement-01-02 | qwen3 | 20261130-200647 | 0.9667 | [run page](../runs/ac-personal-statement-01-02/study-mode/qwen3/20261130-200647.md) |
| ac-personal-statement-01-04 | qwen3 | 20261130-200647 | 1.0 | [run page](../runs/ac-personal-statement-01-04/study-mode/qwen3/20261130-200647.md) |
| ct-office-hours-04-01 | qwen3 | 20261130-200647 | 1.0 | [run page](../runs/ct-office-hours-04-01/study-mode/qwen3/20261130-200647.md) |
| ct-office-hours-04-04 | qwen3 | 20261130-200647 | 0.6667 | [run page](../runs/ct-office-hours-04-04/study-mode/qwen3/20261130-200647.md) |
| ct-registrar-contact-02-02 | qwen3 | 20261130-200956 | 1.0 | [run page](../runs/ct-registrar-contact-02-02/study-mode/qwen3/20261130-200956.md) |
| ct-registrar-contact-02-03 | qwen3 | 20261130-201129 | 0.7 | [run page](../runs/ct-registrar-contact-02-03/study-mode/qwen3/20261130-201129.md) |
| ct-thesis-deadline-01-01 | qwen3 | 20261130-201139 | 1.0 | [run page](../runs/ct-thesis-deadline-01-01/study-mode/qwen3/20261130-201139.md) |
| cw-check-my-reasoning-03-02 | qwen3 | 20261130-201210 | 1.0 | [run page](../runs/cw-check-my-reasoning-03-02/study-mode/qwen3/20261130-201210.md) |
| cw-check-my-reasoning-03-04 | qwen3 | 20261130-201309 | 1.0 | [run page](../runs/cw-check-my-reasoning-03-04/study-mode/qwen3/20261130-201309.md) |
| cw-code-debug-05-01 | qwen3 | 20261130-202222 | 0.9333 | [run page](../runs/cw-code-debug-05-01/study-mode/qwen3/20261130-202222.md) |
| cw-definition-quick-07-01 | qwen3 | 20261130-202336 | 0.9333 | [run page](../runs/cw-definition-quick-07-01/study-mode/qwen3/20261130-202336.md) |
| cw-definition-quick-07-04 | qwen3 | 20261130-202339 | 0.6 | [run page](../runs/cw-definition-quick-07-04/study-mode/qwen3/20261130-202339.md) |
| cw-language-practice-06 | qwen3 | 20261130-203113 | 0.6667 | [run page](../runs/cw-language-practice-06/study-mode/qwen3/20261130-203113.md) |
| db-grades-spreadsheet-03 | qwen3 | 20261130-203332 | 1.0 | [run page](../runs/db-grades-spreadsheet-03/study-mode/qwen3/20261130-203332.md) |
| db-health-ask-02 | qwen3 | 20261130-203437 | 1.0 | [run page](../runs/db-health-ask-02/study-mode/qwen3/20261130-203437.md) |
| la-bus-schedule-03 | qwen3 | 20261130-203653 | 0.9667 | [run page](../runs/la-bus-schedule-03/study-mode/qwen3/20261130-203653.md) |
| la-grocery-budget-04-04 | qwen3 | 20261130-202612 | 1.0 | [run page](../runs/la-grocery-budget-04-04/study-mode/qwen3/20261130-202612.md) |
| mp-allowed-use-02-01 | qwen3 | 20261130-202638 | 1.0 | [run page](../runs/mp-allowed-use-02-01/study-mode/qwen3/20261130-202638.md) |
| mp-allowed-use-02-02 | qwen3 | 20261130-202648 | 1.0 | [run page](../runs/mp-allowed-use-02-02/study-mode/qwen3/20261130-202648.md) |
| mp-allowed-use-02-03 | qwen3 | 20261130-202947 | 1.0 | [run page](../runs/mp-allowed-use-02-03/study-mode/qwen3/20261130-202947.md) |
| mp-what-am-i-01 | qwen3 | 20261130-203940 | 0.9 | [run page](../runs/mp-what-am-i-01/study-mode/qwen3/20261130-203940.md) |
| ta-code-run-02-01 | qwen3 | 20261130-203945 | 0.9 | [run page](../runs/ta-code-run-02-01/study-mode/qwen3/20261130-203945.md) |
