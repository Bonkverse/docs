"""Offline integrity check for an unreleased private research candidate.

No database import, publication, source execution or review approval.
"""
import argparse
import json
from pathlib import Path

from staging import canonical, digest, identifier, require, _fields, _hash, _nonempty


def inspect_candidate(packet, artifacts):
    """Check exact source bytes, byte ranges, schema and premise closure.

    The packet and source bytes must remain in a private working directory.
    Returned metadata is local inspection output, not a reviewed public export.
    """
    require(_fields(packet,'schema_version edition research_commit status artifacts evidence claims')
            and type(packet['schema_version']) is int and packet['schema_version']==1
            and identifier(packet['edition']) and packet['edition']!='synthetic'
            and isinstance(packet['research_commit'],str)
            and len(packet['research_commit'])==40
            and all(c in '0123456789abcdef' for c in packet['research_commit'])
            and packet['status']=='candidate', 'invalid private candidate envelope')
    require(type(artifacts) is dict and type(packet['artifacts']) is list, 'invalid artifact collection')
    sources={}
    for a in packet['artifacts']:
        require(_fields(a,'id variant sha256') and identifier(a['id'])
                and a['variant'] in ('original','readable') and _hash(a['sha256'])
                and a['id'] not in sources, 'invalid artifact metadata')
        raw=artifacts.get(a['id'])
        require(type(raw) is bytes and digest(raw)==a['sha256'],'source hash mismatch')
        sources[a['id']]=(a['variant'],raw)
    require(set(sources)==set(artifacts) and {v[0] for v in sources.values()}=={'original','readable'},
            'both source variants required; unexpected source bytes')
    evidence={}
    require(type(packet['evidence']) is list and bool(packet['evidence']), 'missing evidence')
    for e in packet['evidence']:
        require(_fields(e,'id artifact start_byte end_byte sha256') and identifier(e['id'])
                and e['id'] not in evidence and identifier(e['artifact']) and e['artifact'] in sources
                and type(e['start_byte']) is type(e['end_byte']) is int and _hash(e['sha256']),
                'invalid source range')
        variant,raw=sources[e['artifact']]
        require(0<=e['start_byte']<e['end_byte']<=len(raw),'source range out of bounds')
        require(digest(raw[e['start_byte']:e['end_byte']])==e['sha256'],'source range hash mismatch')
        evidence[e['id']]=variant
    require(type(packet['claims']) is list and bool(packet['claims']), 'missing claims')
    graph={}
    used=set()
    for c in packet['claims']:
        require(_fields(c,'id kind statement units conditions evidence_ids premises derivation')
                and identifier(c['id']) and c['id'] not in graph
                and c['kind'] in ('observed','derived')
                and all(_nonempty(c[k]) for k in ('statement','units','conditions')), 'invalid claim')
        ids,premises=c['evidence_ids'],c['premises']
        require(type(ids) is list and type(premises) is list
                and all(identifier(i) for i in ids+premises)
                and len(set(ids))==len(ids) and len(set(premises))==len(premises)
                and all(i in evidence for i in ids), 'invalid dependency references')
        if c['kind']=='observed':
            require(not premises and c['derivation'] is None
                    and {evidence[i] for i in ids}=={'original','readable'},'observations require both variants')
        else:
            require(bool(premises) and _nonempty(c['derivation']),'derived claim requires premises')
        graph[c['id']]=premises
        used.update(ids)
    require(used==set(evidence),'unused evidence')
    active,done=set(),set()
    def visit(key):
        require(key in graph and key not in active,'missing or cyclic premise')
        if key in done: return
        active.add(key)
        for premise in graph[key]: visit(premise)
        active.remove(key)
        done.add(key)
    for key in graph: visit(key)
    return dict(status='integrity-checked-candidate',packet_sha256=digest(canonical(packet)),
                artifacts=len(sources),evidence=len(evidence),claims=len(graph),
                review_required=True,publication_authorized=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('packet',type=Path)
    parser.add_argument('--artifact',action='append',required=True,metavar='ID=PATH')
    args=parser.parse_args()
    sources={}
    for pair in args.artifact:
        key,sep,path=pair.partition('=')
        require(bool(sep) and identifier(key) and key not in sources,'invalid artifact argument')
        sources[key]=Path(path).read_bytes()
    # Reject duplicate JSON fields rather than allowing the last to silently win.
    def unique(pairs):
        result={}
        for key,value in pairs:
            require(key not in result,'duplicate JSON field')
            result[key]=value
        return result
    packet=json.loads(args.packet.read_text(encoding='utf-8'),object_pairs_hook=unique)
    print(json.dumps(inspect_candidate(packet,sources),sort_keys=True))

if __name__=='__main__': main()
