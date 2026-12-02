"""Tests for Agentics scientific model contracts and P0 gate."""
import pytest

from molecularis.scientific_model import (
    ScientificModelConfig, ScientificVocabulary, TrainingAuthorization,
    create_scientific_model,
)


def test_model_config_validates_attention_geometry():
    ScientificModelConfig(vocab_size=32, hidden_size=32, attention_heads=4).validate()
    with pytest.raises(ValueError, match="divisible"):
        ScientificModelConfig(vocab_size=32, hidden_size=30, attention_heads=4).validate()


def test_vocabulary_is_deterministic_and_round_trips():
    left = ScientificVocabulary.build([["ATP", "phosphate"], ["water"]])
    right = ScientificVocabulary.build([["water"], ["phosphate", "ATP"]])
    assert left.tokens == right.tokens
    assert left.digest == right.digest
    assert left.decode(left.encode(["ATP", "unknown"])) == ["ATP"]
    assert left.encode(["not-in-training"], add_boundaries=False) == [1]


def test_vocabulary_rejects_duplicate_tokens():
    vocabulary = ScientificVocabulary(("<pad>", "<unk>", "<mask>", "<bos>", "<eos>", "<pad>"))
    with pytest.raises(ValueError, match="unique"):
        vocabulary.validate()


def test_training_is_blocked_until_p0_acceptance():
    authorization = TrainingAuthorization(
        p0_accepted=False, dataset_training_approved=True, patient_data=False,
        reviewer="reviewer", reviewed_at="2026-12-02T00:00:00Z",
        evidence_reference="https://example.org/review", approved_scope="synthetic only",
        dataset_snapshot_sha256="a" * 64,
    )
    with pytest.raises(PermissionError, match="P0"):
        authorization.validate()


def test_training_rejects_missing_dataset_permission():
    authorization = TrainingAuthorization(
        p0_accepted=True, dataset_training_approved=False, patient_data=False,
        reviewer="reviewer", reviewed_at="2026-12-02T00:00:00Z",
        evidence_reference="https://example.org/review", approved_scope="synthetic only",
        dataset_snapshot_sha256="a" * 64,
    )
    with pytest.raises(PermissionError, match="dataset"):
        authorization.validate()


def test_torch_is_optional_for_core_contracts():
    config = ScientificModelConfig(vocab_size=32, hidden_size=32, attention_heads=4)
    try:
        model = create_scientific_model(config)
    except RuntimeError as error:
        assert "optional model extra" in str(error)
    else:
        assert model.config == config



def test_training_requires_trusted_institutional_verifier(tmp_path):
    from molecularis.scientific_model import train_masked_model

    authorization = TrainingAuthorization(
        p0_accepted=True, dataset_training_approved=True, patient_data=False,
        reviewer="reviewer", reviewed_at="2026-12-02T00:00:00Z",
        evidence_reference="https://example.org/review", approved_scope="synthetic only",
        dataset_snapshot_sha256="a" * 64,
    )
    with pytest.raises(PermissionError, match="trusted institutional"):
        train_masked_model(
            model=object(), batches=[], authorization=authorization,
            authorization_verifier=lambda _: False, output_dir=tmp_path,
        )



def test_torch_backend_forward_shapes():
    torch = pytest.importorskip("torch")
    config = ScientificModelConfig(
        vocab_size=16, modality_count=3, hidden_size=16, layer_count=1,
        attention_heads=4, feedforward_size=32, max_sequence_length=8,
    )
    model = create_scientific_model(config)
    model.eval()
    tokens = torch.tensor([[3, 5, 6, 4], [3, 7, 8, 4]], dtype=torch.long)
    modalities = torch.zeros_like(tokens)
    attention = torch.ones_like(tokens, dtype=torch.bool)
    with torch.no_grad():
        output = model(tokens, modalities, attention)
    assert output["hidden_states"].shape == (2, 4, 16)
    assert output["masked_token_logits"].shape == (2, 4, 16)
    assert output["regression"].shape == (2, 1)
