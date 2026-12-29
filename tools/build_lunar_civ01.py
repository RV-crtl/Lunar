"""LUNAR CIV-01: independent, conventional educational civilian geometry.

This is a low-speed fixed-airframe concept, not the NASA X-59 or a fighter.
Values are provisional illustrative model units, not manufacturing dimensions.
No aerodynamics, propulsion, flight-control or deployment models are included.
"""
from argparse import ArgumentParser
from pathlib import Path
import json
import math


def ensure(condition, message):
    if not condition:
        raise RuntimeError(message)


def set_parm(vsp, geom, name, group, value):
    parm = vsp.FindParm(geom, name, group)
    ensure(bool(parm), f"Missing native parameter: {group}/{name}")
    vsp.SetParmVal(parm, value)
    actual = vsp.GetParmVal(parm)
    ensure(math.isclose(actual, value, rel_tol=1e-5, abs_tol=1e-6),
           f"{group}/{name} readback mismatch: {actual} versus {value}")
    return parm


def name_geom(vsp, kind, name):
    ident = vsp.AddGeom(kind, "")
    ensure(bool(ident), f"Could not add {kind}")
    vsp.SetGeomName(ident, name)
    return ident


def set_position(vsp, geom, x, z, roll=0):
    for name, value in (
        ("X_Rel_Location", x), ("Y_Rel_Location", 0),
        ("Z_Rel_Location", z), ("X_Rel_Rotation", roll),
    ):
        set_parm(vsp, geom, name, "XForm", value)


def body(vsp):
    ident = name_geom(vsp, "FUSELAGE", "01_Civilian_Body")
    set_parm(vsp, ident, "Length", "Design", 7.2)
    vsp.Update()
    surface = vsp.GetXSecSurf(ident, 0)
    ensure(vsp.GetNumXSec(surface) == 5, "Unexpected stock fuselage section count")
    for ix, location, width, height in (
        (1, 0.20, 0.92, 1.08),
        (2, 0.45, 1.03, 1.05),
        (3, 0.78, 0.45, 0.47),
    ):
        sec = vsp.GetXSec(surface, ix)
        loc = vsp.GetXSecParm(sec, "XLocPercent")
        ensure(bool(loc), "Fuselage section location parameter missing")
        vsp.SetParmVal(loc, location)
        vsp.SetXSecWidthHeight(sec, width, height)
    vsp.Update()
    vsp.SetGeomMaterialName(ident, "Aluminum")
    return ident


def lifting_surface(vsp, name, span, chord_root, chord_tip,
                    x, z, sweep, dihedral, vertical=False):
    ident = name_geom(vsp, "WING", name)
    vsp.SetDriverGroup(ident, 1, vsp.SPAN_WSECT_DRIVER,
                       vsp.ROOTC_WSECT_DRIVER, vsp.TIPC_WSECT_DRIVER)
    vsp.Update()
    for pname, value in (
        ("Span", span),
        ("Root_Chord", chord_root),
        ("Tip_Chord", chord_tip),
        ("Sweep", sweep),
        ("Dihedral", dihedral),
    ):
        set_parm(vsp, ident, pname, "XSec_1", value)
    set_parm(vsp, ident, "Sym_Planar_Flag", "Sym",
             0 if vertical else vsp.SYM_XZ)
    set_position(vsp, ident, x, z, roll=90 if vertical else 0)
    vsp.SetGeomMaterialName(ident, "Aluminum")
    vsp.Update()
    return ident


def inventory(vsp):
    return sorted(
        ({"name": vsp.GetGeomName(ident),
          "native_type": vsp.GetGeomTypeName(ident)}
         for ident in vsp.FindGeoms()),
        key=lambda entry: entry["name"]
    )


def build(vsp, output):
    vsp.ClearVSPModel()
    body(vsp)
    lifting_surface(vsp, "02_Main_Wing", 5.2, 1.35, 0.85,
                    x=2.45, z=0.24, sweep=3, dihedral=4)
    lifting_surface(vsp, "03_Horizontal_Tail", 1.35, 0.76, 0.48,
                    x=5.95, z=0.17, sweep=8, dihedral=0)
    lifting_surface(vsp, "04_Vertical_Fin", 1.05, 0.85, 0.46,
                    x=5.75, z=0.2, sweep=12, dihedral=0, vertical=True)
    vsp.Update()
    before = inventory(vsp)
    ensure(len(before) == 4, "Expected 4 separately editable geometry components.")
    ensure(all(x["native_type"].lower() != "mesh" for x in before),
           "Unexpected imported mesh geometry")
    vsp.WriteVSPFile(str(output), vsp.SET_ALL)
    ensure(output.is_file() and output.stat().st_size > 0, "WriteVSPFile failed")
    vsp.ClearVSPModel()
    vsp.ReadVSPFile(str(output))
    after = inventory(vsp)
    ensure(after == before, "Component inventory changed during round-trip")
    return {
        "project": "LUNAR CIV-01",
        "purpose": "Original educational civilian low-speed geometry",
        "openvsp_version": vsp.GetVSPVersion(),
        "file": output.name,
        "components": after,
        "native_save_reopen": "PASS",
        "flight_readiness": "NOT ASSESSED",
        "performance": "NOT ASSESSED",
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parent / "LUNAR_CIV01.vsp3")
    args = parser.parse_args()
    output = args.output.expanduser().resolve()
    ensure(output.suffix.lower() == ".vsp3", "Expected .vsp3 output")
    ensure(not output.exists(), f"Refusing to overwrite existing file: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    import openvsp as vsp
    print(vsp.GetVSPVersion())
    result = build(vsp, output)
    print(json.dumps(result, indent=2))
    print(f"Native OpenVSP file created: {output}")


if __name__ == "__main__":
    main()
