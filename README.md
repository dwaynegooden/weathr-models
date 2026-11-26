# weathr-models

Public model files that the WeathR app downloads when you opt in. Nothing in this repository is code that runs in
the app. It holds the files, how they were made, and the licence that comes with them.

## `sd15-mediapipe-fp16`: Stable Diffusion v1.5 for the MediaPipe Image Generator

WeathR can draw a background picture on the phone itself ("on-phone AI backgrounds", Settings > Backgrounds) with
Google's MediaPipe Image Generator (`com.google.mediapipe:tasks-vision-image-generator:0.10.26.1`, Android, arm64,
GPU). The generator needs Stable Diffusion v1.5 weights in its own folder format. Google never hosted a converted
model, so it is converted here and attached to this repository's
[release `sd15-mediapipe-fp16-v1`](../../releases/tag/sd15-mediapipe-fp16-v1).

| | |
|---|---|
| Source model | [`stable-diffusion-v1-5/stable-diffusion-v1-5`](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5) on Hugging Face |
| Source revision | `451f4fe16113bff5a5d2269ed5ad43b0592e9a14` |
| Source file | `v1-5-pruned-emaonly.safetensors`, 4,265,146,304 bytes, sha256 `6ce0161689b3853acaa03779ec93eafe75a02f4ced659bee03f50797806fa2fa` |
| Original authors | Robin Rombach and Patrick Esser (Runway / CompVis); see the model card |
| Licence | CreativeML OpenRAIL-M, full text in [`LICENSE`](LICENSE) |
| Converter | Google's `image_generator_converter/convert.py`, [google-ai-edge/mediapipe-samples@c9045f7](https://github.com/google-ai-edge/mediapipe-samples/tree/c9045f76603d984c4a7e82254c6f25f0f4843cc3/tools/image_generator_converter) (sha256 `6b678936fdc018fe144bc000f7d66f4cbcffee50094bff165c6f3a0aac50c0f4`; Google removed it in 2026, so a copy is in [`conversion/upstream_convert.py`](conversion/upstream_convert.py)) |
| Converted with | [`conversion/convert_sd15.py`](conversion/convert_sd15.py): the same logic reading the `.safetensors` file (no pickle). Python 3.12.15, numpy 2.1.3, safetensors 0.4.5, Ubuntu on WSL 2, 2026-11-26 |
| Output | 1,039 tensors as raw float16 `<name>.bin` files plus the CLIP BPE vocabulary `bpe_simple_vocab_16e6.txt` (from `openaipublic.blob.core.windows.net/clip/`): 1,040 files, 2,067,362,572 bytes |
| Release assets | 3 plain tar parts made by [`conversion/pack.sh`](conversion/pack.sh). Each part unpacks on its own into the same folder. Checksums in [`SHA256SUMS`](sd15-mediapipe-fp16/SHA256SUMS), one per part; [`files.sha256`](sd15-mediapipe-fp16/files.sha256) lists every file inside |

```
253f33dbcc706c21e1ec6cc1ff108bee37358c57d091b7d330012a03718d7e0b  sd15-mediapipe-fp16.part1.tar   983,009,280 bytes
598a6fe3fcedb2b87d3d88e9a9321e034768d76652056851a85488d53ed265fc  sd15-mediapipe-fp16.part2.tar   999,802,880 bytes
97b0025e3b3028d1bc52105a0174a2e6ec1c822c6a088973b6f727fcca61bad5  sd15-mediapipe-fp16.part3.tar    85,186,560 bytes
```

### What was changed (licence paragraph 4)

These files are a **modified** form of the model ("Derivative of the Model"):

- converted from 32-bit floats to 16-bit floats (`float16`), one raw file per tensor;
- the VAE **encoder** (`first_stage_model.encoder.*`) was left out, because the image generator only decodes;
- the checkpoint's `model_ema.num_updates` step counter does not fit in 16 bits and became infinity, as it does
  with Google's own converter. The generator does not read it.

Nothing was fine-tuned or retrained. The weights are otherwise Stable Diffusion v1.5 as published.

### Steps to reproduce

```bash
mkdir -p ~/wm/dl ~/wm/out ~/wm/scripts && cp conversion/*.py conversion/*.sh ~/wm/scripts/
curl -L -o ~/wm/dl/v1-5-pruned-emaonly.safetensors \
  https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/resolve/451f4fe16113bff5a5d2269ed5ad43b0592e9a14/v1-5-pruned-emaonly.safetensors
sha256sum ~/wm/dl/v1-5-pruned-emaonly.safetensors   # 6ce01616...a2fa
uv venv -p 3.12 ~/wm/venv && uv pip install -p ~/wm/venv/bin/python safetensors==0.4.5 numpy==2.1.3
cd ~/wm/out && ~/wm/venv/bin/python -I ~/wm/scripts/convert_sd15.py ~/wm/dl/v1-5-pruned-emaonly.safetensors ~/wm/out/bins
bash ~/wm/scripts/pack.sh   # writes ~/wm/out/rel/*.tar and SHA256SUMS
```

## Licence and use restrictions

The model is licensed under the **CreativeML Open RAIL-M** licence ([`LICENSE`](LICENSE), copied unchanged from
[CompVis/stable-diffusion-license](https://huggingface.co/spaces/CompVis/stable-diffusion-license)). Anyone who
downloads these files, directly or through WeathR, receives them under that licence and **must follow its
paragraph 5 use restrictions (Attachment A)**. You agree not to use the model or its derivatives:

- in any way that violates any applicable national, federal, state, local or international law or regulation;
- for the purpose of exploiting, harming or attempting to exploit or harm minors in any way;
- to generate or disseminate verifiably false information and/or content with the purpose of harming others;
- to generate or disseminate personal identifiable information that can be used to harm an individual;
- to defame, disparage or otherwise harass others;
- for fully automated decision making that adversely impacts an individual's legal rights or otherwise creates or
  modifies a binding, enforceable obligation;
- for any use intended to or which has the effect of discriminating against or harming individuals or groups based
  on online or offline social behavior or known or predicted personal or personality characteristics;
- to exploit any of the vulnerabilities of a specific group of persons based on their age, social, physical or
  mental characteristics, in order to materially distort the behavior of a person pertaining to that group in a
  manner that causes or is likely to cause that person or another person physical or psychological harm;
- for any use intended to or which has the effect of discriminating against individuals or groups based on legally
  protected characteristics or categories;
- to provide medical advice and medical results interpretation;
- to generate or disseminate information for the purpose to be used for administration of justice, law
  enforcement, immigration or asylum processes, such as predicting an individual will commit fraud/crime commitment.

The model is provided "AS IS", without warranties of any kind (licence paragraph 9). You are accountable for the
pictures you generate (paragraph 6). WeathR only ever asks the model for weather landscapes, with no people in them,
and shows the user these terms before the download starts.

The conversion scripts in [`conversion/`](conversion/) are Apache 2.0: `upstream_convert.py` is Google's, and the
two others are adapted from it.
