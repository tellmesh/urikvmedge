"""KVM edge runtime — composes standalone capability packs on urisysedge."""

from __future__ import annotations

from urisysedge.runtime import Runtime, load_json, run_flow, serve
from urisysedge.env import load_urisys_env


def build_runtime(args) -> Runtime:
    config = load_json(getattr(args, "config", None))
    rt = Runtime(events_path=getattr(args, "events", "data/events.jsonl"), config=config or {})
    packs = set(filter(None, (getattr(args, "packs", "kvm,him,ocr,llm") or "").split(",")))
    if "him" in packs:
        import urihim

        urihim.register(rt)
    if "ocr" in packs:
        import uriocr

        uriocr.register(rt)
    if "llm" in packs:
        import urillm

        urillm.register(rt)
    if "kvm" in packs:
        import urikvm

        urikvm.register(rt)
    return rt


__all__ = ["Runtime", "build_runtime", "load_json", "run_flow", "serve", "load_urisys_env"]
