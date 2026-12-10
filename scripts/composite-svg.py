import sys
import xml.etree.ElementTree as ET

ET.register_namespace("","http://www.w3.org/2000/svg")
# Keep the conventional prefixes: some SVG renderers (GTK 4's) do not resolve
# auto-generated ns0/ns3 prefixes for xlink:href, leaving gradients unresolved
ET.register_namespace("xlink","http://www.w3.org/1999/xlink")
ET.register_namespace("inkscape","http://www.inkscape.org/namespaces/inkscape")
ET.register_namespace("sodipodi","http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd")
ET.register_namespace("dc","http://purl.org/dc/elements/1.1/")
ET.register_namespace("cc","http://creativecommons.org/ns#")
ET.register_namespace("rdf","http://www.w3.org/1999/02/22-rdf-syntax-ns#")

svg = "{http://www.w3.org/2000/svg}"
fTop = sys.argv[1]     # Type file
fBottom = sys.argv[2]     # Base file
fTarget = sys.argv[3]   # Target file

# All svg elements and definitions are copied from file 1 to file 2
# File 1's contents will appear on top of File 2's contents, so File 2 should only be the base shape
# It is assumed that both files have the same dimensions, and that elements are aligned properly

tTree = ET.parse(fTop)
tRoot = tTree.getroot()
defs = tRoot.find(f"{svg}defs")

# Find all elements in the svg namespace, then if they aren't defs or metadata, copy them
svgElements = tRoot.findall(f"{svg}*")
unwantedTags = [f"{svg}metadata", f"{svg}defs"]
shapes = []
for element in svgElements:
    if element.tag not in unwantedTags:
        shapes.append(element)

# Now we take all of those defs and shapes, then add them to the tree of our base file
bTree = ET.parse(fBottom)
bRoot = bTree.getroot()
bDefs = bRoot.find(f"{svg}defs")

#for element in defs.iter():
#    bDefs.append(element)
tmp = defs.iter()
bDefs.extend(tmp)
bRoot.extend(shapes)

# Write out the tree to the target filename
bTree.write(fTarget, encoding="utf-8", xml_declaration=True, method="xml")
