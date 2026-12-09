"""Generate documentation from a fresh, isolated schema using the checked-in migrations.
Run from backend with PYTHONPATH=. and PROFILE_TEST_DATABASE_URL set.
"""
import os
import re
from pathlib import Path
from uuid import uuid4

import psycopg
from psycopg import sql
from psycopg.conninfo import make_conninfo

from app.migrate import migrate

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
# Purpose, owning module, synthetic abbreviated example, and representative query.
from runpy import run_path

previous = run_path(str(OUT.parent / "sprint01" / "schema_docs.py"))
TABLES = previous["TABLES"]
EDGES = previous["EDGES"]

TABLES['assessment_attempts'] = (
    'One skill attempt, either independent or grouped under an owned diagnostic. Historical locale and rubric are snapshots.',
    'assessment.repository / service', 'attempt A, diagnostic D, listening, fr/en, cefr-1, complete',
    'SELECT skill,state,result_level FROM assessment_attempts WHERE diagnostic_id=%s',
)
TABLES['assessment_items'] = (
    'Immutable task plus choice key, reading passage or protected listening script and supporting anchor.',
    'assessment.service / repository', 'item I, attempt A, ordinal 1, B1, private script, four choices',
    'SELECT id,ordinal,band,prompt,choices FROM assessment_items WHERE attempt_id=%s',
)
TABLES.update({
    'diagnostics': ('Groups current skill attempts by owned profile. Archive and completion are exclusive.',
        'assessment.diagnostics', 'diagnostic D, profile P, client request UUID, completed timestamp',
        'SELECT id,completed_at,abandoned_at FROM diagnostics WHERE profile_id=%s'),
    'diagnostic_reports': ('Immutable, reproducible placement with policy and revision provenance.',
        'assessment.diagnostics', 'diagnostic D, revision 1, weakest-demonstrated-band-1, overall A2',
        'SELECT revision,policy_version,report FROM diagnostic_reports WHERE diagnostic_id=%s'),
    'listening_recordings': ('Versions private WAV files with integrity metadata and failure status.',
        'assessment.listening / assessment.audio', 'recording J, item I, revision 2, 17 seconds, ready',
        'SELECT id,sha256,status FROM listening_recordings WHERE item_id=%s ORDER BY revision DESC'),
    'listening_plays': ('Reserves a recording play atomically and detects duplicate request keys.',
        'assessment.listening', 'recording J, request UUID, grant time',
        'INSERT INTO listening_plays(recording_id,request_id) VALUES (%s,%s)'),
    'roadmaps': ('Versioned profile plan linked to an immutable report revision. Acceptance and retirement preserve history.',
        'learning.roadmaps', 'roadmap R, profile P, diagnostic D revision 1, version 2, suggested',
        'SELECT id,version,plan FROM roadmaps WHERE profile_id=%s ORDER BY version DESC'),
    'practice_attempts': ('Owns a daily activity, original answer and feedback through the roadmap.',
        'learning.practice', 'practice T, roadmap R, listening, UTC date, complete, selected option',
        'SELECT id,skill,state,feedback FROM practice_attempts WHERE roadmap_id=%s'),
    'learning_operations': ('Tracks bounded provider leases and response metadata for plan or practice work.',
        'learning.operations', 'operation O, practice T, evaluate, diagnostic-2, timeout',
        'SELECT operation,status,error_code FROM learning_operations WHERE practice_id=%s'),
})

EDGES.extend([
    ('language_profiles', '||--o{', 'diagnostics', 'owns'),
    ('diagnostics', 'o|--o{', 'assessment_attempts', 'groups'),
    ('diagnostics', '||--o{', 'diagnostic_reports', 'preserves'),
    ('assessment_items', '||--o{', 'listening_recordings', 'has versions'),
    ('assessment_operations', '||--o|', 'listening_recordings', 'produces'),
    ('listening_recordings', '||--o{', 'listening_plays', 'grants'),
    ('language_profiles', '||--o{', 'roadmaps', 'keeps versions'),
    ('diagnostics', '||--o{', 'roadmaps', 'informs'),
    ('diagnostic_reports', '||--o{', 'roadmaps', 'pins evidence revision'),
    ('roadmaps', '||--o{', 'practice_attempts', 'plans'),
    ('roadmaps', 'o|--o{', 'learning_operations', 'linked on success'),
    ('practice_attempts', 'o|--o{', 'learning_operations', 'audits'),
    ('learning_operations', 'o|--o|', 'practice_attempts', 'produces recording'),
])


def esc(s):
    return str(s).replace('_',r'\_').replace('%',r'\%').replace('&',r'\&').replace('{',r'\{').replace('}',r'\}')


def generate(db, out=OUT, root=ROOT):
    catalog = db.execute("""SELECT tablename FROM pg_tables WHERE schemaname=current_schema()""").fetchall()
    assert {r[0] for r in catalog}==set(TABLES)
    fks = db.execute("""SELECT confrelid::regclass::text,conrelid::regclass::text FROM pg_constraint
                    WHERE connamespace=current_schema()::regnamespace AND contype='f'""").fetchall()
    assert set(fks)=={(parent,child) for parent,_,child,_ in EDGES}
    blocks, dictionary = {}, []
    for name,(purpose,module,example,query) in TABLES.items():
        cols=db.execute("""SELECT a.attname,format_type(a.atttypid,a.atttypmod),a.attnotnull,
            pg_get_expr(d.adbin,d.adrelid),array(SELECT DISTINCT k.contype::text FROM pg_constraint k
            WHERE k.conrelid=a.attrelid AND a.attnum=ANY(k.conkey)
            AND (k.contype IN ('p','f') OR (k.contype='u' AND cardinality(k.conkey)=1)))
            FROM pg_attribute a LEFT JOIN pg_attrdef d ON d.adrelid=a.attrelid AND d.adnum=a.attnum
            WHERE a.attrelid=%s::regclass AND a.attnum>0 AND NOT a.attisdropped ORDER BY a.attnum""",(name,)).fetchall()
        block=[f'    {name} {{']
        dictionary+=[r'\clearpage\subsection{'+esc(name)+'}',purpose+' The access module is '+esc(module)+'.',
                     r'\par\noindent\begin{tabularx}{\linewidth}{l X l X}\toprule Column & PostgreSQL type & Nullable & Default \\\midrule']
        for field,typ,required,default,keys in cols:
            token=typ.replace('timestamp with time zone','timestamptz').replace('character varying','varchar').replace('[]','_array')
            token=re.sub(r'[^a-zA-Z0-9_()]','_',token)
            tags=','.join(x for k,x in [('p','PK'),('f','FK'),('u','UK')] if k in keys)
            block.append(f'        {token} {field}'+(' '+tags if tags else ''))
            dictionary.append(esc(field)+' & '+esc(typ)+' & '+('No' if required else 'Yes')+' & '+esc(default or '---')+r' \\')
        blocks[name]='\n'.join(block+['    }'])
        dictionary.extend([r'\bottomrule\end{tabularx}\par',r'\paragraph{Synthetic record} '+esc(example),
                           r'\paragraph{Constraints, indexes and triggers} The catalog lists implicit and explicit indexes. Foreign keys without an ON DELETE clause use PostgreSQL NO ACTION.',
                           r'\begin{lstlisting}'])
        for (definition,) in db.execute("""SELECT pg_get_constraintdef(oid) FROM pg_constraint
                     WHERE conrelid=%s::regclass AND contype<>'n' ORDER BY conname""",(name,)):
            dictionary.append(definition)
        for (definition,) in db.execute("""SELECT indexdef FROM pg_indexes WHERE schemaname=current_schema()
                    AND tablename=%s ORDER BY indexname""",(name,)):
            dictionary.append(definition.replace(db.execute('SELECT current_schema()').fetchone()[0]+'.',''))
        for (definition,) in db.execute("""SELECT tgname FROM pg_trigger WHERE tgrelid=%s::regclass
                AND NOT tgisinternal ORDER BY tgname""",(name,)):
            dictionary.append('TRIGGER '+definition)
        dictionary.extend([r'\end{lstlisting}',r'\smallskip\textbf{Query example}\par',r'\begin{lstlisting}',query,r'\end{lstlisting}'])
    diagram='erDiagram\n'+'\n'.join(blocks.values())+'\n'+'\n'.join(
        f'    {p} {card} {c} : "{label}"' for p,card,c,label in EDGES)+'\n'
    (root/'ER_Diagram.mmd').write_text(diagram)
    (root/'ER_Diagram.md').write_text('# PostgreSQL entity relationships\n\n```mermaid\n'+diagram+
        '```\n\nThe fresh migrated schema has 20 tables. Adopted installations may also retain the infrastructure-only `alembic_version(version_num varchar(32) PRIMARY KEY)` marker. The database enforces composite ownership, evidence membership, report revision references, one current roadmap, one open grouped diagnostic per profile and one active provider operation per scope. Mermaid marks single-column unique constraints with UK. The [data dictionary](docs/sprint01-s146/DataDictionary.tex) records composite key groups, partial indexes, checks, triggers, defaults, nullability and deletion behavior.\n')
    dictionary[0] = dictionary[0].removeprefix(r'\clearpage')
    (out/'DataDictionary.tex').write_text('\n'.join(dictionary)+'\n')


if __name__=='__main__':
    base=os.environ['PROFILE_TEST_DATABASE_URL']
    schema='doc_schema_'+uuid4().hex
    with psycopg.connect(base,autocommit=True) as db:
        db.execute(sql.SQL('CREATE SCHEMA {}').format(sql.Identifier(schema)))
        try:
            url=make_conninfo(base,options='-c search_path='+schema)
            migrate(url)
            with psycopg.connect(url) as scoped:
                generate(scoped)
        finally:
            db.execute(sql.SQL('DROP SCHEMA {} CASCADE').format(sql.Identifier(schema)))
