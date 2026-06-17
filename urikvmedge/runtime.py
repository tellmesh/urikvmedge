"""KVM edge runtime — composes standalone capability packs on urisysedge."""

from __future__ import annotations

from urisysedge import compose
from urisysedge.runtime import Runtime, load_json, run_flow, serve
from urisysedge.env import load_urisys_env


def build_runtime(args) -> Runtime:
    config = load_json(getattr(args, "config", None))
    return compose.build_runtime(
        packs=getattr(args, "packs", "kvm,him,ocr,llm"),
        bundle=getattr(args, "bundle", None),
        config=config or {},
        events_path=getattr(args, "events", "data/events.jsonl"),
    )


__all__ = ["Runtime", "build_runtime", "load_json", "run_flow", "serve", "load_urisys_env"]
