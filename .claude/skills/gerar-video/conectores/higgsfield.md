---
name: turbo-connector-higgsfield
description: Platform connector for Higgsfield MCP. Defines Seedance 2.0 model specifications, API parameters, tool names, media roles, and the output workflow specific to generating video through the Higgsfield MCP server. Requires turbo-foundation to be loaded first. Use this connector when the user wants to generate video via Higgsfield (Seedance 2.0, Kling, Veo, or other Higgsfield-hosted models). For Magnific, use turbo-connector-magnific instead.
---

> **Regra de custo:** antes de gerar por aqui, leia `regra-de-custo.md` e preencha o checklist da `SKILL.md`. Custo mostrado e ok de quem paga antes de qualquer geração.

# TURBO Platform Connector — Higgsfield

This connector provides the **platform-specific technical specifications** for generating video through the Higgsfield MCP server. It extends the TURBO Foundation (turbo-foundation) with Higgsfield-specific model parameters, tool names, and output workflow.

**MCP Server:** `https://mcp.higgsfield.ai/mcp`
**Authentication:** OAuth (one-time browser login)
**Primary video model:** Seedance 2.0 (by Bytedance)

---

## 0. When this connector is active (platform selection)

This connector is active when the user:
- Has **only** Higgsfield connected via MCP (automatic — no need to specify).
- Has **both** Higgsfield and Magnific connected, and says something like "use Higgsfield", "generate via Higgsfield", "gere pelo Higgsfield" in their request.
- Has explicitly set Higgsfield as their default platform earlier in the conversation.

If both platforms are connected and the user doesn't specify, **ask once**: "Você quer gerar via Higgsfield ou Magnific?" Do not guess.

## 0.1 Prompt character limit

**Higgsfield has NO known prompt character limit.** TURBOSKILL prompts can be generated at full length with all sections (hook, camera, lighting, color, audio, closing beat) without compaction. Use the full master template from the Foundation (§7) without any truncation.

---

## 1. Real Seedance 2.0 Platform Specifications (delivery, not prompt vocabulary)

These are the **actual** specs returned by the Higgsfield MCP `models_explore` tool for `seedance_2_0`. Use these numbers when setting the **API parameters** for a generation. They are **not** the same thing as the visual-quality vocabulary you write inside the **prompt text** — see §3 for that.

**Model identifier:** `seedance_2_0`
**Provider:** Bytedance
**Output type:** video

### Parameters

| Parameter | Type | Default | Options |
|---|---|---|---|
| `resolution` | string (optional) | `720p` | `480p`, `720p`, `1080p` |
| `mode` | string (optional) | `std` | `std`, `fast` |
| `genre` | string (optional) | `auto` | `auto`, `action`, `horror`, `comedy`, `noir`, `drama`, `epic` |

### Duration

- **Range:** 4 to 15 seconds (integer values)
- There is no native support for "60-second" or "multi-minute" generations. Longer pieces must be assembled from multiple 4–15s clips in an external editor.

### Aspect ratios

`auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`

### Reference media (the `medias` array)

Seedance 2.0 accepts the following media roles via the `medias` input:

- `image` — general reference image
- `start_image` — first-frame anchor
- `end_image` — last-frame anchor
- `video` — motion / style reference clip
- `audio` — audio reference (the model uses it; there is **no** separate `generate_audio` parameter)

### Tags / strengths

`reference`, `identity`, `consistent`, `product`, `multi-sku`, `e-commerce`, `audio-reference`, `video-reference`, `start-frame`, `end-frame`

### Honest constraints

- Maximum delivered output is **1080p**, maximum duration **15 seconds**. (This is separate from prompt vocabulary — see §3.)
- The `genre` parameter is a real lever — use it before reaching for descriptive prose ("noir lighting…") when the user wants one of the six preset moods.
- `mode: fast` trades quality for speed; use it during iteration, switch to `std` for the final pass.

---


---

## 2. Higgsfield MCP tool reference

The main tools used for video generation on Higgsfield:

| Tool | Purpose |
|---|---|
| `generate_video` | Generate a video clip. Pass model, prompt, resolution, mode, genre, aspect_ratio, duration, and optional medias array. |
| `models_explore` | List or search available models. Use `action: recommend` with a goal description. |
| `media_upload` + `media_confirm` | Upload reference images/videos before generation. |
| `show_characters` | List, train, or check status of Soul Characters (identity training). |
| `show_reference_elements` | List/create reusable reference elements (multi-subject, instant). |
| `balance` | Check available credits before generation. |
| `job_display` | Re-display a previous generation result. |
| `show_generations` | Browse generation history. |

### Calling generate_video

```
Tool: generate_video
Params:
  model: seedance_2_0
  prompt: <the full cinematographic prompt from the vertical skill>
  resolution: 1080p | 720p | 480p
  mode: std | fast
  genre: auto | action | horror | comedy | noir | drama | epic
  aspect_ratio: 16:9 | 9:16 | 1:1 | 4:3 | 3:4 | 21:9
  duration: 4–15 (integer seconds)
  medias: [optional array of {value: <media_id or job_id>, role: <start_image|end_image|image|video|audio>}]
```

### Soul Characters (Higgsfield exclusive)

Soul Characters allow training a consistent identity (face/persona) from 5–20 reference images. Once trained (~10 min), the Soul can be reused across unlimited generations with identity-faithful results. Use `show_characters` with `action: train` to start training, `action: list` to find existing Souls.

Soul Characters are supported ONLY with models `soul_2` (Soul V2) and `soul_cinema_studio` (Soul Cinema). For other models, use reference elements instead.

---

## 3. Output workflow — what to deliver to the user (Higgsfield)

When any vertical skill produces a prompt for Higgsfield, structure the response like this:

1. **Brief plan** (1–3 sentences): the chosen hook, the chosen genre/style, the destination platform, and why.
2. **The prompt block** in the Foundation master template (§7), ready to paste.
3. **Recommended Higgsfield API parameters** as a small block:
   ```
   model: seedance_2_0
   resolution: 1080p
   mode: std
   genre: <picked value>
   aspect_ratio: <picked value>
   duration: <4–15>
   ```
4. **Reference-media advice** (one line): which references the user should attach via `medias`, if any.
5. **Iteration tip** (one line): the single most likely thing to tweak on the next pass.
6. **Estimated cost** (if user asked): suggest calling `generate_video` with `get_cost: true` first.

Do **not** pad responses with marketing language about how powerful the platform is. The user wants the prompt.

---

## 4. Other video models available on Higgsfield

While Seedance 2.0 is the default and recommended model for TURBOSKILLS, Higgsfield also hosts:

| Model | Best for |
|---|---|
| `kling3_0` | Multi-shot, audio, motion transfer. Requires start_image in medias. |
| `seedance_2_0` | Default. Reference-driven, strong identity, audio reference support. |
| `soul_2` | Identity-faithful generation using trained Soul Characters. |
| `soul_cinema_studio` | Cinematic generation with Soul Characters. |
| `cinematic_studio_3_0` | Cinema Studio Video 3.0 — cinematic style. |

Use `models_explore` with `action: recommend` and describe the goal to let Higgsfield suggest the best model.
