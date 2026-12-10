"""Module 1 tests: tensors, broadcasting, and autograd."""

import torch


def test_broadcasting_addition():
    x = torch.ones((4, 3))
    b = torch.tensor([10.0, 20.0, 30.0])
    out = x + b
    assert out.shape == (4, 3)
    assert torch.allclose(out[0], torch.tensor([11.0, 21.0, 31.0]))


def test_autograd_scalar_gradient():
    w = torch.tensor(2.0, requires_grad=True)
    x = torch.tensor(3.0)
    loss = (w * x - 10.0) ** 2
    loss.backward()
    # d/dw ((3w - 10)^2) at w=2 is 2*(6-10)*3 = -24
    assert w.grad is not None
    assert torch.isclose(w.grad, torch.tensor(-24.0))

