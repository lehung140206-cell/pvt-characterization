# Cross-study engineering findings

The cell experiment demonstrates the effects of library selection on individual gate arcs. The sequential experiment demonstrates how these effects accumulate along paths and interact with clock-to-Q, setup and hold checks. The sequential study uses HVT exclusively.

| Observation | Evidence and interpretation |
| --- | --- |
| Faster cells can improve setup and reduce hold margin | At fast nominal 1.2 V, setup arrival improves from 0.253 to 0.177 ns and hold arrival drops from 0.106 to 0.076 ns. The corresponding margins move in opposite directions. |
| LVT trades leakage for delay | The fast LVT inverter has 25% shorter rise and fall delays, with roughly 14.35× baseline leakage. Across the four cells, the LVT-to-HVT leakage ratio is roughly 8.76× to 14.35×. |
| Higher supply strengthens switching at a power cost | The fast higher-voltage HVT multiplexer has a 27.5% lower worst arc delay and roughly 49.5% higher estimated total power. |
| Path order depends on library response | A hold path swap at slow lower voltage separates two candidate paths by 8 ps. Different arc and sequential-check responses are a plausible explanation. |
| Fixed mapping makes slack comparisons interpretable | The sequential analysis varies only the library input. The selected libraries can still change several physical operating variables at once. |

Potential setup fixes include targeted upsizing or LVT substitution, restructuring the deep path, adding a pipeline stage, or relaxing the clock period. Upsizing can increase loading upstream and faster data paths can consume hold margin. Buffers can help isolate capacitive loads or add delay to short paths for hold. Pipelining changes latency. These are potential changes that would require rechecking both timing senses at all corners. The repository reports the original analysis and analytical clock-period estimate.

[Computed changes and rankings](derived-results.md)
