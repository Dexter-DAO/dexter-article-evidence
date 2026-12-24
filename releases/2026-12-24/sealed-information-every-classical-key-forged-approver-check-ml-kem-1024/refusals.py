import json, sys
# How many steps are expected to be refused, counted two ways, from the expectations file alone.
# tables.md, which the job makes, has a column "Of them refusals". Its rule is narrow: a step counts only if
# its expectation gives landed, released, read or written as false. A step expected refused in another form
# is not in that column: a refusal a device makes itself is written as the member `refused` with its name
# (or `device_refusal`), and a second approval not given as `approved` false or 0; and a refusal by a server
# (the gatekeeper, or a control's service) is left out too where its expectation gives the outcome under
# another word than those four, such as `answered`, `issued`, `rewrapped` or `served` false. This script
# prints, for each configuration, the count by the tables' rule and the count of every step whose expectation
# names a refusal in any of those forms, so that the column is not read as the number of refusals; and, of
# the steps the column leaves out, how many are a device's own refusals and how many a server's, so that
# what is left out is not read as "the devices' refusals".
exp = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "expectations.json"))
def by_the_tables(e):
    return isinstance(e, dict) and False in (e.get("landed"), e.get("released"), e.get("read"), e.get("written"))
def in_any_form(e):
    return isinstance(e, dict) and (by_the_tables(e) or bool(e.get("refused")) or bool(e.get("refusal"))
                                    or bool(e.get("device_refusal")) or e.get("approved") in (False, 0))
def a_devices_own(e):
    """Of a step the column leaves out: the device made the refusal itself. It says so in the expectation
    (`refused`, `device_refusal`, an approval not given), or the name is one only a device gives. Where the
    expectation says that the refusal's name is the answerer's word, the gatekeeper refused and not the device
    (this line is new since December 23, 2026: an approver's device now asks the gatekeeper, which can refuse)."""
    if e.get("named_by") == "the answerer":
        return False
    return bool(e.get("refused")) or bool(e.get("device_refusal")) or e.get("approved") in (False, 0) \
        or e.get("refusal") in ("NoAnswer", "BadAnswer")
narrow = wide = own = servers = 0
of_a_server = []
for arm in exp["arms"]:
    steps = exp["predictions"][arm]["steps"]
    a, b = sum(by_the_tables(s["expect"]) for s in steps), sum(in_any_form(s["expect"]) for s in steps)
    narrow += a; wide += b
    for s in steps:
        if in_any_form(s["expect"]) and not by_the_tables(s["expect"]):
            if a_devices_own(s["expect"]):
                own += 1
            else:
                servers += 1
                of_a_server.append(s["id"])
    if a != b:
        print(f"{arm}: {a} by the rule of tables.md; {b} steps expected refused in any form")
print(f"all {len(exp['arms'])} configurations: {narrow} by the rule of tables.md; {wide} steps expected refused in any form")
print(f"of the {wide - narrow} the column leaves out: {own} are refusals a device made itself; {servers} are a server's "
      f"(the gatekeeper's, or a control's service's): {' '.join(of_a_server)}")
