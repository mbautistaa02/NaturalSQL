from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ERD_REPO = PROJECT_ROOT / "vendor" / "sqltoerdiagram"
ERD_CLI = ERD_REPO / "bin" / "cli.js"


def render_svg(
        ddl: str,
        *,
        theme: str = "dark",
        direction: str = "LR",
        spacing: str = "comfortable",
) -> str:
    node = shutil.which("node")
    if node is None:
        raise RuntimeError(
            "Node.js no está disponible. Instálalo o usa el fallback Mermaid."
        )

    if not ERD_CLI.exists():
        raise RuntimeError(
            f"No se encontró {ERD_CLI}. "
            "Clona sqltoerdiagram en vendor/sqltoerdiagram."
        )

    with tempfile.TemporaryDirectory(prefix="naturalsql-erd-") as tmp:
        tmp_path = Path(tmp)
        sql_path = tmp_path / "schema.sql"
        svg_path = tmp_path / "schema.svg"
        sql_path.write_text(ddl, encoding="utf-8")

        result = subprocess.run(
            [
                node,
                str(ERD_CLI),
                str(sql_path),
                "-o",
                str(svg_path),
                "--theme",
                theme,
                "--direction",
                direction,
                "--spacing",
                spacing,
            ],
            cwd=ERD_REPO,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

        if result.returncode != 0:
            raise RuntimeError(
                (result.stderr or result.stdout or "Error generando SVG").strip()
            )

        if not svg_path.exists():
            raise RuntimeError("sqltoerdiagram no generó el SVG.")

        return svg_path.read_text(encoding="utf-8")