import os

# Recipe text, 791 characters (limit 1000); grams sum to a 30g batch.
LINE = (
    "Black Opium-inspired kitchen perfume, 30g batch: 24.0g perfumer's alcohol, "
    "1.2g coffee absolute (or strong coffee tincture), 1.5g vanilla oleoresin, "
    "0.8g jasmine absolute, 0.6g orange blossom absolute, 0.4g pear accord, "
    "0.2g pink pepper oil, 0.8g patchouli oil, 0.5g cedarwood oil. "
    "Steps: weigh into a clean glass bottle, add base notes first (patchouli, cedar, vanilla), "
    "then florals and pear, then coffee and pink pepper, top with alcohol, cap and shake gently. "
    "Macerate 14 days in a dark cupboard, shaking daily; rest 3 more days, then filter through a coffee filter if cloudy. "
    "Safety: patch-test one drop on the inner elbow for 24h before wearing; keep away from eyes, broken skin, "
    "children and flames; stop use if irritation occurs; not for ingestion. Inspired by the public notes only."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE), "characters")
