import numpy as np

def temperature_scale(probs, temperature=1.8):
    probs = np.clip(probs, 1e-6, 1 - 1e-6)
    logits = np.log(probs / (1 - probs))
    scaled_logits = logits / temperature
    return 1 / (1 + np.exp(-scaled_logits))
