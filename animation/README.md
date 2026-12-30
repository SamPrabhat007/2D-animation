# रामू और आम का पेड़ — 60-second 2D animation

This folder contains a procedural 2D cartoon renderer for a one-minute Hindi village story.

## Render locally
Install Python 3.11+, FFmpeg is bundled via `imageio-ffmpeg`, then run:

```bash
pip install pillow cairosvg imageio-ffmpeg
python animation/render.py
```

The MP4 is written to `animation/output/ramu-village-story.mp4`.

## Render on GitHub
1. Open the **Actions** tab.
2. Select **Render 1-minute Hindi village animation**.
3. Press **Run workflow**.
4. When the run finishes, download the `ramu-village-story-mp4` artifact ZIP and extract the MP4.

## Story beats
Six ten-second scenes: village introduction, mango discovery, comic failed jump, grandmother's advice, bamboo-stick mango picking, and sharing the fruit.

The renderer draws all scenes from SVG vector shapes and adds Hindi lower-third captions plus an original synthesized ambient music bed. It does not use external image or audio assets.
