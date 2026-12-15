#!/usr/bin/env python3
"""Offline, read-only contract validation. No Azure calls."""
import json,sys
from pathlib import Path

def validate(data):
    errors=[]
    meta=data.get('handoff_metadata',{})
    for key,value in [('source_agent','MonitoringMaturity'),('target_agent','mon_remediation'),('payload_version','1.0')]:
        if meta.get(key)!=value: errors.append(f'{key} must be {value}')
    for key in ('workload_context','assessment_summary','remediation_items','observability_coverage','artifact_manifest'):
        if key not in data: errors.append(f'missing {key}')
    items=data.get('remediation_items',[])
    if not isinstance(items,list): return errors+['remediation_items must be list']
    if data.get('assessment_summary',{}).get('total_gaps')!=len(items): errors.append('total_gaps mismatch')
    ids=[]
    for i,item in enumerate(items):
        for key in ('item_id','pillar','category','issue','severity','priority','affected_resources','evidence','recommended_action','validation_steps','rollback_considerations','approval_required'):
            if key not in item: errors.append(f'item {i}: missing {key}')
        ids.append(item.get('item_id'))
        if not item.get('affected_resources'): errors.append(f'item {i}: missing affected resource')
        if not item.get('evidence',{}).get('data_source'): errors.append(f'item {i}: missing evidence source')
    if len(ids)!=len(set(ids)): errors.append('duplicate item IDs')
    return errors

if __name__=='__main__':
    if len(sys.argv)!=2: sys.exit('Usage: validate_handoff.py FILE.json')
    errors=validate(json.loads(Path(sys.argv[1]).read_text()))
    print('VALID' if not errors else '\n'.join(errors))
    sys.exit(bool(errors))
