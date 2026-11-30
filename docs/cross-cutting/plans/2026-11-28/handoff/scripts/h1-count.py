import glob, sys, xml.etree.ElementTree as ET
totals = dict(tests=0, failures=0, errors=0, skipped=0)
for path in glob.glob(sys.argv[1] + "/*.xml"):
    root = ET.parse(path).getroot()
    for key in totals: totals[key] += int(root.get(key, 0))
    if "RealGit" in path: print(root.get("name").split(".")[-1], "tests", root.get("tests"), "skipped", root.get("skipped"))
    for case in root.iter("testcase"):
        for child in case:
            if child.tag in ("failure", "error", "skipped"):
                print(child.tag, root.get("name").split(".")[-1], case.get("name"), (child.get("message") or "")[:300])
print(totals)
