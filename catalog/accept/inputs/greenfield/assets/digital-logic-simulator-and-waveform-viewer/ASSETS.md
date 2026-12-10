# digital-logic-simulator-and-waveform-viewer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Enumerate every pair of two-bit inputs against integer addition. |
| 2 | Place two instances of a one-bit adder and check carry propagation. |
| 3 | Connect two registers in series. |
| 4 | Drive reset and a known number of clock pulses from a saved sequence. |
| 5 | Reset on a known edge, compare against an expected trace, and export/reopen the waveform. |
| 6 | Drive a gate with a known delay. |
| 7 | Enable one tri-state driver. |
| 8 | Write two different addresses. |
| 9 | Run unrelated periodic clocks. |
| 10 | Assert that grants are mutually exclusive. |
