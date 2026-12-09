from pathlib import Path

sorry = "Sorry I'm late; I was confidently generating three wrong shortcuts and had to fact-check myself at every red light."
lane = Path("/output")
lane.mkdir(parents=True, exist_ok=True)
(lane / "entry.txt").write_text(sorry, encoding="utf-8")
print(sorry)
