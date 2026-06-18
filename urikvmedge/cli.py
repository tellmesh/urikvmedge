"""KVM edge CLI — generic command surface from the shared uri_control.edge.cli builder;
pack composition lives in .runtime (uri_control.edge.compose)."""

from __future__ import annotations

import argparse
import os

from uri_control.edge.cli import build_edge_cli

from .runtime import build_runtime as _build_runtime, load_urisys_env


def _add_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--packs", default="kvm,him,ocr,llm")
    parser.add_argument("--bundle", default=None, help="UriBundle Markpact; packs are derived from its imported contracts.")
    parser.add_argument("--config", default=os.environ.get("URISYS_CONFIG", "config/kvm-profile.json"))
    parser.add_argument("--events", default="data/events.jsonl")


def _runtime(args: argparse.Namespace):
    load_urisys_env()
    return _build_runtime(args)


main = build_edge_cli(
    "urisys-kvm",
    _runtime,
    service="urikvm",
    default_port=8794,
    allow_real=True,
    add_arguments=_add_arguments,
)


if __name__ == "__main__":
    raise SystemExit(main())
