"""cut list parsed from scenes.py without importing Blender"""
import re
_s=open('scenes.py').read();CUTS=[(float(a),n,k) for a,n,k in re.findall(r"\(([\d.]+),(\w+),'(\w+)'\)",_s[_s.index('CUTS='):])];END=float(re.search(r"^END=([\d.]+)",_s,re.M)[1])
