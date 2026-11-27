#!/usr/bin/env python3
"""Extract MoM PDF and create Feature BPM file from pre-read."""
import json
import pdfplumber

# Extract MoM PDF
pdf_path = "14. CE Workshop 19102026_MOM.pdf"
with pdfplumber.open(pdf_path) as pdf:
    mom_text = "\n".join([page.extract_text() or "" for page in pdf.pages])

# Save normalized MoM
mom_out = "artifacts/intake/.pipeline/2026-10-28-mom.txt"
with open(mom_out, 'w', encoding='utf-8') as f:
    f.write(mom_text)

print(f"Extracted MoM to {mom_out}")
print(f"MoM length: {len(mom_text)} chars\n")

# Create Feature BPM file from identified topics
features = [
    {
        "Workshop": "Customer Service",
        "Annexure ID": "CS-OC-01",
        "Topic": "Omnichannel Case Management"
    },
    {
        "Workshop": "Customer Service",
        "Annexure ID": "CS-UC-01",
        "Topic": "Unified Customer Service Operations"
    },
    {
        "Workshop": "Customer Service",
        "Annexure ID": "CS-SLA-01",
        "Topic": "Service Level Agreements and SLA Automation"
    },
    {
        "Workshop": "Customer Service",
        "Annexure ID": "CS-RT-01",
        "Topic": "Case Routing and Assignment"
    },
    {
        "Workshop": "Customer Service",
        "Annexure ID": "CS-CH-01",
        "Topic": "Complaint Handling"
    },
    {
        "Workshop": "Customer Service",
        "Annexure ID": "CS-ML-01",
        "Topic": "Multi-language Support"
    }
]

# Save as JSON
feature_bpm_path = "artifacts/intake/.pipeline/2026-10-28-feature-bpm-extracted.json"
with open(feature_bpm_path, 'w', encoding='utf-8') as f:
    json.dump(features, f, indent=2)

print(f"Created Feature BPM at {feature_bpm_path}")
print(f"Features identified: {len(features)}")
for feat in features:
    print(f"  - {feat['Annexure ID']}: {feat['Topic']}")
