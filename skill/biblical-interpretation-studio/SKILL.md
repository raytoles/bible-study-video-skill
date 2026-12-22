---
name: biblical-interpretation-studio
description: "Create a paper-first Bible-study project from a passage: interpretation paper, inductive study, PowerPoint, and video script. Use when one passage and life application must stay consistent across formats."
license: MIT
---

# Biblical Interpretation Studio

Create one coherent Bible-study project in which the approved paper is the source of truth for every later artifact.

## Spiritual foundation

At the beginning of a new project, briefly encourage the user to:

1. Pray for the Lord's help to interpret His Word faithfully, for the Holy Spirit's guidance, and for honest life application.
2. Read the selected Scripture and its surrounding context before relying on AI analysis.
3. Pursue sound training, including How to Share the Gospel and Biblical Interpretation through [First Baptist Church of Glenarden International's The Institutes](https://fbcglenarden.org/the-institutes).

Treat this skill as an aid to study, not a substitute for prayer, Scripture, the Holy Spirit's guidance, sound teaching, pastoral counsel, or human responsibility to verify the interpretation. Do not make the encouragement a mechanical barrier when the user is continuing an existing project.

## Intake

Confirm or reasonably infer:

- Scripture passage and translation. Default to the KJV when no translation is specified.
- Exact verse text when a copyrighted translation will be reproduced and the user has not supplied an authorized source. Otherwise use verse references, brief quotations, and accurate paraphrase.
- Author or presenter name. Ask when it is not provided.
- Audience, desired duration, and whether the project is for a class, church group, or online audience. Default to a ten-minute presentation.
- One shared title for the presentation and video. Ask for one when it is not provided, or propose a concise title for approval.
- The user's life application. Never invent a personal experience, conviction, testimony, relationship, or action.
- Presentation direction, including the requested visual style and user-selected theme colors with hex codes. If no palette is supplied, use the house default: Warm Ivory (`#FFFFF0`) or Palace Gold (`#D4AF37`) text over Deep Aubergine (`#2E0854`). Honor an attached title-page image when the user supplies one, while preserving subject recognition and readable title treatment.
- The output folder, or whether the user wants to be asked where to save the project.

If the user has not supplied a life application, research and outline the passage, then ask a short reflection interview:

1. What part of the passage challenges, comforts, or convicts you?
2. Where have you seen this issue in your family, church, work, or personal life?
3. What did you do, or what do you wish you had done differently?
4. What specific change will you make?
5. What closing truth or phrase do you want the audience to remember?

Do not finalize the paper, deck, or video script until the user has either answered or explicitly asked for a non-personal application.

## Project folder

Use an output root the current host can access. If the user does not name one, use a `bible-study-projects` folder under the current working directory. Run `scripts/create_project.py` to create the scaffold. Do not overwrite an existing project unless the user explicitly requests an update.

## Lean defaults

- Use the approved paper as the single content source and update only the artifacts the user requests.
- Treat the Ephesians 4:25–27 v2 project as the house-style benchmark for presentation structure, image-led design, typography, spoken-script flow, and production restraint. Visual design, imagery, and palette may change with the passage.
- Research the immediate context and only the author, audience, date, place, and climate details needed for the paper sections. Expand to broader context only when it materially clarifies the passage or the user asks for it.
- Reuse existing project visuals and layouts when suitable. Generate new visuals only when the presentation needs them.
- Do not create duplicate formats or intermediate deliverables. The HeyGen narration is a `.txt` file only.
- Create a YouTube description only when the user requests one.
- Never spend paid video, avatar, voice, or publishing credits without confirmation.

## Required order

1. Read [references/course-method.md](references/course-method.md) and research the passage.
2. Create the biblical interpretation paper first, following [references/paper.md](references/paper.md).
3. Present the paper for review. Treat it as the canonical content source after approval.
4. Create the inductive study document using [references/inductive-study.md](references/inductive-study.md).
5. Create the PowerPoint from the approved paper using [references/presentation.md](references/presentation.md) and the v2 Ephesians benchmark in [references/ephesians-example.md](references/ephesians-example.md).
6. Create the HeyGen script from the approved paper using [references/heygen-video.md](references/heygen-video.md) and the Ephesians benchmark in [references/ephesians-example.md](references/ephesians-example.md).
7. Run the quality checks below and place all artifacts in the same project folder.

Do not introduce new factual claims in the presentation or video script that are absent from the approved paper. If later research changes a conclusion, revise the paper first and then propagate the change.

## Research standards

- Work from the passage outward: immediate context, chapter, book, and relevant whole-Bible context.
- Identify literary form and atmosphere before interpreting.
- Research only historical, geographical, social, religious, and political conditions that materially clarify the passage.
- Use Strong's numbers and original-language terms carefully. Match Hebrew or Aramaic to the Old Testament and Greek to the New Testament. Do not treat a lexicon gloss as the meaning in every context.
- Use cross-references in their own contexts. Scripture should illuminate Scripture, not function as a list of matching words.
- Distinguish textual observations, well-supported conclusions, and scholarly possibilities.
- Cite sources in the paper and speaker notes. Prefer the passage text, reliable lexicons, Bible dictionaries, atlases, study Bibles, and reputable commentaries.
- Do not fabricate dates, population estimates, customs, author biographies, etymologies, or denominational conclusions.
- Do not reproduce an unprovided copyrighted Bible translation in full. Use authorized supplied text, verse references, brief quotations, or accurate paraphrase. Change translations only with the user's agreement.

For a parable, also read [references/parable-mode.md](references/parable-mode.md).

## Life application consistency

The same authentic application must appear in all four deliverables, adapted to each format:

- Paper: a developed first-person section of approximately one page when the assignment calls for it.
- Inductive study: reflection questions, action steps, and prayer grounded in the user's application.
- PowerPoint: one focused life-application slide plus fuller speaker notes; add a present-day action slide when the approved paper supports it.
- HeyGen script: a concise, natural first-person reflection and a specific action.

Preserve the user's voice and level of disclosure. Remove names or identifying details when the user wants privacy.

## Deliverables

Create:

- A polished biblical interpretation paper in `.docx`.
- A polished inductive Bible study in `.docx`.
- A modern, bold, image-led 16:9 PowerPoint in `.pptx` with speaker notes.
- A HeyGen-ready script in `.txt` only, at most 5,000 characters including spaces.
- A concise YouTube description in `.txt` only when requested.
- A `sources.md` file and a project manifest.

When the platform provides dedicated document, presentation, research, image, or inductive-study tools, use them. Otherwise create equivalent editable files with available local tooling. Render and inspect final Word documents and every PowerPoint slide before delivery.

## HeyGen limit

Use the successful Ephesians script length of about 3,950 characters as the ordinary pacing benchmark. Aim for 3,800 to 4,300 characters for most lessons; use up to 4,800 only when the passage genuinely needs it. Never pad a script to approach the limit. Verify the final text with:

`python scripts/check_heygen_script.py <script-path> --max 5000`

Do not count on a word estimate. The character check is required.

## Final quality gate

Before delivery, confirm:

- The paper follows the Ephesians final-paper structure: title and passage, passage text, transpose, key words, immediate context, 5 W's and H with a brief author biography, climate of the times, life application, and sources.
- The inductive study contains Observation, Interpretation, Correlation, and Application and follows the requested translation.
- The deck uses the approved paper, contains no unsupported claims, has readable speaker notes, and has no clipped or overlapping objects.
- The video script is natural when spoken aloud, includes the user's life application, and is no more than 5,000 characters.
- Names, dates, references, verse numbers, Strong's numbers, and translation labels agree across every artifact.
- All requested files are in the project folder and the source files remain unchanged.

Read [references/ephesians-example.md](references/ephesians-example.md) whenever creating or revising a presentation, HeyGen script, or video plan. It is the reusable quality benchmark, not a source of theology or personal application for other passages.

For installation or import into another platform, read [references/platform-setup.md](references/platform-setup.md).

