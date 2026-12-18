# Liberty, SDF and sequential constraints

Liberty models input capacitance, timing sense and timing arcs, pin-specific switching behavior, power, and sequential checks. Combinational rise and fall tables commonly use input slew and output load as coordinates. The analyzed input arc determines which table is used. A heavily loaded output can propagate more slowly and present a different slew to the next stage. Setup and hold constraints can vary with relative data and clock slew.

Genus maps Boolean functions to cells and exports configured instance delays in SDF. In `(IOPATH A Y (::0.007) (::0.011))`, the two groups describe output rise and fall. The populated fields are the third entries of their min:typ:max triplets. With the documented ns timescale they correspond to 7 and 11 ps. Tempus computes arrival and required times using Liberty models and design constraints. A negative signed hold requirement is preserved relative to the capture reference edge.

![Arc interpretation](../assets/diagrams/liberty.svg)
