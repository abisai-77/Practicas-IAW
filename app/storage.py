from pathlib import Path

TAMANO_MAXIMO = 2 * 1024 * 1024  # 2 MB

FIRMAS = {
    b"%PDF-": ("application/pdf", ".pdf"),
    b"\x89PNG\r\n\x1a\n": ("image/png", ".png"),
    b"\xff\xd8\xff": ("image/jpeg", ".jpg"),
}


def detectar_tipo(contenido: bytes) -> tuple[str, str] | None:
    for firma, tipo in FIRMAS.items():
        if contenido.startswith(firma):
            return tipo
    return None


def get_upload_dir() -> Path:
    carpeta = Path("uploads")
    carpeta.mkdir(exist_ok=True)
    return carpeta