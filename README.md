# LUNAR

A learning journal for civilian model-aircraft design software and simulation fundamentals.

## Historical milestone — OpenVSP orientation

The first exercise is deliberately independent of any proposed custom aircraft. Open a conventional training-aircraft example supplied with an authorised OpenVSP tutorial, practise navigating the interface, identify geometry components, and save a separate local practice copy. This is a geometry learning exercise only; it is not an aircraft design, engineering release, or flightworthiness assessment.

- [x] Launch OpenVSP and record the installed version.
- [x] Locate the 3D view and Geometry Browser.
- [ ] Open a conventional trainer tutorial/example model.
- [ ] Inspect the model using top, side and isometric views.
- [ ] Select a component and inspect its geometry tabs.
- [ ] Save a separate local practice copy and capture a screenshot.
- [ ] Record the learning observations.

## Official learning references

- [OpenVSP — getting started](https://openvsp.org/start.shtml)
- [NASA OpenVSP interface](https://www.nasa.gov/reference/openvsp-interface/)
- [OpenVSP mouse and keyboard controls](https://openvsp.org/help_docs/latest/MouseKeyboard.html)
- [NASA basic modelling introduction](https://www.nasa.gov/reference/openvsp-modeling-introduction/)

## Progress

| Milestone | State |
|---|---|
| Learning journal created | Complete |
| OpenVSP orientation | Basic interface confirmed; reference-model exercise pending |
| Python API installation and round-trip | Complete (Windows, 2026-12-29) |
| NASA X-59 static reference import | User confirmed successful (Windows) |
| Independent civilian simulator reference | Deferred; user elected to develop an independent native model |
| CIV-01 native conventional geometry | Generated and save/reopen validated with OpenVSP 3.57.1 |

No custom airframe design, flight dynamics, propulsion integration, or physical aircraft development is represented by this repository at present. Record only original work or authorised material; check the licence of third-party examples before redistributing them.

## R02 — Python API orientation

The user's installation transcript confirms that the Windows 64-bit Python 3.13.17 virtual environment successfully imported OpenVSP 3.57.1 and returned 3.0 from the API math check. The subsequent native geometry and file round-trip check passed on 2026-12-29. The generated VSP3 file was 65,664 bytes, reopened in Python with the expected geometry name and type, and was visually confirmed in the desktop GUI.

Run the independent [API smoke test](tools/openvsp_api_check.py) from the repository root in PowerShell:

```powershell
$python = "$HOME\openvsp-env\Scripts\python.exe"
& $python .\tools\openvsp_api_check.py --output .\openvsp_api_check.vsp3
```

It creates one stock POD primitive, writes a VSP3 file, clears the in-process model and reads it back, verifying the name and geometry type. Existing VSP3 files are not overwritten. If repeating the test, select a new output filename. Open the generated file in the desktop application to visually confirm the round-trip.

This checks the API and file compatibility, not aircraft geometry, aerodynamics, flight performance or manufacturing feasibility. The script passed Python syntax validation and the supplied local test transcript demonstrates successful execution. This verifies the software workflow on the tested installation only.

## Historical milestone — R04 civilian simulator reference

The NASA X-59 educational mesh opens successfully in OpenVSP. It remains a display-only reference. The next milestone is loading an independent, existing civilian aircraft model in FlightGear without changing its flight dynamics. See [R04 instructions](docs/R04_Civilian_Simulator.md).

## Current milestone — CIV-01 independent conventional geometry

The project now has an original low-speed, fixed-airframe civilian educational geometry baseline, independent of the NASA X-59 static reference and the fictional aircraft. The [generator](tools/build_lunar_civ01.py) was executed using the actual OpenVSP 3.57.1 API on Linux and verified by a native VSP3 save/reopen check. Four editable components (one Fuselage and three Wing geometries) were retained. A native VSP3 file and presentation preview were delivered privately; no propulsion, flight-control, deployment, performance or airworthiness modelling has been performed.
