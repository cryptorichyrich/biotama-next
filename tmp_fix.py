import sqlite3, json, shutil
conn = sqlite3.connect('job-tracker.db')
slug = 'aitelor-senior-ai-engineer'
conn.execute("UPDATE applications SET tailoring_custom_summary = REPLACE(tailoring_custom_summary, 'Senior AI engineer and solutions architect', 'Senior AI Engineer and solutions architect'), updated_at = CURRENT_TIMESTAMP WHERE slug = ?", (slug,))
conn.commit()
cols = [d[1] for d in conn.execute('PRAGMA table_info(applications)').fetchall()]
rows = conn.execute('SELECT * FROM applications ORDER BY created_at DESC').fetchall()
data = [dict(zip(cols, row)) for row in rows]
with open('src/data/applications-db.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
shutil.copy2('src/data/applications-db.json', 'public/jobs.json')
r = [d for d in data if d['slug'] == slug][0]
print('summary starts:', r['tailoring_custom_summary'][:60])
print('emphasize_skills count:', len(json.loads(r['tailoring_emphasize_skills'])))
# sanity: how many other apps have non-empty emphasize_skills (they will now render the new line)
n = sum(1 for d in data if d['tailoring_emphasize_skills'] not in (None, '', '[]') and len(json.loads(d['tailoring_emphasize_skills'])) > 0)
print('apps with non-empty emphasize_skills:', n, 'of', len(data))
