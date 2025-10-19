"""Video post-processing helpers."""

from __future__ import annotations

import logging
import subprocess
from pathlib import Path

logger = logging.getLogger(__name__)


def _build_filters(watermark_text: str) -> str:
    filters = ["scale=1280:720"]
    if watermark_text:
        escaped = (
            watermark_text.replace("\\", r"\\\\")
            .replace("'", r"\\'")
            .replace(":", r"\\:")
        )
        filters.append(
            "drawtext=text='{}':fontcolor=white@0.15:fontsize=48:"
            "x=(w-text_w)/2:y=(h-text_h)/2".format(escaped)
        )
    return ",".join(filters)


def enhance_video(input_path: str, watermark_text: str = "") -> str:
    """Generate a 720p copy of ``input_path`` and optionally watermark it."""
    source = Path(input_path)
    output = source.with_name(f"{source.stem}_hd{source.suffix}")
    vf_filters = _build_filters(watermark_text)

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(source),
        "-vf",
        vf_filters,
        "-c:a",
        "copy",
        str(output),
    ]

    logger.info("Enhancing video %s -> %s", source, output)
    subprocess.run(cmd, check=True)
    return str(output)
