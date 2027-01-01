"""usage: post.py <run>.stream.jsonl
Writes <run>.transcript.md (the subject's text, in order) and <run>.calls.txt (its model and every tool call)."""
import json, sys
f = sys.argv[1]; b = f[:-len('.stream.jsonl')]; out = []; calls = []; models = set()
for l in open(f):
    try: e = json.loads(l)
    except ValueError: continue
    if e.get('type') == 'assistant' and not e.get('parent_tool_use_id'):
        models.add(str(e['message'].get('model')))
        for c in e['message'].get('content', []):
            if c.get('type') == 'text': out.append(c['text'])
            if c.get('type') == 'tool_use':
                i = c['input']; out.append('[tool call: %s]' % c['name'])
                calls.append(c['name'] + ': ' + str(i.get('query') or i.get('url') or i.get('file_path') or i.get('command') or i.get('pattern') or i)[:200])
open(b + '.transcript.md', 'w').write('\n\n'.join(out))
open(b + '.calls.txt', 'w').write('models: %s\n' % sorted(models) + '\n'.join(calls) + '\n')
