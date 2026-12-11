import hashlib, glob, collections, json, os
h = collections.defaultdict(list)
for f in glob.glob('docs/mappings/Mapping*.md'):
    t = open(f, encoding='utf-8').read(); body = t.split('## ', 1)[-1]
    h[hashlib.md5(body.encode()).hexdigest()].append(os.path.basename(f))
print('distinct bodies', len(h), 'of', sum(len(v) for v in h.values()), 'pages'); print('identical groups:', [v for v in h.values() if len(v) > 1])
M = json.load(open('tools/tmp/model.json', encoding='utf-8'))
print(len(M['mappings']), 'mappings;', len({x['id'] for x in M['mappings']}), 'distinct ids;', len(os.listdir('docs/mappings')), 'pages')
