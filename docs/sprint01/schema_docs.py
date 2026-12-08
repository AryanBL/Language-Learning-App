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
TABLES = {
 'schema_migrations': ('Serialises the applied history, including adopted legacy revisions.',
    'app.migrate','001_accounts.sql, SHA-256 digest, time applied','SELECT name,checksum FROM schema_migrations ORDER BY name'),
 'accounts': ('Identifies a learner and records verification. Email and password digests are private.',
    'auth.service','UUID U, learner@example.org, Argon2id digest, learner, verified timestamp',
    'SELECT id,email,role,verified_at FROM accounts WHERE id=%s'),
 'verification_tokens': ('Stores one-use email challenges. Only digests are persisted.',
    'auth.service','UUID T, account U, digest, expiry in two hours, consumed time',
    'UPDATE verification_tokens SET consumed_at=now() WHERE token_hash=%s AND consumed_at IS NULL AND expires_at>now() RETURNING account_id'),
 'login_sessions': ('Tracks expiring browser credentials and revocation. Keep digests private.',
    'auth.service','UUID S, account U, digest, expiry in 24 hours, revoked time',
    'UPDATE login_sessions SET revoked_at=now() WHERE token_hash=%s AND revoked_at IS NULL'),
 'language_profiles': ('Owns each learning context. Legacy identities and plans stay in place during archival.',
    'profiles.service','UUID P, owner U, learning fr, support en, archived_at NULL',
    'SELECT id FROM language_profiles WHERE owner_id=%s AND archived_at IS NULL'),
 'study_preferences': ('Stores the optional study plan. Interests and time commitments belong to the owner.',
    'profiles.service','profile P, career, {technology}, 25, {writing}, selective',
    'SELECT daily_minutes FROM study_preferences WHERE profile_id=%s'),
 'learner_settings': ('Stores interface locale and selection with an ownership-preserving composite FK.',
    'profiles.service','owner U, active P, interface fa',
    'SELECT active_profile_id,interface_language FROM learner_settings WHERE owner_id=%s'),
 'rubrics': ('Stores immutable, language-neutral descriptors shared by English and French. The composite key pins each skill to a version.',
    'assessment.service','cefr-1, writing, criterion definitions, six band descriptors',
    'SELECT criteria,bands FROM rubrics WHERE version=%s AND skill=%s'),
 'assessment_attempts': ('One diagnostic for a single skill. A nullable final level and evidence pointer store the skill result. Historical locale and rubric are snapshots.',
    'assessment.repository / service','UUID A, profile P, writing, fr/en, cefr-1, complete, B1, evidence E',
    'SELECT id,skill,state,result_level FROM assessment_attempts WHERE profile_id=%s'),
 'assessment_items': ('Stores immutable tasks and private reading keys. The response projection explicitly selects public fields.',
    'assessment.service / repository','UUID I, attempt A, ordinal 1, B1, email-writing task, reading fields NULL',
    'SELECT id,ordinal,band,prompt,passage,choices FROM assessment_items WHERE attempt_id=%s'),
 'assessment_responses': ('One immutable original answer per item. Reading stores a zero-based choice index as text. Writing preserves the exact submitted text.',
    'assessment.service','item I, “Je voudrais proposer un autre horaire.”, submission time',
    'INSERT INTO assessment_responses(item_id,answer) VALUES (%s,%s)'),
 'assessment_evaluations': ('One accepted decision per answer. A composite FK anchors it to the same attempt. Evidence excerpts and criterion explanations are private learner data.',
    'assessment.service / repository','UUID E, attempt A, item I, insufficient, criterion feedback, timestamp',
    'SELECT verdict,feedback FROM assessment_evaluations WHERE item_id=%s'),
 'assessment_operations': ('Records each provider call, including failed and abandoned calls. Structured usage omits provider bodies, keys and learner text.',
    'assessment.service','UUID J, attempt A, 1, evaluate, fixture, synthetic-v1, diagnostic-1, failed, timeout',
    'SELECT ordinal,operation,status,error_code FROM assessment_operations WHERE attempt_id=%s'),
}
# Cardinalities account for composite keys, partial indexes and nullable foreign keys.
EDGES = [
 ('accounts','||--o{','verification_tokens','issues'),('accounts','||--o{','login_sessions','opens'),
 ('accounts','||--o{','language_profiles','owns'),('language_profiles','||--o|','study_preferences','has plan'),
 ('accounts','||--o|','learner_settings','configures'),('language_profiles','o|--o|','learner_settings','selected by owner'),
 ('language_profiles','||--o{','assessment_attempts','has diagnostics'),('rubrics','||--o{','assessment_attempts','governs'),
 ('assessment_attempts','||--o{','assessment_items','contains'),('assessment_items','||--o|','assessment_responses','receives'),
 ('assessment_responses','||--o|','assessment_evaluations','supports'),('assessment_items','||--o|','assessment_evaluations','scopes item and attempt'),
 ('assessment_evaluations','o|--o|','assessment_attempts','anchors final result'),
 ('assessment_attempts','||--o{','assessment_operations','audits')]


def esc(s):
    return str(s).replace('_',r'\_').replace('%',r'\%').replace('&',r'\&').replace('{',r'\{').replace('}',r'\}')


def generate(db):
    catalog = db.execute("""SELECT tablename FROM pg_tables WHERE schemaname=current_schema()""").fetchall()
    assert {r[0] for r in catalog}==set(TABLES)
    fks = db.execute("""SELECT confrelid::regclass::text,conrelid::regclass::text FROM pg_constraint
                    WHERE connamespace=current_schema()::regnamespace AND contype='f'""").fetchall()
    assert set(fks)=={(parent,child) for parent,_,child,_ in EDGES}
    blocks, dictionary = {}, []
    for name,(purpose,module,example,query) in TABLES.items():
        cols=db.execute("""SELECT a.attname,format_type(a.atttypid,a.atttypmod),a.attnotnull,
            pg_get_expr(d.adbin,d.adrelid),array(SELECT DISTINCT k.contype::text FROM pg_constraint k
            WHERE k.conrelid=a.attrelid AND a.attnum=ANY(k.conkey) AND k.contype IN ('p','f'))
            FROM pg_attribute a LEFT JOIN pg_attrdef d ON d.adrelid=a.attrelid AND d.adnum=a.attnum
            WHERE a.attrelid=%s::regclass AND a.attnum>0 AND NOT a.attisdropped ORDER BY a.attnum""",(name,)).fetchall()
        block=[f'    {name} {{']
        dictionary+=[r'\clearpage\subsection{'+esc(name)+'}',purpose+' The access module is '+esc(module)+'.',
                     r'\par\noindent\begin{tabularx}{\linewidth}{l X l X}\toprule Column & PostgreSQL type & Nullable & Default \\\midrule']
        for field,typ,required,default,keys in cols:
            token=typ.replace('timestamp with time zone','timestamptz').replace('character varying','varchar').replace('[]','_array')
            token=re.sub(r'[^a-zA-Z0-9_()]','_',token)
            tags=','.join(x for k,x in [('p','PK'),('f','FK')] if k in keys)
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
    (ROOT/'ER_Diagram.mmd').write_text(diagram)
    (ROOT/'ER_Diagram.md').write_text('# PostgreSQL entity relationships\n\n```mermaid\n'+diagram+
        '```\n\nThe active schema has 13 tables. The migration history has no ownership relationship. Upgraded installations also retain the historical alembic_version marker. Composite foreign keys enforce selection ownership, rubric version, item membership and final evidence. A partial index permits one active profile per learning language and one open attempt per profile and skill. A second partial index permits one running call per attempt. Triggers preserve submitted responses, accepted decisions, items and rubric versions. See the [complete catalog](docs/sprint01/DataDictionary.tex) for column defaults, nullability, constraints, indexes and deletion behavior.\n')
    (OUT/'DataDictionary.tex').write_text('\n'.join(dictionary)+'\n')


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
