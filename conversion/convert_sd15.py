"""MediaPipe Image Generator conversion of SD 1.5, safetensors input.

Same output as google-ai-edge/mediapipe-samples tools/image_generator_converter/convert.py
(commit c9045f76603d984c4a7e82254c6f25f0f4843cc3): every tensor of the checkpoint's state dict except the
VAE encoder ("first_stage_model.encoder"), written as raw float16 to "<key>.bin", plus the CLIP BPE vocab.
Only change: the checkpoint is read with safetensors (no pickle) instead of torch.load on the .ckpt.
"""
import os
import sys
import urllib.request

import numpy as np
from safetensors.numpy import load_file

VOCAB_URL = "https://openaipublic.blob.core.windows.net/clip/bpe_simple_vocab_16e6.txt"

def main(src, out):
    os.makedirs(out, exist_ok=True)
    vocab = os.path.join(out, os.path.basename(VOCAB_URL))
    if not os.path.exists(vocab):
        urllib.request.urlretrieve(VOCAB_URL, vocab)
    sd = load_file(src)
    n = 0
    for k, v in sd.items():
        if "first_stage_model.encoder" in k:
            continue
        v.astype(np.float16).tofile(os.path.join(out, f"{k}.bin"))
        n += 1
    print("tensors written:", n, "of", len(sd))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
