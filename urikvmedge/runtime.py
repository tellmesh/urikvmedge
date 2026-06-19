"""KVM edge runtime — composes standalone capability packs on urisysedge."""

from __future__ import annotations

from uri_control.edge.runtime import Runtime, load_json, run_flow, serve
from uri_control.edge.compose import build_runtime as compose_build_runtime
from uri_control.edge.env import load_urisys_env


def build_runtime(args) -> Runtime:
    config = load_json(getattr(args, "config", None))
    return compose_build_runtime(
        packs=getattr(args, "packs", "kvm,him,ocr,llm"),
        bundle=getattr(args, "bundle", None),
        config=config or {},
        events_path=getattr(args, "events", "data/events.jsonl"),
    )


__all__ = ["Runtime", "build_runtime", "load_json", "run_flow", "serve", "load_urisys_env"]
