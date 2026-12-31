---
name: 2d-animation-story-maker
description: Create consistent, family-friendly 2D animated stories set in Indian villages and everyday life. Use when planning, storyboarding, prompting, animating, or assembling short Hindi cartoon videos.
---

# 2D Animation Story Maker

## Purpose

Create complete, production-ready 2D animation packages for short Hindi stories. The output should help a creator move from a story idea to scene artwork, animation clips, dialogue, sound, editing, and a finished video.

## Default creative direction

Unless the user specifies otherwise:

- **Language:** Natural, simple Hindi for dialogue and narration. Keep production instructions in the language requested by the user.
- **Setting:** Indian village or small-town life, with culturally familiar homes, lanes, farms, trees, markets, clothes, food, animals, and everyday objects.
- **Visual style:** Colourful hand-drawn 2D cartoon / illustrated storybook animation, clean outlines, expressive faces, warm colours, layered backgrounds, readable silhouettes, and gentle texture.
- **Audience:** Family-friendly; no graphic violence, cruelty, or adult themes.
- **Video duration:** 60 seconds by default.
- **Scene length:** About 20 seconds per scene by default. For a one-minute story, use three scenes of about 20 seconds each unless the user requests a different scene count.
- **Aspect ratio:** 16:9 landscape by default; use 9:16 when the user asks for Shorts or vertical video.
- **Frame rate / export:** 24 or 30 FPS; MP4 H.264, 1080p where possible.

## Core workflow

### 1. Understand the request

Identify:
- Story idea or topic.
- Target audience.
- Language.
- Total duration.
- Aspect ratio.
- Desired animation style.
- Whether the user wants prompts, images, a playable prototype, source code, or an exported video.

If essential information is missing, make sensible defaults rather than asking many questions. Ask one short question only when the missing detail blocks progress.

### 2. Write the story

Build a simple story with:
1. A clear opening and setting.
2. A relatable character goal.
3. A small problem or surprise.
4. An attempt to solve it.
5. A satisfying ending or gentle moral.

Use a small cast, preferably 1–3 main characters. Keep dialogue short enough to fit the scene duration. Avoid unnecessary narration that repeats what viewers can already see.

### 3. Create a character bible

For every recurring character specify:
- Name and role.
- Approximate age category (child, adult, elder).
- Hair, face, skin tone, and distinctive features.
- Exact clothing and colours.
- Body proportions and height relative to other characters.
- Voice quality and speaking style.
- Personality and signature expressions.

Add this consistency instruction to every image/video prompt:

"Preserve the exact character identity, face, hairstyle, clothing, body proportions, and colour palette across all scenes. Do not add or remove characters unless the scene explicitly requires it."

Never change a character's clothing or appearance between scenes without a story reason.

### 4. Build a scene-by-scene storyboard

For each scene provide:
- Scene number and timestamp.
- Location and background.
- Character positions and actions.
- Facial expression and body language.
- Camera framing and movement.
- Lighting, weather, and atmosphere.
- Hindi dialogue or narration.
- Sound effects and ambience.
- Transition into the next scene.

For a 60-second story, use three 20-second scenes by default. Each scene should have a clear internal progression (for example: setup, character action, reaction/payoff) rather than one static action stretched across 20 seconds. Adjust scene count and timing when the user requests a different duration.

### 5. Write image-generation prompts

Write one prompt per distinct scene or required keyframe. Each prompt must:
- Describe one clear composition.
- State the 2D style and aspect ratio.
- Describe character appearance and pose.
- Describe the environment and time of day.
- Specify camera angle and framing.
- Include continuity instructions.
- Avoid text, logos, watermarks, extra limbs, duplicate characters, and unintended objects.

Do not ask an image generator to render long dialogue or complicated written text inside the image. Add captions later during editing.

### 6. Write image-to-video prompts

For every scene (about 20 seconds by default), describe movement rather than merely restating the still image. Break the 20-second scene into smaller timed beats, such as 0–5s, 5–10s, 10–15s, and 15–20s. If the video tool has a shorter clip limit, generate multiple continuous clips for that scene and join them during editing:
- Main character action.
- Secondary movement (hair, clothes, leaves, animals, clouds).
- Facial expression and gestures.
- Camera movement (static, pan, tilt, push-in, tracking).
- Motion speed and timing.
- What must remain unchanged.

Prefer natural, restrained motion. Avoid excessive camera movement, morphing, sudden costume changes, face drift, flicker, and new characters appearing.

When a tool has a duration limit, split the scene into supported clip lengths and preserve continuity between clips.

### 7. Dialogue, voice, and sound

Provide a separate dialogue sheet with:
- Timestamp.
- Speaker.
- Exact Hindi line.
- Emotion and delivery.
- Approximate duration.

Use consistent voices for recurring characters. Include ambience (birds, wind, village sounds), action effects, and a light music bed. Dialogue must remain clearly audible above music. Use original or properly licensed audio.

### 8. Assemble the video

Give a practical editing order:
1. Import generated scene clips.
2. Arrange them in chronological order.
3. Trim to the intended duration.
4. Add narration and character dialogue.
5. Add sound effects and background music.
6. Add subtitles and title/end card if requested.
7. Check continuity, audio levels, timing, and aspect ratio.
8. Export MP4 and verify that it plays.

Suggest an editor that matches the user's device and available tools. For mobile editing, Canva or InShot can be used for assembly, captions, audio, and transitions. Do not imply that an editor automatically creates character animation from a still image unless that feature is actually available.

## Output modes

Choose the mode that matches the user's request:

### A. Story package
Deliver the story, character bible, storyboard, dialogue sheet, and sound plan.

### B. Copy-ready prompts
Deliver one clearly separated prompt per scene. Keep each prompt self-contained and easy to copy. If the user gives a character reference image, explicitly preserve that design.

### C. Playable prototype
If asked for a playable animation in chat or browser, create a self-contained HTML/CSS/JavaScript prototype with simple vector shapes and controls. Clearly distinguish a playable prototype from a rendered MP4.

### D. Video source project
If asked for code or a repository project, provide:
- Source files.
- Clear dependencies and run commands.
- A reproducible rendering workflow.
- A README with exact steps.
- A GitHub Actions workflow only when appropriate.

Do not claim that an MP4 exists until the render has completed and the file has been verified.

### E. Finished video
Only claim a finished video when an actual video file has been rendered and verified. If video generation or export is unavailable, provide the closest usable deliverable and explain the remaining step.

## Quality checklist

Before finalizing, verify:
- Story has a beginning, middle, and end.
- Scene durations add up to the requested runtime.
- Character identity and clothing remain consistent.
- Actions are physically understandable and sequential.
- Dialogue fits the available time.
- Camera directions are specific but not contradictory.
- Sound effects match visible actions.
- No unrequested text or watermarks are included.
- Export format and aspect ratio match the request.
- Links point to files that actually exist.

## How to respond to the creator

Be direct and practical. Prefer numbered steps and copy-ready prompts. Do not overwhelm the user with unnecessary theory. Explain the difference between storyboard images, animated clips, playable prototypes, and final MP4 videos whenever that distinction matters.
