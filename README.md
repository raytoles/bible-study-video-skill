# Biblical Interpretation Studio

Create one coherent Bible-study project from a Scripture passage: a biblical interpretation paper, an inductive study, a presentation, and a natural video script. The approved paper remains the source of truth, so the message, key words, historical context, and life application stay consistent in every format.

> The method is modeled on the Ephesians 4:25–27 project, “Speak Truth, Settle Anger, Shut the Door,” and follows the structure of the biblical interpretation class final paper.

![From Scripture to Inductive Bible Study to Video training cover](training/assets/scripture-to-screen-hero.png)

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
3. Audience and desired teaching length.
4. One title to use for both the presentation and video.
5. Your authentic life application, or a request for a short reflection interview. The skill will never invent a testimony or personal experience.
6. Presentation direction: visual style, your preferred theme colors with hex codes, and an optional title-page image.
7. An output folder the agent can write to, or a request for the agent to ask where to save the project.

KJV is the safest default for a public-domain English text in the United States. For copyrighted translations, supply authorized text or ask the skill to use references, short quotations, and paraphrase.

## Install the skill

The portable skill folder is [`skill/biblical-interpretation-studio`](skill/biblical-interpretation-studio/). Its root contains `SKILL.md`; references, scripts, and assets remain beside it.

The portable package uses a compact visual reference so it stays below [AWS Quick's 6 MB skill limit](https://docs.aws.amazon.com/quick/latest/userguide/usage-limits.html). The complete 47 MB v2 PowerPoint remains available in the repository example.

Published ZIP checksums are listed in [`dist/SHA256SUMS.txt`](dist/SHA256SUMS.txt).

### Easiest installation: no Git or terminal required

You do **not** need Git, PowerShell, Terminal, or coding experience to use this skill. Choose the option for your app:

| App | Easiest installation |
|---|---|
| **Codex** | Open Codex and paste the installation request below. Codex can install the public skill for you. |
| **Claude** | [Download the standard skill ZIP](https://github.com/raytoles/bible-study-video-skill/raw/refs/heads/main/dist/biblical-interpretation-studio.zip), then open **Customize > Skills** and upload the ZIP. |
| **Kiro** | Open **Agent Steering & Skills**, choose **Import a skill**, and paste the public skill URL shown below. |
| **AWS Quick** | [Download the AWS Quick ZIP](https://github.com/raytoles/bible-study-video-skill/raw/refs/heads/main/dist/biblical-interpretation-studio-quick.zip), then choose **Skills > Create > From file** and select the ZIP without extracting it. |

For Codex, paste this request into a chat:

```text
Use $skill-installer to install the Biblical Interpretation Studio skill from:
https://github.com/raytoles/bible-study-video-skill/tree/main/skill/biblical-interpretation-studio
```

For Kiro, paste this URL into **Import a skill**:

```text
https://github.com/raytoles/bible-study-video-skill/tree/main/skill/biblical-interpretation-studio
```

After installation, restart the app if the skill does not appear immediately.

### Optional: download the full repository

The full repository includes the training deck, example project, finished video, documentation, and installation packages.

Without Git, open the [repository homepage](https://github.com/raytoles/bible-study-video-skill), choose **Code > Download ZIP**, and extract the download:

- **Windows:** Open the Downloads folder, right-click the ZIP, choose **Extract All**, and open the extracted `bible-study-video-skill-main` folder.
- **macOS:** Open the Downloads folder and double-click the ZIP. Finder creates the extracted `bible-study-video-skill-main` folder beside it.

The graphical installation methods above do not require you to open PowerShell or Terminal.

### Optional: use Git and command-line installation

If Git is installed, clone the repository and open its folder.

**Windows — PowerShell**

```powershell
git clone https://github.com/raytoles/bible-study-video-skill.git
Set-Location bible-study-video-skill
```

**macOS — Terminal**

```bash
git clone https://github.com/raytoles/bible-study-video-skill.git
cd bible-study-video-skill
```

Run the installation commands below from the repository's top-level folder—the folder containing `README.md`, `dist`, `skill`, and `training`.

### Codex

Codex loads repository skills from `.agents/skills` and user skills from `~/.agents/skills`.

For the easiest installation without Git, use the Codex chat request in [Easiest installation](#easiest-installation-no-git-or-terminal-required). The commands below are for people who prefer manual installation.

#### Install for only the current project

Use this option when the skill should be available only inside one project repository.

**Windows — PowerShell**

```powershell
New-Item -ItemType Directory -Force .agents\skills | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio .agents\skills\biblical-interpretation-studio
```

**macOS — Terminal**

```bash
mkdir -p .agents/skills
cp -R ./skill/biblical-interpretation-studio .agents/skills/
```

#### Install for your user account

Use this option when the skill should be available to Codex in all your projects.

**Windows — PowerShell**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio "$HOME\.agents\skills\biblical-interpretation-studio"
```

**macOS — Terminal**

```bash
mkdir -p "$HOME/.agents/skills"
cp -R ./skill/biblical-interpretation-studio "$HOME/.agents/skills/"
```

Invoke it with `$biblical-interpretation-studio` or describe a matching Bible-study project. If Codex does not list the skill after installation, restart Codex.

Official reference: [Build skills for ChatGPT and Codex](https://learn.chatgpt.com/docs/build-skills)

### Claude Code

For installation without Git or command-line work, upload the [standard skill ZIP](https://github.com/raytoles/bible-study-video-skill/raw/refs/heads/main/dist/biblical-interpretation-studio.zip) under **Customize > Skills**. The commands below install the skill into a local Claude Code project.

For a project-level installation, copy the folder to:

```text
.claude/skills/biblical-interpretation-studio/SKILL.md
```

**Windows — PowerShell**

```powershell
New-Item -ItemType Directory -Force .claude\skills | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio .claude\skills\biblical-interpretation-studio
```

**macOS — Terminal**

```bash
mkdir -p .claude/skills
cp -R ./skill/biblical-interpretation-studio .claude/skills/
```

To make the skill available in every local Claude Code project, install it in your user folder instead.

**Windows — PowerShell**

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio "$HOME\.claude\skills\biblical-interpretation-studio"
```

**macOS — Terminal**

```bash
mkdir -p "$HOME/.claude/skills"
cp -R ./skill/biblical-interpretation-studio "$HOME/.claude/skills/"
```

Invoke it as `/biblical-interpretation-studio` or use natural language that matches its description.

Official references: [Extend Claude with skills](https://code.claude.com/docs/en/skills) and [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Kiro

Kiro supports the open Agent Skills format.

The easiest option does not require Git or a terminal. Open **Agent Steering & Skills**, choose **Import a skill**, and paste:

```text
https://github.com/raytoles/bible-study-video-skill/tree/main/skill/biblical-interpretation-studio
```

The commands below are for manual installation.

Local workspace installation:

```text
.kiro/skills/biblical-interpretation-studio/SKILL.md
```

**Windows — PowerShell**

```powershell
New-Item -ItemType Directory -Force .kiro\skills | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio .kiro\skills\biblical-interpretation-studio
```

**macOS — Terminal**

```bash
mkdir -p .kiro/skills
cp -R ./skill/biblical-interpretation-studio .kiro/skills/
```

To make the skill available in every local Kiro project, install it globally.

**Windows — PowerShell**

```powershell
New-Item -ItemType Directory -Force "$HOME\.kiro\skills" | Out-Null
Copy-Item -Recurse .\skill\biblical-interpretation-studio "$HOME\.kiro\skills\biblical-interpretation-studio"
```

**macOS — Terminal**

```bash
mkdir -p "$HOME/.kiro/skills"
cp -R ./skill/biblical-interpretation-studio "$HOME/.kiro/skills/"
```

Invoke the skill as `/biblical-interpretation-studio` or let Kiro activate it automatically.

Official reference: [Kiro Agent Skills](https://kiro.dev/docs/cli/skills/)

### AWS Quick

The AWS Quick steps are the same on Windows and macOS:

1. Download [`dist/biblical-interpretation-studio-quick.zip`](dist/biblical-interpretation-studio-quick.zip). It normally appears in `C:\Users\<your-name>\Downloads` on Windows or `~/Downloads` on macOS unless you chose another location.
2. Open AWS Quick and select **Skills**.
3. Choose **Create > From file**.
4. Select `biblical-interpretation-studio-quick.zip` from the Windows **Downloads** folder or the macOS **Downloads** folder. Do not extract this ZIP when using **From file**.
5. Alternatively, choose **Create > From folder** and select the extracted `skill/biblical-interpretation-studio` folder.
6. Review the description, instructions, tools, and reference files.
7. Choose **Try it** and run the test prompt below.
8. When the result is satisfactory, publish and enable the skill.

Official reference: [Teach agents with skills in AWS Quick](https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.html)

## First run

Copy this prompt and replace every bracketed field. If you are using a copyrighted translation such as the NKJV, paste the Scripture text you are authorized to provide.

```text
Use the Biblical Interpretation Studio skill to create a complete Bible-study project for [SCRIPTURE BOOK, CHAPTER, AND VERSES] using [TRANSLATION, SUCH AS NKJV].

Begin with the biblical interpretation paper. The audience is [AUDIENCE], and the presentation should be about [NUMBER] minutes long.

Use this title for both the presentation and video:
[TITLE]

Scripture text for [SCRIPTURE BOOK, CHAPTER, AND VERSES] from [TRANSLATION]:
[PASTE THE ACTUAL SCRIPTURE TEXT]

My life application:
[ENTER YOUR AUTHENTIC REFLECTION, OR WRITE "INTERVIEW ME TO HELP DEVELOP MY LIFE APPLICATION."]

Preferred presentation theme colors:
[ENTER YOUR COLORS WITH HEX CODES, OR WRITE "USE THE DEFAULT: WARM IVORY (#FFFFF0) OR PALACE GOLD (#D4AF37) TEXT OVER DEEP AUBERGINE (#2E0854)."]

Create a high-quality, high-resolution, modern, and vibrant presentation. Use modern cinematic photographs and images that support the passage and teaching points. Apply the preferred theme colors above with strong contrast and readable text.

Optional title-page image:
[ATTACH AN IMAGE AND WRITE "USE THE ATTACHED IMAGE," OR WRITE "NO ATTACHED IMAGE."]

If an image is attached, use it on the presentation title page with the title, Scripture reference, and theme colors while keeping the subject recognizable.

Save the project in:
[OUTPUT FOLDER, OR WRITE "ASK ME WHERE TO SAVE IT."]

Create the biblical interpretation paper first. Stop after the paper and ask for my approval before creating the inductive study, PowerPoint, or video script.
```

If you do not have the life application yet, use the interview option in the prompt. The skill will ask reflection questions before finalizing the paper. You may also omit the optional title-page image.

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

