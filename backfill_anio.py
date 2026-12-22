#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
backfill_anio.py - Descarga histórica desde Ecowitt (enlace compartido público)
Uso:
  python backfill_anio.py --start 2026-01-01
  python backfill_anio.py --start 2026-01-01 --end 2026-12-21 --include-current-pdf
"""

import argparse
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

TZ_ARGENTINA = timezone(timedelta(hours=-3))
BASE_DIR = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description="Backfill histórico desde Ecowitt Share API")
    now_local = datetime.now(TZ_ARGENTINA)
    parser.add_argument("--start", default=f"{now_local.year}-01-01", help="Fecha inicial YYYY-MM-DD")
    parser.add_argument("--end", default=now_local.strftime("%Y-%m-%d"), help="Fecha final YYYY-MM-DD")
    parser.add_argument("--include-current-pdf", action="store_true", help="Generar también el PDF del mes en curso")
    args = parser.parse_args()

    cmd = [
        sys.executable,
        str(BASE_DIR / "actualizar_clima.py"),
        "--start", args.start,
        "--end", args.end,
        "--generate-all-pdfs",
    ]
    if args.include_current_pdf:
        cmd.append("--include-current-pdf")

    print("Ejecutando:", " ".join(cmd))
    res = subprocess.run(cmd, cwd=str(BASE_DIR))
    sys.exit(res.returncode)


if __name__ == "__main__":
    main()
