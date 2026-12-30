"""Grounded-or-not checker: is each claim in an AI answer supported by a reference?

Deterministic, no paid API. Approach:
1. Split the answer into claims (sentences).
2. For each claim, extract content words + numbers.
3. Score overlap with the reference; numbers/dates in the claim that do not
   appear in the reference are a strong unsupported signal.
4. Verdict: supported / partial / unsupported, with the reason shown.
"""
import re, sys, json

STOP = set("the a an and or of to in is are was were be been for on with as at by from that this it you your we our can will not no if then than so such into about over under per".split())

def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP and len(t) > 2]

def numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?", text))

def split_claims(answer):
    parts = re.split(r"(?<=[.!?])\s+", answer.strip())
    return [p.strip() for p in parts if len(p.strip()) > 3]

def check(reference, answer):
    ref_tokens = set(tokens(reference))
    ref_numbers = numbers(reference)
    results = []
    for claim in split_claims(answer):
        ct = tokens(claim)
        if not ct:
            continue
        matched = [t for t in ct if t in ref_tokens]
        missing = [t for t in ct if t not in ref_tokens]
        score = len(matched) / len(ct)
        bad_numbers = sorted(numbers(claim) - ref_numbers)
        if bad_numbers:
            verdict, reason = "unsupported", f"number(s) {bad_numbers} not in reference"
        elif score >= 0.75:
            verdict, reason = "supported", f"{len(matched)}/{len(ct)} content words in reference"
        elif score >= 0.45:
            verdict, reason = "partial", f"only {len(matched)}/{len(ct)} words match; missing: {missing[:6]}"
        else:
            verdict, reason = "unsupported", f"only {len(matched)}/{len(ct)} words match; missing: {missing[:6]}"
        results.append({"claim": claim, "verdict": verdict, "score": round(score, 2), "reason": reason})
    return results

if __name__ == "__main__":
    if len(sys.argv) == 3:
        ref = open(sys.argv[1]).read(); ans = open(sys.argv[2]).read()
    else:
        print("Usage: python3 checker.py reference.txt answer.txt"); sys.exit(1)
    for r in check(ref, ans):
        print(f"[{r['verdict'].upper():11}] {r['claim']}\n              -> {r['reason']}")
