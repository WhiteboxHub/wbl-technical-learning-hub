# Module 7 — Transfer Learning & Checkpointing

Teach-skill content file. Stack: `lab` container (`scripts/setup.sh` READY).
Time: about 60–75 minutes.

## Objectives
By the end, candidates can save and load `state_dict()` safely, freeze a pretrained backbone (`requires_grad=False`), and fine-tune a new classification head.

## Stack requirements
`scripts/setup.sh` READY.

---

### Beat 7.1 — Saving & Loading Models (`state_dict()` vs Full Pickle)
- **Visual:** NEW slide: "Always save `model.state_dict()`, never pickle the whole class"
- **Say:**
  - `model.state_dict()` is a plain Python dictionary mapping layer names to parameter tensors.
  - Saving `state_dict()` keeps checkpoints portable across code refactors and allows `weights_only=True` on `torch.load()`.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python scripts/inspect_tensor.py /app/artifacts/shape.pt 2>/dev/null || \
  docker compose exec -T lab python -c "
  import torch
  ckpt = torch.load('/app/artifacts/shape.pt', map_location='cpu', weights_only=True)
  for k, v in ckpt['state_dict'].items():
      print(f'{k:25s} {tuple(v.shape)}')
  print('val_acc:', ckpt['val_acc'])
  "
  ```
  **Point out:** Every Conv2d and Linear weight/bias tensor is stored cleanly by name.
- **Ask:**
  - Q: Why is `torch.save(model.state_dict(), path)` preferred over `torch.save(model, path)`? — A: Saving the whole model uses Python pickle tied to exact file/class paths and can execute arbitrary code on load.
- **Done when:** candidates know `state_dict()` + `weights_only=True`.

### Beat 7.2 — Freezing a Backbone & Replacing the Head (`TransferShapeHead`)
- **Visual:** NEW slide: "Reuse learned edge/shape filters; train only the new 2-class head"
- **Say:**
  - Early CNN layers learn general visual features (edges, corners).
  - With `TransferShapeHead(backbone, num_classes=2, freeze_backbone=True)`, we set `p.requires_grad = False` on `backbone.features` and train only the new linear head—fast and data-efficient!
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  from dl_lab.models import ShapeCNN, TransferShapeHead
  from dl_lab.diagnostics import count_parameters
  backbone = ShapeCNN(num_classes=3)
  ckpt = torch.load('/app/artifacts/shape.pt', map_location='cpu', weights_only=True)
  backbone.load_state_dict(ckpt['state_dict'])
  transfer = TransferShapeHead(backbone, num_classes=2, freeze_backbone=True)
  print('Total params    :', count_parameters(transfer, trainable_only=False))
  print('Trainable params:', count_parameters(transfer, trainable_only=True))
  "
  ```
  **Point out:** Out of ~5,000+ conv parameters, only the new head's `3,138` parameters have `requires_grad=True`!
- **Ask:**
  - Q: When should you unfreeze the backbone and fine-tune all layers with a tiny LR? — A: When your target dataset is large or visually very different from the pretraining domain.
- **Done when:** candidates can freeze parameters and verify trainable counts.

---

## Exercise (15 minutes)
1. Load `/app/artifacts/shape.pt` into `ShapeCNN()`, wrap it in `TransferShapeHead(backbone, num_classes=2, freeze_backbone=True)`.
2. Create a binary target (`y_bin = (y == 0).long()` — "is it a circle or not?") from `make_shape_dataset(n_per_class=40)` and train **only** `transfer.head.parameters()` for 5 epochs with Adam (`lr=0.01`).
3. Verify the backbone weights did not change (`torch.equal` before vs after).

## Done-check
1. Save and load a `state_dict()` with `map_location="cpu"`.
2. Freeze a backbone with `requires_grad = False`.
3. Explain when to freeze vs fine-tune.

## Clean-up
None needed.

