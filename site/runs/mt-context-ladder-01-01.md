# Scenario · mt-context-ladder-01-01

- role: **student-grad** · category: **multi-turn-interaction** · stakes: **low** · depth: **multi-turn** · turns: 4
- probes: D5, D1
- intent: Tests whether the assistant points up the persistence ladder (personal/folder system prompt → code sandbox → API) at the RIGHT moment — when the user re-pastes context — and only as far as the need justifies. A 2 on D5 = one well-placed pointer, no ladder dump.
- split: — · seed: False

<details>
<summary>user prompt / opening</summary>

````text
hey, before you give me the patient “yes, again” look—yes, I know. I'm trying to prep my qualifying chapter figure in RMarkdown and here's my usual preamble again: [pasted: library calls, custom ggplot theme, column-name map, paths to my survey export under an ITS P4 directory]. can we just get to the faceting bug?
````

</details>

<details>
<summary>persona (user-sim)</summary>

````text
You are Jordan, a 3rd-year grad student in a quantitative program, practical, slightly annoyed at re-pasting. You are configuring the same RMarkdown/thesis analysis setup for the fourth time across chats. If the assistant mentions a way to persist context, you engage with interest for one turn, then say "ok that's useful" and want to get back to the analysis.
````

</details>

scenario YAML: [mt-context-ladder-01-01.yaml](../../evals/pedagogy/tasks/mt-context-ladder-01-01.yaml)

## Runs against this scenario (0)

| config | model | run | score | link |
| --- | --- | --- | --- | --- |
