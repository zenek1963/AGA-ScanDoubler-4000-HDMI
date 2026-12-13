"""Nominal Abracon ASE body envelope, 3.2 x 2.5 x 1.2 mm, centred on Y1."""
from pathlib import Path
import cadquery as cq

body = cq.Workplane("XY").box(3.2, 2.5, 1.2, centered=(True, True, False))
assembly = cq.Assembly()
assembly.add(body, name="ASE_body_envelope", color=cq.Color(0.65, 0.66, 0.65))
assembly.save(str(Path(__file__).resolve().parents[1] / "ASE_outline.step"))
