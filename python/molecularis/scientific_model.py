"""Agentics Molecularis modality-aware scientific model and gated training API."""
from __future__ import annotations

import hashlib
import json
import math
import random
from datetime import datetime
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


@dataclass(frozen=True)
class ScientificModelConfig:
    vocab_size: int
    modality_count: int = 16
    hidden_size: int = 256
    layer_count: int = 4
    attention_heads: int = 8
    feedforward_size: int = 1024
    max_sequence_length: int = 1024
    scalar_feature_count: int = 0
    regression_target_count: int = 1
    dropout: float = 0.1

    def validate(self) -> None:
        values = (self.vocab_size, self.modality_count, self.hidden_size, self.layer_count,
                  self.attention_heads, self.feedforward_size, self.max_sequence_length,
                  self.scalar_feature_count, self.regression_target_count)
        if any(isinstance(v, bool) or not isinstance(v, int) for v in values):
            raise ValueError("model dimensions must be integers")
        if self.vocab_size < 8 or self.modality_count < 1 or self.hidden_size < 8:
            raise ValueError("vocabulary, modality and hidden dimensions are too small")
        if self.layer_count < 1 or self.attention_heads < 1 or self.hidden_size % self.attention_heads:
            raise ValueError("hidden_size must be divisible by positive attention_heads")
        if self.feedforward_size < self.hidden_size or self.max_sequence_length < 2:
            raise ValueError("feedforward and sequence dimensions are invalid")
        if self.scalar_feature_count < 0 or self.regression_target_count < 1:
            raise ValueError("feature and target dimensions are invalid")
        if not math.isfinite(self.dropout) or not 0 <= self.dropout < 1:
            raise ValueError("dropout must be finite and in [0, 1)")


@dataclass(frozen=True)
class TrainingAuthorization:
    p0_accepted: bool
    dataset_training_approved: bool
    patient_data: bool
    reviewer: str
    reviewed_at: str
    evidence_reference: str
    approved_scope: str
    dataset_snapshot_sha256: str

    def validate(self) -> None:
        if self.p0_accepted is not True:
            raise PermissionError("training blocked: P0 institutional acceptance is not recorded")
        if self.dataset_training_approved is not True:
            raise PermissionError("training blocked: dataset training permission is not approved")
        if self.patient_data is not False:
            raise PermissionError("training blocked: patient data is outside current policy")
        if not all(isinstance(v, str) and v.strip() for v in
                   (self.reviewer, self.reviewed_at, self.evidence_reference, self.approved_scope,
                    self.dataset_snapshot_sha256)):
            raise PermissionError("training authorization requires reviewer, date, evidence and scope")
        try:
            reviewed = datetime.fromisoformat(self.reviewed_at.replace("Z", "+00:00"))
        except ValueError as error:
            raise PermissionError("training review timestamp must be valid ISO-8601 UTC") from error
        if reviewed.tzinfo is None or reviewed.utcoffset() is None or reviewed.utcoffset().total_seconds() != 0:
            raise PermissionError("training review timestamp must be timezone-aware UTC")
        if len(self.dataset_snapshot_sha256) != 64 or any(ch not in "0123456789abcdef" for ch in self.dataset_snapshot_sha256):
            raise PermissionError("training requires an exact lowercase SHA-256 dataset snapshot identity")


@dataclass(frozen=True)
class ScientificVocabulary:
    """Deterministic vocabulary; fit on training partition only."""

    tokens: tuple[str, ...]
    schema: str = "agentics.scientific-vocabulary.v1"

    @classmethod
    def build(cls, training_documents: Iterable[Sequence[str]]) -> "ScientificVocabulary":
        reserved = ("<pad>", "<unk>", "<mask>", "<bos>", "<eos>")
        observed = {token for doc in training_documents for token in doc
                    if isinstance(token, str) and token and token not in reserved}
        return cls(tokens=reserved + tuple(sorted(observed)))

    def validate(self) -> None:
        if self.schema != "agentics.scientific-vocabulary.v1":
            raise ValueError("unsupported vocabulary schema")
        if len(self.tokens) < 5 or self.tokens[:5] != ("<pad>", "<unk>", "<mask>", "<bos>", "<eos>"):
            raise ValueError("vocabulary special-token contract is invalid")
        if len(set(self.tokens)) != len(self.tokens) or any(not isinstance(t, str) or not t for t in self.tokens):
            raise ValueError("vocabulary tokens must be unique non-empty strings")

    @property
    def digest(self) -> str:
        self.validate()
        return hashlib.sha256(_canonical({"schema": self.schema, "tokens": self.tokens})).hexdigest()

    def encode(self, tokens: Sequence[str], *, add_boundaries: bool = True) -> list[int]:
        self.validate()
        index = {token: i for i, token in enumerate(self.tokens)}
        ids = [index.get(token, 1) for token in tokens]
        return [3, *ids, 4] if add_boundaries else ids

    def decode(self, ids: Sequence[int], *, omit_special: bool = True) -> list[str]:
        self.validate()
        result = []
        for token_id in ids:
            if isinstance(token_id, bool) or not isinstance(token_id, int) or not 0 <= token_id < len(self.tokens):
                raise ValueError("token ID is outside vocabulary")
            token = self.tokens[token_id]
            if not omit_special or token not in ("<pad>", "<unk>", "<mask>", "<bos>", "<eos>"):
                result.append(token)
        return result

    def to_dict(self) -> dict[str, Any]:
        self.validate()
        return {"schema": self.schema, "tokens": list(self.tokens), "sha256": self.digest}


def create_scientific_model(config: ScientificModelConfig) -> Any:
    """Create a PyTorch model lazily; PyTorch remains optional for core Molecularis."""
    config.validate()
    try:
        import torch
        from torch import nn
    except ImportError as error:
        raise RuntimeError("install the optional model extra to use the PyTorch backend") from error

    class ScientificEncoder(nn.Module):
        def __init__(self) -> None:
            super().__init__()
            self.config = config
            self.token_embedding = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=0)
            self.modality_embedding = nn.Embedding(config.modality_count, config.hidden_size)
            self.position_embedding = nn.Embedding(config.max_sequence_length, config.hidden_size)
            self.scalar_projection = (nn.Linear(config.scalar_feature_count, config.hidden_size)
                                      if config.scalar_feature_count else None)
            layer = nn.TransformerEncoderLayer(
                d_model=config.hidden_size, nhead=config.attention_heads,
                dim_feedforward=config.feedforward_size, dropout=config.dropout,
                batch_first=True, norm_first=True, activation="gelu",
            )
            self.encoder = nn.TransformerEncoder(layer, num_layers=config.layer_count,
                                                 enable_nested_tensor=False)
            self.final_norm = nn.LayerNorm(config.hidden_size)
            self.masked_token_head = nn.Linear(config.hidden_size, config.vocab_size, bias=False)
            self.regression_head = nn.Sequential(
                nn.Linear(config.hidden_size, config.hidden_size), nn.GELU(),
                nn.Linear(config.hidden_size, config.regression_target_count),
            )
            self.masked_token_head.weight = self.token_embedding.weight

        def forward(self, token_ids: Any, modality_ids: Any, attention_mask: Any,
                    scalar_features: Any = None) -> dict[str, Any]:
            if token_ids.ndim != 2 or modality_ids.shape != token_ids.shape or attention_mask.shape != token_ids.shape:
                raise ValueError("token, modality and attention tensors need identical [batch, sequence] shapes")
            if token_ids.shape[1] > config.max_sequence_length:
                raise ValueError("sequence exceeds configured maximum length")
            if not attention_mask.bool().any(dim=1).all():
                raise ValueError("every sequence must contain at least one attended token")
            positions = torch.arange(token_ids.shape[1], device=token_ids.device).unsqueeze(0)
            hidden = (self.token_embedding(token_ids) + self.modality_embedding(modality_ids)
                      + self.position_embedding(positions))
            if self.scalar_projection is not None:
                expected = (token_ids.shape[0], token_ids.shape[1], config.scalar_feature_count)
                if scalar_features is None or scalar_features.shape != expected:
                    raise ValueError("configured scalar features require [batch, sequence, features] shape")
                hidden = hidden + self.scalar_projection(scalar_features)
            elif scalar_features is not None:
                raise ValueError("scalar features supplied but scalar_feature_count is zero")
            encoded = self.final_norm(self.encoder(hidden, src_key_padding_mask=~attention_mask.bool()))
            weights = attention_mask.to(encoded.dtype).unsqueeze(-1)
            pooled = (encoded * weights).sum(dim=1) / weights.sum(dim=1).clamp_min(1.0)
            return {"hidden_states": encoded,
                    "masked_token_logits": self.masked_token_head(encoded),
                    "regression": self.regression_head(pooled)}

    return ScientificEncoder()


def train_masked_model(model: Any, batches: Iterable[Mapping[str, Any]], *,
                       authorization: TrainingAuthorization,
                       authorization_verifier: Callable[[TrainingAuthorization], bool],
                       output_dir: str | Path,
                       epochs: int = 1, learning_rate: float = 3e-4, seed: int = 42,
                       device: str = "auto") -> dict[str, Any]:
    """Train masked-token objective only after explicit institutional/data authorization."""
    if not callable(authorization_verifier) or authorization_verifier(authorization) is not True:
        raise PermissionError("training blocked: trusted institutional authorization verifier rejected request")
    authorization.validate()
    if not isinstance(getattr(model, "config", None), ScientificModelConfig):
        raise ValueError("model must be created by create_scientific_model with a validated config")
    if isinstance(epochs, bool) or not isinstance(epochs, int) or not 1 <= epochs <= 100:
        raise ValueError("epochs must be an integer from 1 through 100")
    if not math.isfinite(learning_rate) or not 0 < learning_rate <= 1e-2:
        raise ValueError("learning_rate must be finite and in (0, 0.01]")
    if isinstance(seed, bool) or not isinstance(seed, int) or not 0 <= seed <= 2**32 - 1:
        raise ValueError("seed must be an unsigned 32-bit integer")
    try:
        import torch
        from torch.nn import functional as functional
    except ImportError as error:
        raise RuntimeError("install the optional model extra to train") from error
    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    if device.startswith("cuda") and not torch.cuda.is_available():
        raise RuntimeError("CUDA was requested but is unavailable")
    if device != "cpu" and not device.startswith("cuda"):
        raise ValueError("device must be auto, cpu or CUDA")
    if epochs > 1 and iter(batches) is batches:
        raise ValueError("multi-epoch training requires a re-iterable batch source")
    random.seed(seed)
    torch.manual_seed(seed)
    if device.startswith("cuda"):
        torch.cuda.manual_seed_all(seed)
    model.to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate)
    history: list[dict[str, float]] = []
    for epoch in range(epochs):
        model.train()
        weighted_loss = 0.0
        masked_count = 0
        for batch in batches:
            if any(key not in batch for key in ("token_ids", "modality_ids", "attention_mask", "labels")):
                raise ValueError("batch requires token_ids, modality_ids, attention_mask and labels")
            tokens = torch.as_tensor(batch["token_ids"], dtype=torch.long, device=device)
            modalities = torch.as_tensor(batch["modality_ids"], dtype=torch.long, device=device)
            mask = torch.as_tensor(batch["attention_mask"], dtype=torch.bool, device=device)
            labels = torch.as_tensor(batch["labels"], dtype=torch.long, device=device)
            optimizer.zero_grad(set_to_none=True)
            scalar = (torch.as_tensor(batch["scalar_features"], dtype=torch.float32, device=device)
                      if "scalar_features" in batch else None)
            output = model(tokens, modalities, mask, scalar)
            logits = output["masked_token_logits"]
            loss = functional.cross_entropy(logits.reshape(-1, logits.shape[-1]),
                                            labels.reshape(-1), ignore_index=-100)
            if not torch.isfinite(loss):
                raise RuntimeError("non-finite loss; aborting without checkpoint publication")
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()
            count = int((labels != -100).sum().item())
            weighted_loss += float(loss.detach().item()) * count
            masked_count += count
        if masked_count == 0:
            raise ValueError("training epoch contained no masked target tokens")
        history.append({"epoch": float(epoch + 1), "masked_token_loss": weighted_loss / masked_count})
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    checkpoint = target / "agentics-scientific-model.pt"
    temporary = target / ".agentics-scientific-model.pt.tmp"
    torch.save({"state_dict": model.state_dict(), "model_config": asdict(model.config),
                "seed": seed, "training_history": history}, temporary)
    temporary.replace(checkpoint)
    digest = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    manifest = {"schema": "agentics.model-checkpoint.v1", "checkpoint_sha256": digest,
                "model_config": asdict(model.config), "seed": seed, "device": device,
                "training_history": history, "authorization": asdict(authorization),
                "training_objective": "masked_token_prediction"}
    manifest_path = target / "model-manifest.json"
    manifest_path.write_bytes(_canonical(manifest))
    return {**manifest, "checkpoint_path": str(checkpoint), "manifest_path": str(manifest_path)}
