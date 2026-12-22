from io import BytesIO

import pytest
import torch
from fastapi.testclient import TestClient
from PIL import Image

from classifier import CLASSES, GROUPS, TRAINED, load_model
from main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


def png(color):
    buffer = BytesIO()
    Image.new("RGB", (300, 200), color).save(buffer, format="PNG")
    return buffer.getvalue()


def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_predict_returns_scores(client):
    response = client.post("/predict", files={"file": ("a.png", png("gray"), "image/png")})
    assert response.status_code == 200
    body = response.json()
    assert set(body["scores"]) == {*(CLASSES if TRAINED.exists() else GROUPS), "other"}
    assert sum(body["scores"].values()) == pytest.approx(1.0, abs=1e-4)
    top = [entry["score"] for entry in body["top"]]
    assert len(top) == (3 if TRAINED.exists() else 20)
    assert top == sorted(top, reverse=True)
    assert all(entry["name"] for entry in body["top"])


def test_groups_do_not_overlap():
    indices = [i for group in GROUPS.values() for i in group]
    assert len(indices) == len(set(indices))
    assert all(0 <= i < 1000 for i in indices)


def test_rejects_non_image(client):
    response = client.post("/predict", files={"file": ("a.txt", b"hello", "text/plain")})
    assert response.status_code == 400


def test_reparameterization_keeps_output():
    """The authors' replace_batchnorm must not change what the model predicts."""
    torch.manual_seed(0)
    x = torch.rand(2, 3, 224, 224)
    with torch.inference_mode():
        original = load_model(fuse=False)(x)
        fused = load_model(fuse=True)(x)
    assert torch.allclose(original, fused, atol=1e-3)


def test_explain_matches_predict(client):
    """The step-by-step run must give the same numbers as the normal prediction."""
    upload = {"file": ("a.png", png("orange"), "image/png")}
    plain = client.post("/predict", files=upload).json()
    response = client.post("/explain", files=upload)
    assert response.status_code == 200
    body = response.json()
    assert [stage["name"] for stage in body["features"]] == ["Stem", "Stage 1", "Stage 2", "Stage 3", "Stage 4"]
    assert [stage["shape"] for stage in body["features"]] == [
        [48, 56, 56], [48, 56, 56], [96, 28, 28], [192, 14, 14], [384, 7, 7]]
    assert len(body["classification"]["pooled"]) == 384
    assert body["decision"]["label"] == plain["label"]
    for group in body["decision"]["groups"]:
        assert group["score"] == pytest.approx(plain["scores"][group["name"]], abs=1e-5)
    assert body["classification"]["top"][0]["score"] == pytest.approx(plain["top"][0]["score"], abs=1e-5)
