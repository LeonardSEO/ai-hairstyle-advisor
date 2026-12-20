#!/usr/bin/env python3
"""Portable structural checks; complements, does not replace, `claude plugin validate`."""
from pathlib import Path
import json, re

root=Path(__file__).resolve().parent.parent
mp=json.loads((root/'.claude-plugin'/'marketplace.json').read_text())
assert isinstance(mp['owner']['name'],str) and mp['plugins'] and mp['name']=='hairstyle-tools'
for ent in mp['plugins']:
    p=(root/ent['source']).resolve()
    assert p.is_relative_to(root.resolve()) and p.is_dir()
    manifest=json.loads((p/'.claude-plugin'/'plugin.json').read_text())
    assert ent['name']==manifest['name'] and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',manifest['name'])
    assert (p/manifest['icon']).is_file()
    assert (p/'skills'/'hairstyle-advisor'/'SKILL.md').is_file()
    assert 'LicenseRef-MITNC-1.0'==manifest['license'] and all(manifest.get(k,'').startswith('https://') for k in ('documentationUrl','supportUrl','privacyPolicyUrl','termsOfServiceUrl'))
    txt=(p/'skills'/'hairstyle-advisor'/'SKILL.md').read_text()
    for match in re.finditer(r'\]\((\.\./\.\./[^)]+)\)',txt):
        assert (p/'skills'/'hairstyle-advisor'/match.group(1)).resolve().is_file(), match.group(1)
    assert len(json.loads((p/'data'/'styles.json').read_text())['styles'])>=30
print('Plugin + marketplace structural checks passed. Run claude plugin validate for official CLI validation.')
