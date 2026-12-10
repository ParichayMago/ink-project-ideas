# Canlog Session 1 fixture

Generate a two-frame synthetic recording, its DBC, and the separate reference CSV.

```sh
python3 examples/canlog/generate.py /tmp/canlog-s1
```

Copy the contents of `samples/` into the staged project. Keep `truth/` with the checker. The fixture is original and uses synthetic bench data. Both frames carry a signed 8-bit value with a scale of 0.5 and an offset of 10. The expected readings are 9 A at 0 s and 12 A at 0.5 s relative to the first frame.
