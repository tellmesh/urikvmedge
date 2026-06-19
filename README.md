# urikvmedge

HTTP edge CLI (`urisys-kvm`) composing standalone KVM packs on `uri_control.edge.Runtime``.

```bash
urisys-kvm --config config/kvm-profile.json serve --host 0.0.0.0 --port 8794
```

## Packs loaded

| Alias | Package |
|-------|---------|
| kvm | `urikvm` |
| him | `urihim` |
| ocr | `uriocr` |
| llm | `urillm` |

Docker demo: [`urikvm-docker`](../urikvm-docker/).

Licensed under Apache-2.0.

## Ekosystem TellMesh

Orchestrator: **[urisys](https://github.com/tellmesh/urisys)** · Mapa: **[MESH.md](https://github.com/tellmesh/urisys/blob/main/docs/MESH.md)** · Model: **[ECOSYSTEM.md](https://github.com/tellmesh/urisys/blob/main/docs/ECOSYSTEM.md)**

| Pole | Wartość |
|------|---------|
| **Warstwa** | Edge CLI |
| **CLI** | `urisys-kvm` |
| **Runtime** | `uri_control.edge` (`uricontrol`) |
| **Packi** | urikvm, urihim, uriocr, urillm |
| **Port** | 8794 |

Runtime edge: **`uri_control.edge`** w pakiecie **`uricontrol`** (legacy PyPI `uricore` / `urisysedge` usunięty 2026-06).
Resolver intencji: **`uriresolver`** (`uri_resolver`) + transport w **`uritransport`**; policy gate: **`uriguard`** (`uri_guard`).

<!-- end-ecosystem -->
