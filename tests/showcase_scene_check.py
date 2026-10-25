#!/usr/bin/env python3
"""Regression guard for the public showcase Three.js scene bootstrap."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
REQUIRED = {
    "scene group is attached": "const group=new THREE.Group();scene.add(group);",
    "nodes is explicitly declared": "const nodes=[];",
    "nodes are populated": "nodes.push(p)",
    "nodes are consumed": "nodes.forEach(p=>",
    "chat submit button has accessible name": 'aria-label="Send message to AICP"',
}
issues = [label for label, marker in REQUIRED.items() if marker not in HTML]
if "scene.add(group),nodes=[];" in HTML:
    issues.append("comma-expression regression: nodes is not declared")
if issues:
    print("SHOWCASE SCENE CHECK: FAIL")
    print("\n".join(f"- {issue}" for issue in issues))
    sys.exit(1)
print("SHOWCASE SCENE CHECK: PASS")
print(f"Verified {len(REQUIRED)} scene-initialization invariants.")
