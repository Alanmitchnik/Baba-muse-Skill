# Video Shorts Tim AI

## Plan the video

- Ask the user for the title only when no title was given, then build the rest yourself.

- Use the locked characters Joko, Ara, Claude, Bima and Citra for the Tim AI niche, and keep one character sheet for every video so child viewers are not confused.

- Write a 45 second script with one idea per sentence, a hook in the first 3 seconds, a task per character in the middle, a small problem and its fix, and a warm payoff at the end.

- Keep the language simple for children aged 4 to 15, mark every upload Made for Kids, and never include money, trading or a buy invitation.

## Make the assets

- Generate one scene image per story beat with `media.generate_image`, in vertical 9 to 16, bright and child friendly, with the same characters and world in every scene.

- Generate the voiceover with `/opt/hatch/bin/tts speak`, voice avocado_v2:MAI_01, language id, speed 95 for a normal read and speed 85 with pauses when the user wants more feeling.

- Save the script, the voiceover file and the scene images, and show them to the user before assembling.

## Assemble in CapCut

- Assemble with `browser.browse` on capcut.com, signed in with the account the user chose, and never pay, upgrade, add a card or publish to YouTube.

- Use the CapCut Pro free week only while it is active, and report its end date when it matters.

- Split the images into short shots of 2 to 3 seconds with hard cuts, varied angles and zooms, and try image to video or AI animation first, then slow keyframe zoom when that is not available.

- Add auto captions per sentence, soft background music well below the narration, and soft sound effects at transitions and closing lines.

- Check the preview before export, and report honestly when the image is still static, when a black gap appears, or when the motion did not work.

## Learn from the example

- Copy the style of the example Shorts the user shared, a 30 second full motion Pixar style AI animation with 10 to 12 shots, moving characters, a moving camera, a living environment, fast hard cuts and continuous cheerful music.

- Do not claim a slideshow is full motion animation, and say plainly when true character motion needs an AI video generator instead of CapCut.

- Keep the playbook file at workspace/goals/jadwal-magang-dan-3-shorts-per-hari/files/playbook-shorts-tim-ai-gratis.md as the living checklist for titles, captions, hashtags and the video stock schedule.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [CapCut](https://www.capcut.com/) for assembling and exporting the video. Carry the script, the voiceover file, the scene images, the account to use and the motion requirement into the browser task, and verify the export duration, watermark and credits there.

- [YouTube Shorts](https://youtube.com/shorts/) for watching example Shorts the user shares. Carry the link into the browser task and verify the motion style, shot length, captions and music there.

## Alternatives for better results

- When the user wants true character motion, try CapCut image to video first, then a free open source stick figure skill, then a paid AI video tool only with the user's clear yes.

- When credits run low, use the scene images as a slideshow with slow zooms instead of generating new video, and keep at least 3 finished videos in stock before uploading.
