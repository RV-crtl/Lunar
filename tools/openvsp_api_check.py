"""OpenVSP 3.57.1 installation smoke test using a default POD primitive.

This is a software-only exercise, not an airframe design or flight model.
Run in a new Python process using the matching OpenVSP Python environment.

API references:
https://openvsp.org/pyapi_docs/3.57.0/groups/Geom.html
https://openvsp.org/pyapi_docs/3.57.0/groups/FileIO.html
"""
from argparse import ArgumentParser
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=Path("openvsp_api_check.vsp3"),
        help="New VSP3 file to create; existing files are never overwritten.",
    )
    args = parser.parse_args()
    output = args.output.expanduser().resolve()
    if output.suffix.lower() != ".vsp3":
        parser.error("--output must have a .vsp3 extension")
    if output.exists():
        parser.error(f"Output already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)

    import openvsp as vsp

    print(f"OpenVSP API: {vsp.GetVSPVersion()}")
    require(vsp.Max(2.0, 3.0) == 3.0, "Native API math failed")
    vsp.ClearVSPModel()
    require(len(vsp.FindGeoms()) == 0, "Model was not cleared")

    name = "API_Test_Primitive"
    geom = vsp.AddGeom("POD", "")
    require(bool(geom), "AddGeom did not return a geometry ID")
    vsp.SetGeomName(geom, name)
    vsp.Update()
    require(len(vsp.FindGeoms()) == 1, "Expected one geometry")
    require(vsp.GetGeomName(geom) == name, "Geometry name not set")
    print("PASS: Default geometry created")

    vsp.WriteVSPFile(str(output), vsp.SET_ALL)
    require(output.is_file() and output.stat().st_size > 0,
            "VSP3 file was not created")
    print(f"PASS: VSP3 saved ({output.stat().st_size} bytes)")

    vsp.ClearVSPModel()
    require(len(vsp.FindGeoms()) == 0, "Model was not cleared")
    vsp.ReadVSPFile(str(output))
    geoms = vsp.FindGeoms()
    require(len(geoms) == 1, "File did not restore one geometry")
    require(vsp.GetGeomName(geoms[0]) == name, "Geometry name changed")
    require(vsp.GetGeomTypeName(geoms[0]).lower() == "pod",
            "Restored geometry type was not POD")
    print("PASS: VSP3 reopened; geometry name and type verified")
    print(f"Open in the OpenVSP GUI: {output}")
    print("PASS: API round-trip complete")


if __name__ == "__main__":
    main()
