import hmac, hashlib, json, itertools, re, sys
author = bytes.fromhex(sys.argv[1])
exp = json.load(open("expectations.json"))
names = set(re.findall(r"\b[A-Za-z]{1,3}[0-9]{0,2}[A-Za-z]?\b", json.dumps(exp)))
ids = ids_made = reads = reads_made = 0
objects = set()
for arm in exp["arms"]:
    lines = [json.loads(l) for l in open(f"record/{arm}/transcript.jsonl")]
    reviewer = bytes.fromhex(lines[0]["header"]["reviewer_value"])
    prk = hmac.new(bytes(48), b"".join(len(x).to_bytes(4, "big") + x for x in (author, reviewer, arm.encode())), "sha384").digest()
    def make(label, n):
        step = lambda block, count: hmac.new(prk, block + b"zd/v1/" + label.encode() + bytes([count]), "sha384").digest()
        return b"".join(itertools.accumulate(range(1, n // 48 + 2), step, initial=b""))[:n]
    name_of = {"o-" + make("object-id/" + n, 12).hex(): n for n in names}
    seen = set(re.findall(r"o-[0-9a-f]{24}", open(f"record/{arm}/transcript.jsonl").read()))
    ids += len(seen); ids_made += len(seen & set(name_of))
    for entry in lines:
        got = entry.get("got") if isinstance(entry.get("got"), dict) else {}
        if "sha384" in got and "bytes" in got and "object" in got:
            reads += 1
            name, size = name_of.get(got["object"]), int(got["bytes"])
            if name:
                body = bytearray(make(f"filler/{name}/0", 4096).hex()[:size].encode())
                at = (size - 64) // 2
                body[at:at + 64] = make("canary/" + name, 32).hex().encode()
                reads_made += hashlib.sha384(body).hexdigest() == got["sha384"]
                objects.add((arm, name))
print(ids, "object identifiers in the transcripts;", ids_made, "are made from the two values")
print(reads, "reads that record the hash of what was read;", reads_made, "equal the content made from the two values, canary included;", len(objects), "objects")
