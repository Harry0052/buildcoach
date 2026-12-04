# Architecture

```mermaid
flowchart LR
    A[Bounded JPEG or PNG] --> B[Normalize and detect ArUco corners]
    B --> C[Image plane and base-tag frame]
    C --> D[Visible evidence rules and abstention]
    D --> E[JSON/text reports]
    E --> F[Loopback upload result or public gallery]
```

Image corners are pixel coordinates in the normalized frame. The physical
kit's rules express relative orientation and location against the detected
base marker, not an ungrounded 3D reconstruction. The public gallery only
displays prebuilt reports. The independent calibration photograph calls
the same marker detection function but is not passed to the kit rules.
The first-screen counts are the `headline` object from that scan: decoded ids,
rejected quads, and mean side length compared with the kit's 48 px floor.
