---
name: turbo-connector-magnific
description: Platform connector for Magnific (formerly Freepik) MCP. Defines available video models (Seedance 2.0, Kling 3.0, Veo 3.1, etc.), tool names, and the output workflow specific to generating video through the Magnific MCP server. Requires turbo-foundation to be loaded first. Use this connector when the user wants to generate video via Magnific. For Higgsfield, use turbo-connector-higgsfield instead.
---

# TURBO Platform Connector — Magnific

This connector provides the **platform-specific technical specifications** for generating video through the Magnific MCP server (formerly Freepik). It extends the TURBO Foundation (turbo-foundation) with Magnific-specific model options, tool behavior, and output workflow.

**MCP Server:** `https://mcp.magnific.com`
**Authentication:** OAuth (one-time browser login via Magnific account)
**Pricing:** Credit-based. All MCP actions consume credits, even on unlimited plans.
**Regra de custo:** `simulate_cost` e depois `account_balance` antes de gerar; mostre os dois e peça o ok de quem paga. Não compre crédito extra sem esse ok. Ver `regra-de-custo.md`.

---

## 0. When this connector is active (platform selection)

This connector is active when the user:
- Has **only** Magnific connected via MCP (automatic — no need to specify).
- Has **both** Higgsfield and Magnific connected, and says something like "use Magnific", "generate via Magnific", "gere pelo Magnific", or "use Freepik" in their request.
- Has explicitly set Magnific as their default platform earlier in the conversation.

If both platforms are connected and the user doesn't specify, **ask once**: "Você quer gerar via Higgsfield ou Magnific?" Do not guess. After the user answers, remember the choice for the rest of the conversation unless they say otherwise.

---

## 0.1 CRITICAL — Prompt character limit

**Magnific enforces a prompt character limit for video generation.** The reported limits are:

| Context | Max characters |
|---|---|
| Web UI — Video | ~1,500 characters |
| API/MCP — Kling models | ~2,500 characters |
| API/MCP — Seedance 2.0 | ~1,500–2,500 characters (not officially documented; assume 1,500 to be safe) |

**TURBOSKILL prompts can exceed 2,000 characters** when fully expanded with all sections (hook, camera, lighting, color, audio, technical). This means you MUST compact the prompt when generating for Magnific.

### Compaction rules for Magnific prompts

When this connector is active, apply these rules to keep the prompt under **1,400 characters** (safe margin):

1. **Merge sections.** Instead of separate `[CAMERA]`, `[LIGHTING]`, `[COLOR]` blocks, combine into a single flowing paragraph. Example: "Dolly forward 1.2ft/s, Dutch 12° tilt, anamorphic flare. Cold blue 4200K key from venetian blinds, warm 2800K accent. Bleach bypass grade, blacks crushed to dark grey."

2. **Drop the `[AUDIO]` section entirely.** Magnific video models do not use audio descriptions in prompts (audio is handled separately via Magnific's audio tools). Removing this section saves 100–200 characters.

3. **Keep the hook.** The `[OPENING HOOK 0–2s]` section is the most valuable part of TURBOSKILL prompts. Never cut it.

4. **Use shorthand vocabulary.** Instead of "ARRI Alexa LF sensor, Cooke S4/i anamorphic 40mm prime lens", write "ARRI Alexa LF, Cooke S4 40mm anamorphic". Same information, fewer characters.

5. **One quality-vocabulary stack, not three.** Instead of listing resolution signal + camera signal + grade signal + texture signal separately, combine: "8K, anamorphic, bleach bypass, 35mm grain".

6. **Count before sending.** Before passing the prompt to the MCP tool, count characters. If over 1,400, trim the `[CLOSING BEAT]` section first (it's the least impactful), then reduce adjectives in the main action.

### Comparison: same scene, two versions

**Higgsfield version (~1,900 chars — no limit):**
```
[GENRE] noir, 1940s detective aesthetic
[QUALITY] 8K, ARRI Alexa LF, Cooke S4 anamorphic 40mm, 2.39:1, f/1.8...
[OPENING HOOK 0–2s]
0–0.8s: pure black, absolute silence.
0.8s: sliver of cold blue light cuts through doorway...
[CAMERA] 1.2 ft/s dolly forward, Dutch 12° tilt, anamorphic flare...
[LIGHTING] Cold blue 4200K key from venetian blinds...
[COLOR] Bleach bypass: blacks crushed to dark grey...
[AUDIO] Silence → footstep → lighter flick → jazz trumpet...
[CLOSING BEAT] ...
```

**Magnific version (~1,300 chars — within limit):**
```
Noir, 1940s detective. 8K, ARRI Alexa LF, Cooke S4 40mm anamorphic, 2.39:1, f/1.8, bleach bypass, 35mm grain.

0–0.8s: pure black. 0.8s: sliver of cold blue light (4500K) cuts through doorway. 1.2s: brim of fedora emerges in silhouette. 1.8s: ECU detective's eyes, low-light dilated pupils.

Dolly forward 1.2ft/s, Dutch 12° tilt, anamorphic flare from window source. Cold blue 4200K key from venetian blinds, warm 2800K accent from cracked door, no fill, key-to-fill 20:1. Bleach bypass grade, saturation 0% global, 15% skin, 20% amber door glow. Final frame: detective's hand reaches brass doorknob, shallow focus isolates knuckles against deep black.
```

Same cinematographic quality, same vocabulary — just structured as flowing prose instead of labeled sections. The hook is preserved in full.

---

## 1. Available video models on Magnific

Magnific offers multiple video generation models. The server can auto-select the best model based on context, or you can specify one explicitly.

| Model | Strengths | Notes |
|---|---|---|
| Seedance 2.0 | Reference-driven, strong identity, audio reference | Same model as Higgsfield; best for TURBOSKILLS cinematographic prompts |
| Kling 3.0 Omni | Multi-shot, motion transfer | Good for action sequences and complex motion |
| Google Veo 3.1 | High fidelity, cinematic quality | Google's latest video model |
| Happy Horse | Fast generation, stylized output | Good for iteration and exploration |

### Seedance 2.0 parameters (same model, same specs)

| Parameter | Type | Default | Options |
|---|---|---|---|
| `resolution` | string | `720p` | `480p`, `720p`, `1080p` |
| `mode` | string | `std` | `std`, `fast` |
| `genre` | string | `auto` | `auto`, `action`, `horror`, `comedy`, `noir`, `drama`, `epic` |

- **Duration:** 4 to 15 seconds (integer)
- **Aspect ratios:** `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`

### Auto mode

If you don't specify a model, Magnific's server automatically chooses the best one based on the prompt context. For TURBOSKILLS prompts, **always specify Seedance 2.0 explicitly** to ensure the cinematographic vocabulary is interpreted correctly. Auto mode may route to a model that doesn't handle the detailed prompt structure as well.

---

## 2. Magnific MCP tool behavior

Magnific MCP uses a simplified tool surface compared to Higgsfield. The server exposes tools for:

- **Image generation** — multiple models (Nano Banana 2, GPT Image 2, Seedream 5, Google Imagen 4, Recraft V4)
- **Video generation** — Seedance 2.0, Kling 3.0, Veo 3.1, Happy Horse
- **Character training** — consistent identity across generations (similar to Higgsfield Soul Characters)
- **Upscaling** — image and video enhancement
- **Creation history** — browse, search, and reuse past generations
- **Spaces/Workflows** — saved multi-step workflows (Magnific exclusive)

### Key differences from Higgsfield

| Aspect | Higgsfield | Magnific |
|---|---|---|
| Tool names | Explicit (`generate_video`, `show_characters`) | Inferred by the LLM from conversation context |
| Model selection | Pass `model: seedance_2_0` in params | Ask explicitly ("use Seedance 2.0") or let auto-select |
| Soul Characters | Full control via `show_characters` tool | Character training available, different tool surface |
| Credit visibility | `balance` tool | Check in Magnific dashboard |
| Generation history | `show_generations` tool | `creations_search`, `creations_get`, `creations_show` |
| Exclusive features | Soul V2, Cinema Studio, Marketing Studio | Spaces (saved workflows), multi-track timeline |

### Requesting video generation on Magnific

When using Magnific MCP, frame the generation request naturally in conversation. Specify the model and parameters clearly:

```
"Generate a video using Seedance 2.0 with the following prompt:
[paste the full cinematographic prompt from the vertical skill]

Parameters:
- Resolution: 1080p
- Mode: std
- Genre: noir
- Aspect ratio: 16:9
- Duration: 10 seconds"
```

The Magnific MCP server will interpret this and call the appropriate internal tools. You don't need to know the exact tool names — the LLM handles the routing.

---

## 3. Output workflow — what to deliver to the user (Magnific)

When any vertical skill produces a prompt for Magnific, structure the response like this:

1. **Brief plan** (1–3 sentences): the chosen hook, the chosen genre/style, the destination platform, and why.
2. **The prompt block** in the Foundation master template (§7), ready to paste.
3. **Recommended parameters** as a small block:
   ```
   Platform: Magnific
   Model: Seedance 2.0 (specify explicitly)
   Resolution: 1080p
   Mode: std
   Genre: <picked value>
   Aspect ratio: <picked value>
   Duration: <4–15>
   ```
4. **Reference-media advice** (one line): which references the user should attach, if any.
5. **Iteration tip** (one line): the single most likely thing to tweak on the next pass.

Do **not** pad responses with marketing language about the platform. The user wants the prompt.

---

## 4. Magnific-exclusive features relevant to TURBOSKILLS

### Spaces (saved workflows)
Magnific allows saving multi-step creative workflows as "Spaces." A TURBOSKILLS user can create a Space that chains: generate video → upscale → add audio → export. Once saved, they can run it from any chat by name. This is useful for production environments where the same workflow repeats daily.

### Multi-track timeline
Magnific includes a built-in video editor with multi-track timeline for compositing generated clips. Users can assemble multiple 4–15s Seedance clips into longer sequences without needing an external editor.

### Character training
Similar to Higgsfield's Soul Characters, Magnific supports training consistent characters. The approach and tool names differ, but the concept is the same: train once with reference photos, reuse the identity across generations.

---

## 5. Honest constraints (Magnific-specific)

- MCP actions **always consume credits**, even on unlimited plans. Warn users about cost.
- Auto model selection may not pick Seedance 2.0 for every request. Always specify the model explicitly for TURBOSKILLS prompts.
- The MCP server does not expose which model was used in auto mode — the user would need to check the resulting creation in their Magnific dashboard.
- Video upscaling and editing features are available but may consume additional credits per operation.
