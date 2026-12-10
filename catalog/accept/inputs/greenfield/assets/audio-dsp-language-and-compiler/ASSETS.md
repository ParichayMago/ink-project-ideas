# audio-dsp-language-and-compiler fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Evaluate a known sinusoid and a one-sample delay. |
| 2 | Instantiate two copies with independent state and feed an impulse to one. |
| 3 | Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. |
| 4 | Schedule a note and gain event inside the same audio block. |
| 5 | Hot-reload a compatible change while recording output. |
| 6 | Pass a tone through an identity spectral patch. |
| 7 | Trigger three distinct notes. |
| 8 | Feed a known bad parameter. |
| 9 | Load a minimal patch in a test host. |
| 10 | Package a patch with a module dependency. |
