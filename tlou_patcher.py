#!/usr/bin/env python3
"""Unofficial TLOU Part I stability patcher by LonelyBob. Python 3.8+."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

MANIFEST = Path(__file__).with_name('patches.json')
ORDER = ('PCF', 'PSARC24', 'LUT8', 'DevMode')

def digest(data):
    return hashlib.sha256(data).hexdigest()

def output_name(keys, custom):
    suffix = '-'.join(keys) if custom else 'patched' + ('-DevMode' if 'DevMode' in keys else '')
    return 'tlou-i-l-' + suffix + '.exe'

def verify(data, spec):
    if len(data) != spec['size'] or digest(data) != spec['sha256']:
        raise ValueError('Unsupported or modified executable. Select a clean tlou-i-l.exe v1.1.5.0 (build 4169145).')

def apply(data, spec, keys):
    verify(data, spec)
    result = bytearray(data)
    for key in keys:
        for edit in spec['patches'][key]['edits']:
            offset = edit['offset']
            before, after = bytes.fromhex(edit['before']), bytes.fromhex(edit['after'])
            if len(before) != len(after) or offset < 0 or offset + len(before) > len(result) or result[offset:offset+len(before)] != before:
                raise ValueError('Original bytes mismatch: {} at 0x{:X}'.format(key, offset))
            result[offset:offset+len(after)] = after
    if digest(result) != spec['output_hashes'][','.join(keys)]:
        raise ValueError('Output verification failed. Nothing saved.')
    return result

def main():
    parser = argparse.ArgumentParser(description='TLOU Part I Community Stability Patcher — LonelyBob')
    parser.add_argument('executable', type=Path)
    parser.add_argument('--custom', action='store_true', help='Select individual patches instead of the recommended three.')
    for key in ORDER:
        parser.add_argument('--'+key.lower(), action='store_true', help='Enable '+key)
    parser.add_argument('--verify', action='store_true', help='Verify clean original only; do not write files.')
    args = parser.parse_args()
    if not args.custom and any(getattr(args,k.lower()) for k in ORDER[:3]):
        parser.error('Use --custom when selecting individual stability patches.')
    if args.verify and (args.custom or any(getattr(args,k.lower()) for k in ORDER)):
        parser.error('--verify cannot be combined with patch selection.')
    keys = [k for k in ORDER if getattr(args,k.lower()) or (not args.custom and k != 'DevMode')]
    if not keys and not args.verify:
        parser.error('Select at least one patch in custom mode.')
    try:
        spec = json.loads(MANIFEST.read_text(encoding='utf-8'))
        if args.executable.stat().st_size != spec['size']:
            raise ValueError('Unsupported executable size. Select the clean supported tlou-i-l.exe.')
        data = args.executable.read_bytes()
        verify(data,spec)
        print('Verified clean executable: '+spec['sha256'])
        if args.verify:
            return 0
        result = apply(data,spec,keys)
        target = args.executable.parent / output_name(keys,args.custom)
        # Exclusive creation protects existing files, including the input.
        with target.open('xb') as stream:
            stream.write(result)
        print('Applied: '+', '.join(keys))
        print('Saved: '+str(target))
        print('Output SHA-256: '+digest(result))
        print('Original executable preserved.')
        return 0
    except (OSError, ValueError, KeyError) as error:
        print('Error: '+str(error),file=sys.stderr)
        return 1

if __name__ == '__main__':
    sys.exit(main())
