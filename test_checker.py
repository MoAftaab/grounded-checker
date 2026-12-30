from checker import check
REF = open("examples/reference.txt").read()
def verdicts(f): return [r["verdict"] for r in check(REF, open(f).read())]
def test_supported(): assert all(v == "supported" for v in verdicts("examples/supported.txt"))
def test_unsupported(): assert all(v == "unsupported" for v in verdicts("examples/unsupported.txt"))
def test_partial(): assert "partial" in verdicts("examples/partial.txt") or "unsupported" in verdicts("examples/partial.txt")
if __name__ == "__main__":
    test_supported(); test_unsupported(); test_partial(); print("All tests passed.")
