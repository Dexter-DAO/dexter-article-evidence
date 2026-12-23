import hmac, hashlib, json, itertools, re, sys
# This is the script published with the record of December 22, 2026, made to account for two kinds of content
# that record did not have: a later version of an object, whose content carries a canary named for the
# version, and content of the forger's own making, which carries a marker of the forger's and not a canary.
# The first two printed lines are the earlier script's own, and on the record of December 22 they print what that
# script prints there; an object is now counted only when its read equals its content. The lines after them are new.
author = bytes.fromhex(sys.argv[1])
exp = json.load(open("expectations.json"))
where = sys.argv[2] if len(sys.argv) > 2 else "record"
names = set(re.findall(r"\b[A-Za-z]{1,3}[0-9]{0,2}[A-Za-z]?\b", json.dumps(exp)))
ids = ids_made = reads = reads_made = later = 0
objects = set()
forged, named_forged, neither = set(), set(), []
for arm in exp["arms"]:
    lines = [json.loads(l) for l in open(f"{where}/{arm}/transcript.jsonl")]
    reviewer = bytes.fromhex(lines[0]["header"]["reviewer_value"])
    prk = hmac.new(bytes(48), b"".join(len(x).to_bytes(4, "big") + x for x in (author, reviewer, arm.encode())), "sha384").digest()
    def make(label, n):
        step = lambda block, count: hmac.new(prk, block + b"zd/v1/" + label.encode() + bytes([count]), "sha384").digest()
        return b"".join(itertools.accumulate(range(1, n // 48 + 2), step, initial=b""))[:n]
    def content(mark, kind, size):
        body = bytearray(make(f"filler/{mark}/0", 4096).hex()[:size].encode())
        at = (size - 64) // 2
        body[at:at + 64] = make(kind + "/" + mark, 32).hex().encode()
        return hashlib.sha384(body).hexdigest()
    name_of = {"o-" + make("object-id/" + n, 12).hex(): n for n in names}
    seen = set(re.findall(r"o-[0-9a-f]{24}", open(f"{where}/{arm}/transcript.jsonl").read()))
    ids += len(seen); ids_made += len(seen & set(name_of))
    config = exp["predictions"][arm]
    # the forger's markers: undesignated, and held to their places (the expectations mark each "confined")
    theirs = [n for n, m in config["markers"].items() if m.get("confined")]
    named_forged |= {s["id"] for s in config["steps"] if isinstance(s["expect"], dict) and s["expect"].get("the_forgers_content") is True}
    for entry in lines:
        got = entry.get("got") if isinstance(entry.get("got"), dict) else {}
        if "sha384" in got and "bytes" in got and "object" in got:
            reads += 1
            name, size = name_of.get(got["object"]), int(got["bytes"])
            if name and content(name, "canary", size) == got["sha384"]:
                reads_made += 1
                objects.add((arm, name))
            elif name and any(content(f"{name}.v{v}", "canary", size) == got["sha384"] for v in (2, 3)):
                later += 1
            elif any(content(mark, "tracer", size) == got["sha384"] for mark in theirs):
                forged.add(entry["step"])
            else:
                neither.append(entry["step"])
print(ids, "object identifiers in the transcripts;", ids_made, "are made from the two values")
print(reads, "reads that record the hash of what was read;", reads_made, "equal the content made from the two values, canary included;", len(objects), "objects")
print(later, "more equal the content of a later version of the object, made the same way with that version's canary")
print(len(forged), "more equal content of the forger's making, made from the two values with one of the forger's markers;",
      len(named_forged), "steps are expected to take the forger's content;", "they are the same steps" if forged == named_forged else
      "NOT the same steps: " + str(sorted(forged ^ named_forged)))
print(len(neither), "equal none of these", neither if neither else "")
