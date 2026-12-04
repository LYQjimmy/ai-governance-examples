"""Review synthetic local branch-policy data; never access Git or GitHub."""
import argparse
import json
from pathlib import Path
import re
import sys

def unique_object(pairs):
    result={}
    for key,value in pairs:
        if key in result: raise ValueError('Duplicate JSON key')
        result[key]=value
    return result

def read_json(path):
    with Path(path).open('rb') as stream:
        payload=stream.read(100001)
    if len(payload)>100000: raise ValueError('Input too large')
    return json.loads(payload.decode('utf-8'),object_pairs_hook=unique_object)

def valid_branch(name):
    # Deliberately conservative ASCII subset of literal Git branch names.
    if not isinstance(name,str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._/-]{0,99}',name):
        return False
    return (not name.endswith('.') and '..' not in name and
            all(p and not p.startswith('.') and not p.endswith('.lock') for p in name.split('/')))

def validate_policy(policy):
    if not isinstance(policy,dict) or set(policy)!={'mode','branches'} or policy['mode']!='review-only':
        raise ValueError('A review-only policy is required')
    roles=policy['branches']
    if not isinstance(roles,dict) or set(roles)!={'stable','integration','tool'}:
        raise ValueError('Expected stable, integration and tool roles')
    refs=list(roles.values())
    if not all(valid_branch(ref) for ref in refs): raise ValueError('Invalid branch')
    folded=[ref.casefold() for ref in refs]
    if len(set(folded))!=len(folded): raise ValueError('Duplicate branch roles')
    if any(b.startswith(a+'/') for a in folded for b in folded):
        raise ValueError('Conflicting branch prefix')
    return refs

def review(policy,snapshot):
    refs=validate_policy(policy)
    if (not isinstance(snapshot,dict) or set(snapshot)!={'branches','default_branch','synthetic'}
            or snapshot['synthetic'] is not True):
        raise ValueError('Only explicit synthetic snapshots are supported')
    branches=snapshot['branches']
    if (not isinstance(branches,list) or len(branches)>1000 or not all(valid_branch(r) for r in branches)
            or len(set(branches))!=len(branches) or not valid_branch(snapshot['default_branch'])
            or snapshot['default_branch'] not in branches):
        raise ValueError('Invalid snapshot branches')
    missing=sorted(set(refs)-set(branches))
    default_matches=snapshot['default_branch']==policy['branches']['stable']
    return {'mode':'review-only','remote_write':False,'human_review_required':True,
            'missing_branches':missing,'default_matches_stable':default_matches,
            'policy_matches_snapshot':not missing and default_matches}

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('policy',type=Path);parser.add_argument('snapshot',type=Path)
    args=parser.parse_args(argv)
    try:
        result=review(read_json(args.policy),read_json(args.snapshot))
        print(json.dumps(result,indent=2))
        return 0 if result['policy_matches_snapshot'] else 1
    except (ValueError,OSError,UnicodeError):
        print('ERROR: invalid local review input; no changes applied',file=sys.stderr)
        return 2

if __name__=='__main__': raise SystemExit(main())
