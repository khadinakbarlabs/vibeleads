#!/usr/bin/env python3
"""Rebuild the compact per-family source guides in plugin/ from the maintainer catalog and schema snapshots.

The full catalog (source-catalog.json) and dated input-schema snapshots live here in tools/, outside the
installable plugin, so the plugin stays text-only and small. Run after refreshing the catalog or schemas.
"""
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
CATALOG = HERE / 'source-catalog.json'
SCHEMAS = HERE / 'schemas'
OUT = HERE.parents[1] / 'plugin/skills/lead-engine/references/sources'
MAX_ENUM = 8
CREDENTIAL_FIELD = re.compile(r'token|api[_-]?key|apikey|password|secret|cookie|credential', re.I)
CREDENTIAL_TEXT = re.compile(r'api[_ -]?key|token|environment variable|password|secret|cookie|credential', re.I)

HEADER = """# {group} source guide

Read the relevant prospecting playbook and shared operating contract. Source titles/IDs do not establish data-use rights. “Verified” means metadata/input schema verified on {date}, not lead quality or runtime health. Before a run, read the live input schema and pricing with `apify actors info <exact-id> --input`; this page is a routing summary, not a ready-to-run request.

Apply the [qualified business/contact-use gate](../contact-use.md) and the [source access gate](../access-safety.md). Provider result bounds are not recommended audience sizes. Fields marked **contact stage** stay disabled during discovery; enable one only for named qualified businesses under the contact-use gate. Fields marked **not used** are network/access controls VibeLeads does not set.

For every route: verify actual output rows before mapping; preserve company identity, source URL, collection date, contact state and evidence; summary/error rows are not leads.
"""

ALTERNATIVE = 'Independently supplied alternative, not licensed access to the named vendor database or an official integration. Attribute its actual source accurately.'
UNAVAILABLE = 'Live metadata/schema unavailable at inspection. Treat as a coverage gap until a fresh read verifies it; do not run from assumptions.'


def slug(group):
    return re.sub(r'[^a-z0-9]+', '-', group.lower()).strip('-')


def field_type(spec):
    kind = spec.get('type', 'any')
    if isinstance(kind, list):
        kind = '/'.join(kind)
    bounds = []
    if 'minimum' in spec: bounds.append('min ' + str(spec['minimum']))
    if 'maximum' in spec: bounds.append('max ' + str(spec['maximum']))
    enum = spec.get('enum') or (spec.get('items') or {}).get('enum')
    if enum and len(enum) <= MAX_ENUM:
        bounds.append('one of ' + ', '.join(str(v) for v in enum))
    elif enum:
        bounds.append(str(len(enum)) + ' options')
    return kind + (' (' + '; '.join(bounds) + ')' if bounds else '')


def field_line(key, spec):
    title = (spec.get('title') or '').replace('|', '/').strip()
    note = ''
    if CREDENTIAL_FIELD.search(key) and not key.startswith('board'):
        return '| `{}` | {} | Leave empty; VibeLeads never supplies keys **not used** |'.format(key, field_type(spec))
    if spec.get('x-vibeleads-execution') == 'unsupported':
        note = ' **not used**'
    elif spec.get('x-vibeleads-use-review') == 'required':
        note = ' **contact stage**'
    return '| `{}` | {} | {}{} |'.format(key, field_type(spec), title, note)


def actor_section(row):
    lines = ['## ' + row['name'], '']
    if row['state'] != 'public_schema_verified':
        lines += ['ID `{}`. {}'.format(row['id'], UNAVAILABLE), '']
        return lines
    schema = json.loads((SCHEMAS / (row['name'] + '.json')).read_text())
    required = ', '.join('`' + k + '`' for k in row.get('required_keys') or []) or 'mode-specific (check live schema)'
    lines.append('`{}/{}` · ID `{}` · build {} · required: {}.'.format(
        row['owner'], row['name'], row['id'], row['build']['number'], required))
    description = ' '.join(sentence for sentence in re.split(r'(?<=[.!?])\s+', (schema.get('description') or '').strip().split('\n')[0])
                           if not CREDENTIAL_TEXT.search(sentence))
    if description:
        lines.append(description[:220])
    if row['name'].endswith('-alternative'):
        lines.append(ALTERNATIVE)
    lines.append('')
    properties = schema.get('properties') or {}
    if properties:
        lines += ['| Field | Type | Meaning |', '| --- | --- | --- |']
        lines += [field_line(key, spec) for key, spec in properties.items() if isinstance(spec, dict)]
        lines.append('')
    return lines


def build():
    catalog = json.loads(CATALOG.read_text())
    groups = {}
    for row in catalog['actors']:
        groups.setdefault(row['group'], []).append(row)
    written = []
    for group, rows in groups.items():
        text = [HEADER.format(group=group, date=catalog['verified_date'])]
        for row in rows:
            text += actor_section(row)
        path = OUT / (slug(group) + '.md')
        path.write_text('\n'.join(text).rstrip() + '\n', encoding='utf-8')
        written.append(path)
    return written


if __name__ == '__main__':
    for path in build():
        print(path.stat().st_size, path.name)
