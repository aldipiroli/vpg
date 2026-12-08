# Vanilla Policy Gradients

From scratch implementation of Vanilla Policy Gradients (VPG).

### Clone and install dependencies

```
git clone https://github.com/aldipiroli/vpg.git
cd vpg && uv sync
```

### Training

```
uv run vpg/train.py vpg/configs/vpg.yaml
```

### Evaluate Policy

```
uv run vpg/evaluate.py vpg/configs/vpg.yaml --ckpt path/to/ckpt
```

### Qualitative Results

https://github.com/user-attachments/assets/7525dafe-adb9-48ec-8186-061fc717b78b
