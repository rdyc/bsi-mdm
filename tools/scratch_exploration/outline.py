import sys, collections
import xml.etree.ElementTree as ET
path = sys.argv[1]
depth_max = int(sys.argv[2])
counts = collections.Counter()
stack = []
for ev, el in ET.iterparse(path, events=("start","end")):
    if ev == "start":
        stack.append(el.tag)
        if len(stack) <= depth_max:
            counts[tuple(t.split('}')[-1] for t in stack)] += 1
    else:
        stack.pop()
        if len(stack) >= depth_max: el.clear()
for k,v in sorted(counts.items()):
    print(v, "/".join(k))
