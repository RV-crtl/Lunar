# R04 — Civilian simulator handoff

## Completed
- OpenVSP 3.57.1 and Python 3.13.17 API round-trip passed on Windows.
- The NASA X-59 educational exterior mesh was acquired from [NASA’s public STEM resource](https://www.nasa.gov/stem-content/x-59-3d-printing/), checked for file integrity, and packaged for static display. The user confirmed that its import worked.
- The X-59 asset is a visual reference only. It has not been converted into a flight-dynamics model. No geometry-derived aerodynamics, propulsion, aircraft separation, or flight-control design is included.

## Next milestone — an independent, existing civilian simulator aircraft

Use the published FlightGear civilian Concorde model, without modifying its geometry or flight dynamics. The FlightGear documentation identifies a Concorde model with a JSBSim FDM and labels its development status early production. It is not a verified representation of the NASA X-59, and the model's simulated behavior is not flight-test evidence.

On Windows:
1. Complete the official [FlightGear installation](https://www.flightgear.org/download/) if it is still pending.
2. Open the FlightGear Launcher from the desktop or Start menu.
3. Select Aircraft. Search **Concorde** and install/launch the available catalog entry if present. Use the launcher’s normal aircraft-install process rather than manually changing the simulator.
4. Select an ordinary civilian airport and click Fly. If the catalog does not have Concorde for the installed version, use the included Cessna 172P for a basic simulator availability check instead.
5. Confirm that the cockpit and external view load. No performance measurements or claims are required at this stage.

## Exit criterion
The user confirms FlightGear's version and that an existing civilian aircraft loads on their Windows system.

## References
- [FlightGear launcher](https://wiki.flightgear.org/Qt_launcher)
- [Official aircraft installation workflow](https://wiki.flightgear.org/Howto:Install_aircraft)
- [Concorde model documentation](https://wiki.flightgear.org/Concorde)
- [FlightGear download](https://www.flightgear.org/download/)

The static NASA mesh and the existing simulator aircraft remain independent reference assets. Nothing in this milestone constitutes a custom aircraft release or a validated, flyable X-59 simulation.
