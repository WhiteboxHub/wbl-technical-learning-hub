"""Modules 2-7 tests: architectures, diagnostics, and training convergence."""

import torch

from dl_lab.data_gen import make_shape_dataset
from dl_lab.diagnostics import check_loss_health, count_parameters, trace_shapes
from dl_lab.models import ChurnMLP, ShapeCNN, TransferShapeHead
from dl_lab.train import train_churn, train_delivery, train_sentiment, train_shape


def test_delivery_training_converges():
    res = train_delivery(epochs=60, lr=0.05, save=False)
    assert check_loss_health(res["losses"]) == "healthy"
    assert res["losses"][-1] < res["losses"][0]


def test_churn_training_converges():
    res = train_churn(epochs=25, lr=0.02, save=False)
    assert check_loss_health(res["losses"]) == "healthy"
    assert res["val_acc"] >= 0.75


def test_shape_cnn_trace_and_training():
    model = ShapeCNN(num_classes=3)
    records = trace_shapes(model, torch.randn(1, 1, 28, 28))
    assert records[-1]["output_shape"] == (1, 3)

    res = train_shape(epochs=8, lr=0.005, save=False)
    assert res["val_acc"] >= 0.80


def test_sentiment_training_converges():
    res = train_sentiment(epochs=20, lr=0.01, save=False)
    assert res["val_acc"] >= 0.85


def test_transfer_learning_freezes_backbone():
    backbone = ShapeCNN(num_classes=3)
    transfer = TransferShapeHead(backbone, num_classes=2, freeze_backbone=True)
    assert count_parameters(transfer, trainable_only=True) < count_parameters(transfer, trainable_only=False)
    x, _ = make_shape_dataset(n_per_class=2)
    out = transfer(x[:2])
    assert out.shape == (2, 2)


def test_churn_mlp_eval_mode_allows_batch_1():
    model = ChurnMLP()
    model.eval()
    with torch.no_grad():
        out = model(torch.randn(1, 4))
    assert out.shape == (1, 1)

