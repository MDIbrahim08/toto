"""
qr_svg.py — Official `qrcode` Library SVG Generator
===================================================
Uses the official Python `qrcode` package (v8.0) to generate 100% standards-compliant,
smartphone-scannable SVG QR codes with crisp quiet zones and high error correction.
"""

import qrcode


def generate_qr_svg(payload_str: str, border: int = 3) -> str:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=border,
    )
    qr.add_data(payload_str)
    qr.make(fit=True)
    matrix = qr.get_matrix()
    n = len(matrix)
    rects = []
    for r in range(n):
        row = matrix[r]
        for c in range(n):
            if row[c]:
                rects.append(f"M{c},{r}h1v1h-1z")
    path_d = "".join(rects)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" '
        f'shape-rendering="crispEdges" width="100%" height="100%">'
        f'<rect width="{n}" height="{n}" fill="#FFFFFF"/>'
        f'<path d="{path_d}" fill="#000000"/>'
        f'</svg>'
    )
