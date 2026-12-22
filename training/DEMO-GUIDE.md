# 15-Minute Live Demo Guide

## Demo objective

Show how to invoke the skill, supply the right inputs, enforce the paper approval gate, and inspect the finished standard without waiting for a full project to render live.

## Before the session

1. Install the skill on the platform you will demonstrate.
2. Pray for faithful interpretation and read James 1:19–20 with its surrounding context.
3. Open this repository and the Ephesians example folder.
4. Confirm the agent can write to a temporary demo output folder.
5. Keep the completed Ephesians paper, PowerPoint, script, and video ready as the fallback.
6. Do not sign in to or spend credits in HeyGen during the demo.

## 0:00–2:00 — Show the package

Open the repository and point to:

- `skill/biblical-interpretation-studio/SKILL.md`
- `references/`
- `scripts/create_project.py`
- `examples/ephesians-4-25-27/`

Say: “We begin with prayer and Scripture. The skill stores the method. The project stores the content. The approved paper controls every later artifact.”

## 2:00–5:00 — Invoke the skill

Use the platform's normal invocation:

- Codex: `$biblical-interpretation-studio`
- Claude Code: `/biblical-interpretation-studio`
- Kiro: `/biblical-interpretation-studio`
- AWS Quick: mention “Biblical Interpretation Studio” by name or choose **Try it**

Paste this prompt:

```text
Use the Biblical Interpretation Studio skill to create a complete Bible-study project for James 1:19–20 using the KJV.

Begin with the biblical interpretation paper. The audience is adult Bible-study leaders, and the presentation should be about 10 minutes long.

Use this title for both the presentation and video:
Quick to Hear, Slow to Speak

Scripture text for James 1:19–20 from the KJV:
Wherefore, my beloved brethren, let every man be swift to hear, slow to speak, slow to wrath:
For the wrath of man worketh not the righteousness of God.

My life application:
For this training run, use a clearly non-personal application about listening fully before responding, slowing down when emotions rise, and choosing a calm response. Do not invent a personal story.

Preferred presentation theme colors:
Warm Ivory (#FFFFF0) or Palace Gold (#D4AF37) text over Deep Aubergine (#2E0854).

Create a high-quality, high-resolution, modern, and vibrant presentation. Use modern cinematic photographs and images that support the passage and teaching points. Apply the preferred theme colors above with strong contrast and readable text.

Optional title-page image:
No attached image.

Save the project in:
./demo-output

Create the biblical interpretation paper first. Stop after the paper and ask for my approval before creating the inductive study, PowerPoint, or video script.
```

Call out the complete brief: passage and translation, authorized Scripture text, audience and length, shared title, life-application direction, visual direction, optional cover image, output folder, and approval gate.

## 5:00–8:00 — Review the agent's plan

Confirm that the agent:

- Identifies the paper as the first deliverable.
- Plans to research the immediate context before broader background.
- Keeps the application non-personal.
- Will stop for approval.
- Will use the selected translation consistently.

If the agent skips the gate, correct it immediately:

```text
Pause after the interpretation paper. Do not create downstream artifacts until I explicitly approve the paper.
```

## 8:00–11:00 — Inspect the paper gate

When the paper draft is ready, inspect its section order:

1. Passage and translation
2. Transpose and key words
3. Immediate context
4. Author and 5 W's and H
5. Climate of the times
6. Life application
7. Sources

Ask one realistic correction, such as:

```text
Tighten the transpose so it reads naturally, and make sure every substituted word appears in the key-word table. Then return the revised paper for approval.
```

Explain that this correction belongs in the paper before slides or narration exist.

## 11:00–14:00 — Show the completed standard

Open the Ephesians example and show:

- The paper's headings.
- The PowerPoint's progression from Scripture to context, key words, transpose, author, 5 W's and H, application, and closing truth.
- The script's natural spoken flow and character limit.
- The finished video as proof of the full workflow.

Use this comparison:

| Paper section | PowerPoint treatment | Video treatment |
|---|---|---|
| Passage and theme | Cover and Scripture slide | Opening and Scripture reading |
| Immediate context | Context slide | Short explanation |
| Key words and transpose | Two focused slides | Only the terms needed for understanding |
| 5 W's and H | Author and context slides | Brief narrative |
| Life application | One focused application slide | Natural first-person reflection |
| Closing truth | Final takeaway slide | Memorable close |

## 14:00–15:00 — Close

Say: “Start with your passage and your authentic application. Approve the paper. Let the skill adapt that one message for study, slides, and video.”

Give participants the README installation section and first-run prompt.

