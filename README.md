# urikvmedge

HTTP edge CLI (`urisys-kvm`) composing standalone KVM packs on `urisysedge.Runtime`.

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
