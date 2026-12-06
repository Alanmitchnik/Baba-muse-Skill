# Prompt Crafting Reference — Camera, Audio, Master Prompt, Negatives

## Camera Shot Catalog (pick 1–2 per scene, never excessive)

| Shot | Use when |
|---|---|
| Establishing shot / Wide shot | Open a scene, show location & scale (Scene 1 hook often) |
| Medium shot | Character interaction, dialogue, everyday action |
| Close-up | Emotion, reaction, important detail |
| Extreme close-up | Eyes, object detail, tension (horror/drama) |
| Over-the-shoulder | Two-person conversation |
| Tracking shot | Follow a moving character/vehicle (action) |
| Dolly-in / Slow push-in | Build tension or emotional intimacy |
| Dolly-out | Reveal context, end a moment |
| Orbit shot | Emphasize a subject/product, romantic moment |
| Handheld | Documentary, urgency, chaos |
| Low angle | Power, heroism, threat |
| High angle | Vulnerability, observing from above |

Lens feel to specify in Master Prompt: `35mm cinematic lens`, `50mm portrait lens`, `24mm wide`, `shallow depth of field`, `anamorphic bokeh`, `subtle film grain`.

## Master Prompt Composition Checklist (Seedance 2.5, English, one code block)

The prompt must cover, in order, in one continuous descriptive paragraph (or short labeled lines):
1. **Subject** — who/what is on screen.
2. **Character consistency** — repeat the locked description (age, hair, clothes, distinctive trait) so it stays constant.
3. **Environment** — locked location, time, weather, lighting mood.
4. **Story** — 5-beat arc compressed: hook → setup → development → climax → ending.
5. **Action** — specific natural movements per beat.
6. **Emotion** — the feeling of each beat.
7. **Camera movement + angle + lens feel** — chosen from the catalog above.
8. **Lighting & atmosphere** — natural cinematic, golden hour / overcast / low-key, etc.
9. **Realistic motion** — explicitly state `natural human movement, smooth motion, no teleportation`.
10. **Cinematic composition + depth of field**.
11. **Audio** — ambient, SFX, music, and dialogue lines if any (keep dialogue short).
12. **Continuity** — state `continuous 30-second shot sequence, consistent character and environment throughout`.
13. **Ending** — describe the final memorable frame.

Write it as polished English, ready to copy-paste. Do not include the negative prompt inside the master prompt.

## Audio Design Hierarchy (state in AUDIO DESIGN section)

1. **Dialogue** (if any) — foreground, clearest, short lines.
2. **Key sound effects / Foley** — footsteps, door creak, splash, engine, product sound.
3. **Ambience / environment** — wind, rain, birds, city hum, rice-field breeze.
4. **Background music** — cinematic, under dialogue and SFX, rises at climax, resolves at ending.

State volume hierarchy explicitly, e.g. `Dialogue loudest > SFX > ambience > music bed`.

## Theme-Specific Negative Prompt Additions

Append to the base list (in SKILL.md) as relevant:

- **Horror**: `fake-looking blood, cartoonish monster, cheap jump cut, over-lit dark scene, silly expression`
- **Action**: `motion blur overload, impossible physics, floaty jumps, weightless hits, speed ramps`
- **Comedy**: `exaggerated cartoon face, uncanny grin, unnatural mouth movement, cross-eyed`
- **Drama**: `overacting, melodramatic expression, soap-opera lighting, tearless crying`
- **Fantasy**: `cheap CGI look, inconsistent magic glow, video-game graphics, floating without physics`
- **Documentary**: `staged-looking action, actorly performance, overly cinematic slow-mo, shaky cam overdone`
- **Ad/Commercial**: `product shape change, logo distortion, unreadable text, wrong brand color, deformed packaging`
- **Rural/Village**: `modern skyscrapers, cars where only bicycles fit, asphalt highway in village, wrong period clothing, plastic-looking crops`
- **Any with text on screen**: `garbled text, misspelled words, unreadable signage, floating letters`
- **Any with animals**: `extra legs, deformed animal, unnatural animal gait`
- **Any with children**: `adult proportions on child, aged face, uncanny child features`
