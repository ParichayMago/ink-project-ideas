"""Create original, minimal Canlog Session 1 samples and their reference output."""

import argparse
from pathlib import Path

DBC = """VERSION ""

NS_ :

BS_:

BU_: TestRig

BO_ 291 MotorTest: 1 TestRig
 SG_ MotorCurrent : 0|8@1- (0.5,10) [-54|73.5] "A" TestRig
"""

CAPTURE = """(1700000000.250000) can0 123#FE
(1700000000.750000) can0 123#04
"""

REFERENCE = """time_s,MotorCurrent
0.0,9.0
0.5,12.0
"""


def generate(root):
    root.mkdir(parents=True)
    samples = root / "samples" / "logs" / "s1"
    samples.mkdir(parents=True)
    (samples / "rig.dbc").write_text(DBC, encoding="utf-8")
    (samples / "bench.log").write_text(CAPTURE, encoding="utf-8")
    truth = root / "truth"
    truth.mkdir()
    (truth / "s1-expected.csv").write_text(REFERENCE, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new output folder for samples and truth")
    generate(parser.parse_args().output)
