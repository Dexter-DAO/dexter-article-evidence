import json, sys
pred = json.load(open("expectations.json"))["predictions"]
where = sys.argv[1] if len(sys.argv) > 1 else "record"
total = same = 0
wrong = []
for name, config in sorted(pred.items()):
    got = {}
    lines = [json.loads(line) for line in open(f"{where}/{name}/transcript.jsonl")]
    head = lines[0].get("header") if lines else None
    if not (isinstance(head, dict) and head.get("arm") == name and "author_value_sha384" in head and "reviewer_value" in head):
        wrong.append(f"{name}: no first line naming this configuration and the two values")
    expected = {step["id"] for step in config["steps"]}
    for entry in lines:
        if "step" in entry:
            if entry["step"] not in expected:
                wrong.append(f"{entry['step']}: a step the expectations do not name")
            if entry["step"] in got:
                wrong.append(f"{entry['step']}: recorded twice")
            got[entry["step"]] = entry
    for step in config["steps"]:
        total += 1
        g, want = got.get(step["id"]), step["expect"]
        ok = g is not None and g["what"] == step["what"] and all(g["got"].get(k) == v for k, v in want.items())
        refused = any(want.get(k) for k in ("refusal", "refused", "device_refusal")) or False in (want.get("landed"), want.get("released"), want.get("read"), want.get("written"))
        # The line below is the one line that differs from the script published with the record of
        # December 22, 2026. Its rule there: a step expected refused fails if any member of its result
        # whose name contains "opened" is true and the expectation does not name it. The results of this
        # run carry a member the December 22 results did not have, nothing_opened, which is true exactly
        # when nothing was opened. Read by the old line, a refusal that opened nothing counted as one
        # that opened something. So nothing_opened is left out of this rule. Where an expectation names
        # it, the comparison two lines up holds it to the value named, as it holds every other member.
        if ok and refused and any("opened" in k and k != "nothing_opened" and v and k not in want for k, v in g["got"].items()):
            ok = False
        same += ok
        if not ok:
            wrong.append(f"{step['id']}: differs")
for w in wrong:
    print("WRONG", w)
print(total, "steps expected;", same, "came out as expected;", len(wrong), "things wrong")
