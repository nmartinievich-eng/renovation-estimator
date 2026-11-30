from pathlib import Path
import math
import re
import subprocess
import tempfile

html = Path("pro.html").read_text(encoding="utf-8")
scripts = re.findall(r"<script>([\\s\\S]*?)</script>", html, flags=re.IGNORECASE)
if len(scripts) != 1:
    raise SystemExit(f"Expected one inline script, found {len(scripts)}")

with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as f:
    f.write(scripts[0])
    js_path = f.name

try:
    result = subprocess.run(["node", "--check", js_path], capture_output=True, text=True)
    if result.returncode:
        print(result.stdout)
        print(result.stderr)
        raise SystemExit("JavaScript syntax check failed")
finally:
    Path(js_path).unlink(missing_ok=True)

# Independent arithmetic acceptance check from PRE_RELEASE_TESTS.md
area = 4 * 5
material_qty = area * (1 + 10 / 100)
materials = material_qty * 18
labor = area * 0.8 * 25
direct = materials + labor + 40
contingency = direct * 5 / 100
cost = direct + contingency
net = cost / (1 - 20 / 100)
profit = net - cost
tax = net * 22 / 100
total = net + tax
expected = [20, 22, 396, 400, 836, 41.8, 877.8, 1097.25, 219.45, 241.395, 1338.645]
actual = [area, material_qty, materials, labor, direct, contingency, cost, net, profit, tax, total]
for name, got, want in zip(
    ["area", "material quantity", "materials", "labour", "direct costs",
     "contingency", "cost", "net selling price", "gross profit", "tax", "total"],
    actual, expected
):
    if not math.isclose(got, want, rel_tol=0, abs_tol=1e-8):
        raise SystemExit(f"{name}: got {got}, expected {want}")

print("PASS: inline JavaScript syntax")
print("PASS: independent reference calculation")
print("NOTE: this does not replace browser interaction, CSV, print or cross-browser tests.")
