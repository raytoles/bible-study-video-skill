# Biblical Interpretation Studio

Create one coherent Bible-study project from a Scripture passage: a biblical interpretation paper, an inductive study, a presentation, and a natural video script. The approved paper remains the source of truth, so the message, key words, historical context, and life application stay consistent in every format.

> The method is modeled on the Ephesians 4:25–27 project, “Speak Truth, Settle Anger, Shut the Door,” and follows the structure of the biblical interpretation class final paper.

![An open Bible flowing into a paper, presentation, and video](training/assets/scripture-to-screen-hero.png)

## What the skill creates

| Deliverable | Purpose |
|---|---|
| Biblical interpretation paper (`.docx`) | Canonical interpretation with passage, transpose, key words, context, 5 W's and H, climate, application, and sources |
| Inductive Bible study (`.docx`) | Observation, Interpretation, Correlation, and Application worksheet |
| PowerPoint (`.pptx`) | Modern 16:9 teaching deck with concise slide copy and speaker notes |
| HeyGen-ready narration (`.txt`) | Natural spoken script, no stage directions, at most 5,000 characters |
| Project sources and manifest | Traceability, status, and cross-artifact consistency |

```mermaid
flowchart LR
    A[Passage + translation] --> B[Research + life application]
    B --> C[Interpretation paper]
    C --> D{User approves paper}
    D --> E[Inductive study]
    D --> F[PowerPoint]
    D --> G[Video script]
```

The approval gate matters. If research or interpretation changes later, update the paper first and then propagate the change.

## Gold-standard example

The complete Ephesians 4:25–27 example is in [`examples/ephesians-4-25-27`](examples/ephesians-4-25-27/):

- [Biblical interpretation paper](examples/ephesians-4-25-27/Rayette%20Toles-Abdullah%20Project%20Scripture%20Ephesians%204%2025-27.docx)
- [Inductive Bible study](examples/ephesians-4-25-27/Ephesians%204%2025-27%20Inductive%20Bible%20Study.docx)
- [PowerPoint v2](examples/ephesians-4-25-27/Ephesians%204%2025-27%20Presentation%20v2.pptx)
- [HeyGen-ready script](examples/ephesians-4-25-27/Ephesians%204%2025-27%20HeyGen%20Video%20Script.txt)
- [Finished video](examples/ephesians-4-25-27/Ephesians%204_25-27%20_%20Speak%20Truth%2C%20Settle%20Anger%2C%20Shut%20the%20Door%20_%20Biblical%20Interpretation.mp4)
- [Structured study data](examples/ephesians-4-25-27/study.json)

Use the example for structure, pacing, typography, and consistency. Do not reuse its theology, historical claims, or personal application for another passage.

![Overview of the 13-slide Ephesians 4:25–27 v2 presentation](skill/biblical-interpretation-studio/assets/ephesians-gold-standard/ephesians-v2-overview.jpg)

## Before you begin

### Begin before the prompt

1. **Pray.** Ask the Lord to help you interpret His Word faithfully, to lead you by the Holy Spirit, and to help you apply the passage honestly in your life application.
2. **Read the Scripture.** Read the selected passage and its surrounding context before asking AI to analyze or adapt it.
3. **Pursue sound training.** Consider taking **How to Share the Gospel** and **Biblical Interpretation** through [First Baptist Church of Glenarden International's The Institutes](https://fbcglenarden.org/the-institutes). The Institutes offers Christ-centered learning opportunities for church members and the wider community to understand Scripture, deepen faith, and apply what they learn.

This skill supports study. It does not replace prayer, Scripture, the Holy Spirit's guidance, sound teaching, pastoral counsel, or the user's responsibility to verify the interpretation.

Have these inputs ready:

1. Scripture passage and translation.
2. Exact verse text when the selected translation requires permission and you want the full text reproduced.
3. Presenter name and audience.
4. Desired teaching length.
5. Your authentic life application. The skill will never invent a testimony or personal experience.
6. An output folder the agent can write to.

KJV is the safest default for a public-domain English text in the United States. For copyrighted translations, supply authorized text or ask the skill to use references, short quotations, and paraphrase.

## Install the skill

The portable skill folder is [`skill/biblical-interpretation-studio`](skill/biblical-interpretation-studio/). Its root contains `SKILL.md`; references, scripts, and assets remain beside it.

The portable package uses a compact visual reference so it stays below [AWS Quick's 6 MB skill limit](https://docs.aws.amazon.com/quick/latest/userguide/usage-limits.html). The complete 47 MB v2 PowerPoint remains available in the repository example.

Published ZIP checksums are listed in [`dist/SHA256SUMS.txt`](dist/SHA256SUMS.txt).

### Codex

Codex loads repository skills from `.agents/skills` and user skills from `~/.agents/skills`.

Repository installation:

```powershell
New-Item -ItemType Directory -Force .agents\skills | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio .agents\skills\biblical-interpretation-studio
```

User installation on Windows:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio "$HOME\.agents\skills\biblical-interpretation-studio"
```

Invoke it with `$biblical-interpretation-studio` or describe a matching Bible-study project. If Codex does not list the skill after installation, restart Codex.

Official reference: [Build skills for ChatGPT and Codex](https://learn.chatgpt.com/docs/build-skills)

### Claude Code

For a project-level installation, copy the folder to:

```text
.claude/skills/biblical-interpretation-studio/SKILL.md
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force .claude\skills | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio .claude\skills\biblical-interpretation-studio
```

Invoke it as `/biblical-interpretation-studio` or use natural language that matches its description. For Claude's Skills interface, upload [`dist/biblical-interpretation-studio.zip`](dist/biblical-interpretation-studio.zip) under **Customize > Skills**.

Official references: [Claude Code power-user tips](https://support.claude.com/en/articles/14554000-claude-code-power-user-tips) and [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Kiro

Kiro supports the open Agent Skills format.

Local workspace installation:

```text
.kiro/skills/biblical-interpretation-studio/SKILL.md
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force .kiro\skills | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio .kiro\skills\biblical-interpretation-studio
```

You can also open **Agent Steering & Skills**, choose **Import a skill**, and paste the public GitHub URL to the `skill/biblical-interpretation-studio` subdirectory. Invoke the skill as `/biblical-interpretation-studio` or let Kiro activate it automatically.

Official reference: [Kiro Agent Skills](https://kiro.dev/docs/cli/skills/)

### AWS Quick

1. Download [`dist/biblical-interpretation-studio-quick.zip`](dist/biblical-interpretation-studio-quick.zip).
2. In AWS Quick, open **Skills**.
3. Choose **Create > From file** and upload the ZIP, or choose **From folder** and select the skill folder.
4. Review the description, instructions, tools, and reference files.
5. Choose **Try it** and run the test prompt below.
6. When the result is satisfactory, publish and enable the skill.

Official reference: [Teach agents with skills in AWS Quick](https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.html)

## First run

Use this prompt and replace the bracketed fields:

```text
Use the Biblical Interpretation Studio skill to begin a project on [PASSAGE] in [TRANSLATION].

Presenter: [NAME]
Audience: [CLASS, CHURCH GROUP, OR ONLINE AUDIENCE]
Teaching length: [MINUTES]
Output folder: [PATH]

My life application:
[YOUR OWN REFLECTION. INCLUDE WHAT THE PASSAGE CHALLENGES, WHERE YOU SEE IT IN LIFE, AND THE SPECIFIC CHANGE YOU WILL MAKE.]

Create the interpretation paper first. Stop after the paper and ask for my approval before creating the study, PowerPoint, or video script.
```

If you do not have the life application yet, say so. The skill will research and outline the passage, then ask a short reflection interview before finalizing any artifact.

## Recommended two-stage workflow

### Stage 1: approve the paper

Ask the agent to create only the interpretation paper. Review:

- Scripture reference and translation
- Immediate context and book structure
- Key words, Strong's numbers, transliterations, and context-appropriate definitions
- Annotated transpose and clean read-through
- Author, audience, date, location, purpose, and method
- Climate of the times
- Life application in your authentic voice
- Sources and citations

Return corrections in plain language or edit the Word document. The agent should apply those changes to the canonical content before continuing.

### Stage 2: create the remaining artifacts

Use this follow-up:

```text
I approve the interpretation paper. Use it as the only content source for the inductive study, PowerPoint, and HeyGen-ready script. Keep the same interpretation and life application. Render and inspect every Word page and every slide. Verify that the script is no more than 5,000 characters.
```

## Expected project structure

```text
<passage-and-theme>/
├── 01-source-and-research/
├── 02-paper/
├── 03-inductive-study/
├── 04-presentation/
├── 05-heygen/
│   └── video/
├── images/
├── qa/
├── manifest.md
├── project-brief.md
└── sources.md
```

Create a scaffold manually with the included standard-library script:

```bash
python skill/biblical-interpretation-studio/scripts/create_project.py \
  --passage "James 1:19-20" \
  --theme "Quick to Hear" \
  --translation KJV \
  --author "Your Name" \
  --output-root ./bible-study-projects
```

Validate a completed narration:

```bash
python skill/biblical-interpretation-studio/scripts/check_heygen_script.py path/to/script.txt --max 5000
```

## Quality controls built into the skill

- Paper first, with an explicit approval gate.
- No invented personal testimony.
- No new claims introduced in the slides or video.
- Original-language terms matched to the Testament and used in context.
- Cross-references read in context.
- Scripture translation and permission respected.
- Citations in the paper and slide notes.
- Consistent names, dates, verse numbers, Strong's numbers, and translation labels.
- A modern, readable deck with full speaker notes and visual inspection.
- A natural video script checked by character count, not a word estimate.
- No paid video generation, avatar use, or publishing without confirmation.

## Training and 15-minute demo

- [Training PowerPoint](training/Biblical%20Interpretation%20Studio%20Training.pptx)
- [30-minute run of show](training/30-MINUTE-RUN-OF-SHOW.md)
- [15-minute live-demo guide](training/DEMO-GUIDE.md)

The slide presentation is designed for 15 minutes. The live demo takes another 15 minutes, keeping the complete session within 30 minutes.

## Repository layout

```text
.
├── README.md
├── LICENSE
├── skill/biblical-interpretation-studio/
├── examples/ephesians-4-25-27/
├── training/
└── dist/
```

## Troubleshooting

**The skill does not appear.** Confirm that `SKILL.md` uses uppercase letters in the filename, sits at the root of the skill folder, and begins with valid YAML frontmatter. Restart the host if it does not detect the change.

**The agent begins the slides before paper approval.** Repeat the approval-gate instruction and request only the paper. The skill is designed to stop after that stage.

**A copyrighted translation appears in full without supplied text.** Stop the run. Supply authorized verse text, switch to a public-domain translation, or request references and short quotations only.

**The life application sounds invented.** Remove it and provide your own experience or request a clearly labeled non-personal application.

**The deck and script disagree.** Correct the paper first, then regenerate both downstream artifacts from the approved paper.

## Privacy and responsible use

Review personal stories before publishing. Remove names, workplaces, health information, family details, and any information that could identify another person. Generated historical imagery should be labeled as illustration, not documentary evidence. Verify theology and sources before teaching or publishing.

## License

This repository is released under the [MIT License](LICENSE). Third-party trademarks and linked resources remain the property of their owners.

