#!/usr/bin/env python3
"""Terminal-only Reading V2 tester. Place in the repository root; Python 3.10+.
No external host dependencies. The private operator worker runs inside Compose api.
"""
from __future__ import annotations

import argparse
import copy
import getpass
import http.cookiejar
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from importlib import import_module
from pathlib import Path

BANDS = ('screening', 'A1', 'A2', 'B1', 'B2', 'C1', 'C2')
EVENT = '@READING_TEST@'
SENSITIVE = {'authorization', 'cookie', 'set-cookie', 'password', 'api_key', 'access_token', 'refresh_token', 'credential', 'session', 'token', 'secret'}


def scrub(value, secrets=()):
    if isinstance(value, dict):
        return {k: '[REDACTED]' if str(k).lower() in SENSITIVE else scrub(v, secrets) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [scrub(v, secrets) for v in value]
    if isinstance(value, str):
        for secret in secrets:
            if secret:
                value = value.replace(secret, '[REDACTED]')
        return re.sub(r'(?i)\bBearer\s+[^\s"\']+', 'Bearer [REDACTED]', value)
    return value


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2, default=str) + '\n', encoding='utf-8')
    os.replace(tmp, path)


def yes(prompt):
    return input(prompt + ' [Y/N]: ').strip().lower() == 'y'


def worker(argv):
    try:
        tracing = import_module('app.footprints')
        code = 2
        with tracing.capture(limit=512) as footprints:
            try:
                code = worker_action(argv, tracing)
                return code
            except ImportError as exc:
                tracing.footprint_exception('worker.import_dependencies', exc)
                raise
            except Exception as exc:
                tracing.footprint_exception('worker.startup', exc)
                print(EVENT + json.dumps({'file': 'errors/worker-failure.json', 'data': {
                    'type': type(exc).__name__, 'message': 'Unable to initialize the reading worker.',
                }}), flush=True)
                return code
            finally:
                print(EVENT + json.dumps({'file': 'trace.json', 'data': {
                    'returncode': code, 'footprints': list(footprints),
                }}), flush=True)
    except ImportError as exc:
        print(EVENT + json.dumps({'file': 'errors/worker-failure.json', 'data': {
            'type': type(exc).__name__, 'module': exc.name,
            'message': 'Unable to load worker dependencies. Run the worker inside Compose api.',
        }}), flush=True)
        return 2


def worker_action(argv, tracing):
    # These modules are available in the Compose api environment.
    footprint = tracing.footprint
    footprint('worker.import_dependencies')
    psycopg = import_module('psycopg')
    dict_row = import_module('psycopg.rows').dict_row
    get_settings = import_module('app.config').get_settings
    bank = import_module('app.assessment.reading.bank')
    stages = import_module('app.assessment.reading.stages')
    current_config = import_module('app.assessment.reading.configuration').current_config
    transport = import_module('app.assessment.text_ai.transport')
    configuration = import_module('app.assessment.text_ai.configuration')
    reading_providers = configuration.reading_providers
    inspect_operations = import_module('app.assessment.reading.__main__').inspect_operations

    footprint('worker.load_settings')
    settings = get_settings()
    secrets = configuration.credential_secrets(settings)

    def emit(name, data):
        print(EVENT + json.dumps({'file': name, 'data': scrub(data, secrets)}, ensure_ascii=False, default=str), flush=True)

    def trace_rows(db, ids):
        if not ids:
            return []
        return db.execute('''SELECT id,language,blueprint_id,status,candidate,public_module,
                            blind_review,duplicate_checks,provenance FROM reading_modules
                            WHERE id::text=ANY(%s::text[]) ORDER BY generated_at''', (list(ids),)).fetchall()

    action = argv[0]
    try:
        if action == 'settings':
            footprint('worker.inspect_settings')
            info, valid = inspect_operations(settings)
            emit('settings.json', {'enabled': settings.reading_diagnostic_v2_enabled,
                 'environment': settings.app_environment, 'frontend_origin': settings.frontend_origin,
                 'operations': info, 'valid': valid,
                 'generation_attempts': settings.reading_generation_attempts,
                 'max_calls_per_module': settings.reading_max_calls_per_module,
                 'max_http_attempts': settings.reading_max_http_attempts or settings.reading_max_calls_per_module,
                 'kilo_fallback': settings.reading_kilo_fallback,
                 'providers': sorted(reading_providers(settings))})
            return 0
        owner, attempt = (str(uuid.UUID(x)) for x in argv[1:3])
        footprint('worker.connect_database')
        with psycopg.connect(settings.dsn, autocommit=True, row_factory=dict_row) as db:
            footprint('worker.lookup_attempt')
            a = db.execute('''SELECT a.* FROM assessment_attempts a JOIN language_profiles p ON p.id=a.profile_id
                              WHERE a.id=%s AND p.owner_id=%s AND p.archived_at IS NULL''', (attempt, owner)).fetchone()
            if not a or a['rubric_version'] != 'reading-module-1' or a['diagnostic_id'] is not None:
                raise RuntimeError('Not an owned standalone Reading V2 attempt')
            rows = stages._active(db, a['id'])
            invalid = stages._previous_invalid(rows)
            if invalid is not None:
                route_rows = [r for r in rows if r['stage'] < invalid]
            else:
                route_rows = rows
            stage, blueprint, reason = stages._route(route_rows)
            if action == 'inspect':
                footprint('worker.inspect_deliveries')
                # No frozen keys exported for pre-existing modules.
                deliveries = db.execute('''SELECT id,stage,module_id,blueprint_id,routing_reason,
                         submitted_at,voided_at,void_reason,responses,scores,evidence,next_blueprint,next_reason
                         FROM reading_deliveries WHERE attempt_id=%s ORDER BY delivered_at''', (attempt,)).fetchall()
                emit('state.json', {'attempt_id': attempt, 'state': a['state'], 'stage': stage,
                     'blueprint': blueprint, 'reason': reason, 'language': a['language'],
                     'configuration': a['reading_config'], 'deliveries': deliveries,
                     'current_configuration': a['reading_config'] == current_config(a['language']).model_dump(mode='json'),
                     'result': a['reading_result']})
                for row in trace_rows(db, [str(d['module_id']) for d in deliveries]):
                    emit('module-' + str(row['id']) + '-stored.json', row)
                    trace_id = row['provenance'].get('trace_id')
                    if trace_id:
                        prior = db.execute('''SELECT id,status,provenance,duplicate_checks,blind_review
                                              FROM reading_modules WHERE provenance->>'trace_id'=%s
                                              ORDER BY generated_at''', (trace_id,)).fetchall()
                        emit('trace-' + str(uuid.UUID(trace_id)) + '.json', prior)
                return 0
            if action != 'generate':
                raise RuntimeError('Unknown worker operation')
            expected = argv[3]
            if a['state'] == 'complete' or a['reading_abandoned_at'] or blueprint not in BANDS or expected != blueprint:
                raise RuntimeError('Attempt has changed; generation refused')
            if a['reading_config'] != current_config(a['language']).model_dump(mode='json'):
                raise RuntimeError('Attempt is pinned to different assessment settings; cannot replenish with current skill')
            if settings.app_environment != 'development' and settings.app_environment != 'test':
                raise RuntimeError('Live bank generation restricted to development/test environment')
            # Exact request/response capture, before the existing transport parser runs.
            # No request headers or credentials are recorded. The original implementation
            # still executes its own timeout, networking and validation policies.
            original = transport._exchange
            original_complete = bank.ConfiguredContent.complete
            seen = set()
            counter = 0
            active = None

            async def capture(config, body, metadata, max_bytes, deadline):
                folder = active
                emit(folder + '/wire-request.json', {'body': body, 'model': config.model})
                started = time.monotonic()
                try:
                    status, raw = await original(config, body, metadata, max_bytes, deadline)
                    raw_text = bytes(raw).decode('utf-8', errors='replace')
                    try:
                        parsed = json.loads(raw_text)
                    except ValueError:
                        parsed = None
                    emit(folder + '/provider-response.json', {'http_status': status,
                         'elapsed_seconds': time.monotonic()-started, 'body': parsed,
                         'raw_text': raw_text if parsed is None else None})
                    if isinstance(parsed, dict):
                        try:
                            message = parsed['choices'][0]['message']
                            content = message.get('content')
                            if content is None and message.get('tool_calls'):
                                content = message['tool_calls'][0]['function']['arguments']
                            if isinstance(content, str):
                                try:
                                    emit(folder + '/wire-output.json', json.loads(content))
                                except ValueError:
                                    emit(folder + '/llm-output-invalid.json', {'raw_content': content})
                        except (KeyError, IndexError, TypeError, AttributeError):
                            pass
                    if status != 200:
                        emit(folder + '/errors/http-error.json', {'status': status, 'body': parsed, 'raw': raw_text if parsed is None else None})
                    return status, raw
                except Exception as exc:
                    emit(folder + '/errors/transport-error.json', {'type': type(exc).__name__, 'code': getattr(exc, 'code', None), 'metadata': metadata})
                    raise

            def recorded(self, schema, operation, data, system):
                nonlocal counter, active
                counter += 1
                active = f'calls/{counter:03d}-{operation}'
                if data.get('_candidate_id'):
                    seen.add(str(data['_candidate_id']))
                emit(active + '/operation-input.json', {'operation': operation, 'context': data, 'system': system, 'schema': schema.model_json_schema()})
                try:
                    result = original_complete(self, schema, operation, data, system)
                    emit(active + '/llm-output.json', result[0])
                    return result
                except Exception as exc:
                    emit(active + '/errors/operation-error.json', {'type': type(exc).__name__, 'code': getattr(exc, 'code', None), 'metadata': self.metadata})
                    raise
                finally:
                    emit(active + '/operation-metadata.json', self.metadata)

            transport._exchange = capture
            bank.ConfiguredContent.complete = recorded
            try:
                footprint('worker.generate_bank_module')
                result = bank.generate(db, a['language'], blueprint, bank.ConfiguredContent())
                emit('generation-result.json', {'trace_id': result.trace_id, 'module_id': result.module_id, 'reasons': result.reasons})
                return 0 if result.module_id else 3
            finally:
                transport._exchange = original
                bank.ConfiguredContent.complete = original_complete
                candidates = trace_rows(db, seen)
                emit('bank-trace.json', candidates)
                for row in candidates:
                    ident = str(row['id'])
                    emit('candidates/' + ident + '.json', row)
                    prov = row['provenance']
                    if row['status'] != 'accepted':
                        emit('errors/candidate-' + ident + '.json', {'status': row['status'], 'defects': prov.get('defects'), 'reasons': prov.get('rejection_reasons'), 'stages': prov.get('stages'), 'calls': prov.get('calls')})
    except Exception as exc:
        # Avoid dumping credential-bearing settings or traceback locals.
        tracing.footprint_exception('worker', exc)
        emit('errors/worker-failure.json', {'type': type(exc).__name__, 'message': str(exc), 'code': getattr(exc, 'code', None)})
        return 2


class ApiError(RuntimeError):
    def __init__(self, status, data, trace):
        super().__init__(f'HTTP {status}: {data}')
        self.status = status
        self.data = data
        self.trace = trace


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class Runner:
    def __init__(self, args):
        self.args = args
        self.root = Path(args.project).resolve()
        self.source = Path(__file__).read_text(encoding='utf-8')
        self.compose = ['docker', 'compose', '-f', str(self.root / 'compose.yaml')]
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        self.out = self.root / 'artifacts' / 'reading-terminal' / (stamp + '-' + uuid.uuid4().hex[:8])
        self.out.mkdir(parents=True, mode=0o700)
        self.secrets = []
        self.api = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect(), urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        self.count = 0
        self.attempt = None
        self.owner = None
        self.authenticated = False
        self.generation_count = 0
        self.settings = {}
        self.last_trace = None
        print('Artifacts:', self.out)

    def save(self, name, value):
        dump(self.out / name, scrub(value, self.secrets))

    def log_trace(self, entry):
        self.last_trace = entry
        with (self.out / 'backend-trace.log').open('a', encoding='utf-8') as log:
            log.write(json.dumps(scrub(entry, self.secrets), ensure_ascii=False) + '\n')

    def command(self, name, cmd, timeout=600):
        path = self.out / 'docker' / (name + '.log')
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            p = subprocess.run(cmd, cwd=self.root, capture_output=True, text=True, errors='replace', timeout=timeout)
            path.write_text(scrub(p.stdout + '\n--- stderr ---\n' + p.stderr, self.secrets), encoding='utf-8')
            if p.returncode:
                raise RuntimeError(f'{name} failed ({p.returncode}); see {path}')
            return p.stdout
        except Exception as exc:
            self.save('errors/docker-' + name + '.json', {'type': type(exc).__name__, 'message': str(exc)})
            raise

    def call(self, method, path, body=None, label=None, expected=(200,), auth=False):
        self.count += 1
        tag = f'{self.count:04d}-{label or method.lower()}'
        record = {'method': method, 'path': path}
        if not auth:
            record['body'] = body
        self.save('http/' + tag + '-request.json', record)
        headers = {'Accept': 'application/json', 'Content-Type': 'application/json', 'X-Reading-Trace': '1'}
        if method in {'POST', 'PUT', 'PATCH', 'DELETE'}:
            headers['Origin'] = self.settings['frontend_origin']
        req = urllib.request.Request('http://127.0.0.1:8000' + path,
            data=None if body is None else json.dumps(body).encode(), method=method, headers=headers)
        start = time.monotonic()
        try:
            try:
                with self.api.open(req, timeout=30) as resp:
                    status, raw, response_headers = resp.status, resp.read(), resp.headers
            except urllib.error.HTTPError as exc:
                status, raw, response_headers = exc.code, exc.read(), exc.headers
            try:
                footprints = json.loads(response_headers.get('X-Reading-Footprints', '[]'))
            except ValueError:
                footprints = []
            if not isinstance(footprints, list) or not all(isinstance(step, str) for step in footprints):
                footprints = []
            trace = {'request_id': response_headers.get('X-Request-ID'), 'footprints': footprints}
            self.log_trace({'source': 'http', 'artifact': tag, 'method': method, 'path': path,
                            'status': status, **trace})
            try:
                data = json.loads(raw)
            except (ValueError, UnicodeError):
                data = {'raw': raw.decode('utf-8', errors='replace')}
            # Auth artifacts keep only the status and diagnostic metadata.
            result = {'status': status, 'elapsed_seconds': time.monotonic()-start,
                      'body': data if not auth else {'authenticated': status == 200}, **trace}
            self.save('http/' + tag + '-response.json', result)
            if status >= 400:
                self.save(('expected-errors/' if status in expected else 'errors/') + tag + '.json', result)
            if status not in expected:
                raise ApiError(status, data if not auth else 'Login failed', trace)
            return data
        except ApiError:
            raise
        except Exception as exc:
            self.save('errors/' + tag + '-connection.json', {'type': type(exc).__name__, 'message': str(exc)})
            self.log_trace({'source': 'http', 'artifact': tag, 'method': method, 'path': path,
                            'error_type': type(exc).__name__, 'request_id': None, 'footprints': []})
            raise

    def run_worker(self, folder, *args):
        # Stream events to files while generation/review/refinement is still running.
        proc = subprocess.Popen(self.compose + ['exec', '-T', 'api', 'python', '-u', '-', '--worker', *map(str, args)],
            cwd=self.root, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, encoding='utf-8', errors='replace')
        events = {}
        try:
            proc.stdin.write(self.source)
            proc.stdin.close()
            for line in proc.stdout:
                if line.startswith(EVENT):
                    event = json.loads(line[len(EVENT):])
                    name = event['file']
                    if Path(name).is_absolute() or '..' in Path(name).parts:
                        raise RuntimeError('Unsafe worker artifact name')
                    self.save(folder + '/' + name, event['data'])
                    events[name] = event['data']
                    if name.endswith('operation-input.json'):
                        print('  LLM:', event['data']['operation'], flush=True)
                    if '/errors/' in name or name.startswith('errors/'):
                        print('  Saved error:', folder + '/' + name, flush=True)
                else:
                    path = self.out / folder / 'worker.log'
                    path.parent.mkdir(parents=True, exist_ok=True)
                    with path.open('a', encoding='utf-8') as f:
                        f.write(scrub(line, self.secrets))
            code = proc.wait()
        except BaseException as exc:
            self.save(folder + '/errors/worker-interrupted.json', {'type': type(exc).__name__, 'message': str(exc)})
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            raise
        finally:
            if proc.stdout:
                proc.stdout.close()
        trace = events.get('trace.json', {'footprints': []})
        self.log_trace({'source': 'worker', 'folder': folder, 'operation': args[0], **trace, 'returncode': code})
        for name, data in events.items():
            if name.startswith('errors/') or '/errors/' in name:
                self.save(folder + '/' + name, {**data, 'footprints': trace['footprints']})
        if code:
            self.save(folder + '/errors/worker-exit.json', {**trace, 'returncode': code})
        self.save(folder + '/exit.json', {**trace, 'returncode': code})
        return code, events

    def startup(self):
        if not (self.root / 'compose.yaml').is_file():
            raise RuntimeError('Run from repository root or pass --project PATH containing compose.yaml')
        if self.args.reuse_backend:
            print('Using running Compose backend...', flush=True)
        else:
            print('Starting Compose backend (no frontend)...', flush=True)
            self.command('compose-up', self.compose + ['up', '-d', '--build', 'api', 'db', 'mailpit'], timeout=900)
        end = time.monotonic() + 120
        while time.monotonic() < end:
            try:
                self.call('GET', '/health/ready', label='readiness')
                break
            except (ApiError, OSError):
                time.sleep(2)
        else:
            raise RuntimeError('Backend readiness timed out')
        code, result = self.run_worker('configuration', 'settings')
        if code:
            raise RuntimeError('Unable to inspect backend configuration')
        self.settings = result['settings.json']
        if not self.settings['enabled']:
            raise RuntimeError('Reading V2 disabled. Set READING_DIAGNOSTIC_V2_ENABLED=true in .env and rerun.')
        print('Backend ready. Reading V2 enabled.')

    def login(self):
        email = input('Email: ').strip()
        password = getpass.getpass('Password: ')
        self.secrets.extend([email, password])
        user = self.call('POST', '/api/auth/login', {'email': email, 'password': password}, label='login', auth=True)
        self.authenticated = True
        self.owner = user['id']
        if user.get('role') != 'learner':
            raise RuntimeError('A verified learner account is required')
        profiles = self.call('GET', '/api/profiles', label='profiles')['profiles']
        if not profiles:
            raise RuntimeError('No language profiles exist. Create one first using the application API or UI.')
        for i, p in enumerate(profiles, 1):
            print(f"{i}. {p['learning_language']} (support: {p['support_language']})")
        while True:
            raw = input('Select profile number: ').strip()
            if raw.isdigit() and 1 <= int(raw) <= len(profiles):
                return profiles[int(raw)-1]
            print('Invalid profile number.')

    def inspect(self, label):
        code, files = self.run_worker('backend/' + label, 'inspect', self.owner, self.attempt)
        if code:
            raise RuntimeError('Backend inspection failed; see artifacts')
        return files['state.json']

    def replenish(self, stage, *, force=False):
        info = self.inspect(f'stage-{stage:02d}-' + ('pre-generation' if force else 'bank-exhausted'))
        blueprint = info['blueprint']
        if not info['current_configuration']:
            raise RuntimeError('Attempt pinned to an older configuration. Use --scenario archive before starting fresh; no generation was attempted.')
        if blueprint not in BANDS:
            raise RuntimeError('Could not establish required blueprint')
        if not self.settings['valid']:
            raise RuntimeError('Reading provider settings invalid; see configuration/settings.json')
        if self.generation_count >= self.args.max_generations:
            raise RuntimeError('Session generation budget reached. Attempt remains resumable.')
        print(f"{'Requested new bank module' if force else 'Bank exhausted'}: {info['language']} / {blueprint}. A real module must pass independent review.")
        print('Configured providers:', ', '.join(self.settings['providers']))
        for operation, config in self.settings['operations'].items():
            print(' ', operation, config.get('adapter', config['provider']), config['requested_model'])
        print('Maximum content operations:', self.settings['max_calls_per_module'],
              'HTTP attempt limit:', self.settings['max_http_attempts'])
        if self.settings['kilo_fallback']:
            print('Kilo free fallback enabled for OpenRouter outages.')
        print('This adds candidates to the existing development bank; configured providers may charge.')
        if not yes('Authorize one bounded bank generation now?'):
            raise RuntimeError('Bank generation declined; attempt remains resumable')
        self.generation_count += 1
        code, files = self.run_worker(f'llm/stage-{stage:02d}-generation-{self.generation_count:02d}', 'generate', self.owner, self.attempt, blueprint)
        result = files.get('generation-result.json', {})
        for candidate in files.get('bank-trace.json', []):
            prov = candidate['provenance']
            for call in prov.get('calls', []):
                print(' ', call.get('operation'), call.get('adapter', call.get('provider')), call.get('requested_model'),
                      'HTTP', call.get('http_status') or '-', call.get('outcome'))
            print(' ', candidate['status'], candidate['id'],
                  [(d['code'], d.get('entity')) for d in prov.get('defects', [])])
        if result:
            print('Generation trace:', result['trace_id'])
        if code or not files.get('generation-result.json', {}).get('module_id'):
            raise RuntimeError('Bank generation did not produce an accepted module. See LLM artifacts; resume later.')

    def start(self, profile):
        profile_id = profile['id']
        attempts = self.call('GET', f'/api/profiles/{profile_id}/attempts', label='attempt-history')
        open_attempt = next((a for a in attempts if a['skill'] == 'reading' and a['state'] != 'complete' and not a.get('archived_at')), None)
        if open_attempt:
            self.attempt = open_attempt['id']
            print('Existing open attempt:', self.attempt)
            if self.args.scenario == 'archive':
                if yes('Archive this unfinished attempt?'):
                    self.call('POST', f'/api/attempts/{self.attempt}/reading/archive', {}, label='archive')
                    self.inspect('archived')
                return None
            if not yes('Resume this attempt?'):
                return None
            return self.call('GET', f'/api/attempts/{self.attempt}', label='resume')
        if self.args.scenario == 'archive':
            print('No unfinished reading attempt to archive.')
            return None
        if not yes('Start a new reading diagnostic?'):
            return None
        request_id = str(uuid.uuid4())
        self.save('start-idempotency-key.json', {'profile_id': profile_id, 'request_id': request_id})
        attempt = self.call('POST', f'/api/profiles/{profile_id}/attempts', {'skill': 'reading', 'request_id': request_id}, label='start')
        self.attempt = attempt['id']
        return attempt

    def drive(self, attempt):
        if attempt.get('reading') is None:
            raise RuntimeError('Existing attempt is legacy reading, not Reading V2')
        self.save('attempt.json', {'attempt_id': self.attempt, 'profile_id': attempt['profile_id'], 'scenario': self.args.scenario})
        url = f'/api/attempts/{self.attempt}'
        for _ in range(10):
            reading = attempt['reading']
            state, stage = reading['state'], reading['stage']
            print(f'\nStage {stage} — {state}')
            if state == 'complete':
                self.save('final-result.json', reading['result'])
                self.inspect('complete')
                print(json.dumps(reading['result'], ensure_ascii=False, indent=2))
                return
            if state in ('archived', 'configuration_unavailable'):
                raise RuntimeError(f'Cannot continue: {state}')
            if state in ('ready_to_assign', 'technically_missing'):
                if self.args.generate_before_assign:
                    self.replenish(stage, force=True)
                try:
                    attempt = self.call('POST', url + '/reading/stage', {'stage': stage}, label=f'stage-{stage}-assign')
                except ApiError as exc:
                    if exc.status != 503:
                        raise
                    self.replenish(stage)
                    attempt = self.call('POST', url + '/reading/stage', {'stage': stage}, label=f'stage-{stage}-assign-after-generation')
                reading = attempt['reading']
            if reading['state'] != 'in_progress' or not reading.get('module'):
                raise RuntimeError('Unexpected stage state after assignment')
            module = reading['module']
            folder = f'stages/stage-{stage:02d}-{reading["delivery_id"]}'
            self.save(folder + '/public-module.json', module)
            self.inspect(f'stage-{stage:02d}-assigned')
            if self.args.scenario == 'pause':
                print('Paused after assignment. Run again with --scenario manual and resume.')
                return
            mapping = display_module(module, stage)
            self.save(folder + '/question-map.json', {str(n): {'unit_id': unit['id'], 'family': unit['family'], 'choices': choices} for n, (unit, choices) in mapping.items()})
            if self.args.scenario == 'skip-all':
                responses = {unit['id']: {'status': 'learner_skipped'} for unit, _ in mapping.values()}
            else:
                # A paused draft is local only; look for exactly the same immutable delivery.
                initial = {}
                older = sorted(self.out.parent.glob('*/' + folder + '/draft-answers.json'), reverse=True)
                for draft_path in older:
                    if draft_path.is_relative_to(self.out):
                        continue
                    try:
                        prior = json.loads(draft_path.read_text(encoding='utf-8'))
                        ids = {unit['id'] for unit, _ in mapping.values()}
                        if not isinstance(prior, dict) or not set(prior) <= ids:
                            continue
                        if prior and yes(f'Restore {len(prior)} local draft answers from the same delivery?'):
                            initial = prior
                            self.save(folder + '/draft-answers.json', initial)
                        break
                    except (OSError, ValueError, TypeError) as exc:
                        self.save('errors/draft-restore-' + str(uuid.uuid4()) + '.json', {'type': type(exc).__name__, 'message': str(exc)})
                responses = collect_answers(mapping,
                    lambda values: self.save(folder + '/draft-answers.json', values),
                    lambda message: self.save(folder + '/errors/input-' + str(uuid.uuid4()) + '.json', {'message': message}),
                    initial=initial)
                if responses is None:
                    print('Paused; submitted evidence retained. Local draft saved.')
                    return
            payload = {'delivery_id': reading['delivery_id'], 'responses': responses}
            submit_url = url + f'/reading/stages/{stage}/submit'
            self.save(folder + '/submission.json', payload)
            if self.args.scenario == 'contracts':
                repeated = self.call('POST', url + '/reading/stage', {'stage': stage}, label=f'stage-{stage}-duplicate-assign')
                assert repeated['reading']['delivery_id'] == reading['delivery_id'], 'Duplicate assignment changed delivery'
                missing = copy.deepcopy(payload)
                missing['responses'].pop(next(iter(responses)))
                self.call('POST', submit_url, missing, label=f'stage-{stage}-missing-unit', expected=(409,))
                current = self.call('GET', url, label=f'stage-{stage}-after-missing')
                assert current['reading']['delivery_id'] == reading['delivery_id'] and current['reading']['state'] == 'in_progress', 'Missing answer mutated stage'
                unknown = copy.deepcopy(payload)
                first = next(iter(unknown['responses']))
                unknown['responses']['unknown-test-unit'] = unknown['responses'].pop(first)
                self.call('POST', submit_url, unknown, label=f'stage-{stage}-unknown-unit', expected=(422,))
            if not yes(f'Submit all {len(responses)} responses for stage {stage}?'):
                print('Not submitted; local draft saved.')
                return
            attempt = self.call('POST', submit_url, payload, label=f'stage-{stage}-submit')
            self.save(folder + '/after-submission.json', attempt)
            if self.args.scenario == 'contracts':
                replay = self.call('POST', submit_url, payload, label=f'stage-{stage}-identical-replay')
                assert replay['reading'] == attempt['reading'], 'Identical replay changed reading state'
                changed = copy.deepcopy(payload)
                first = next(iter(changed['responses']))
                changed['responses'][first] = {'status': 'learner_skipped'} if responses[first]['status'] == 'answered' else {'status': 'answered', 'answer': 'changed-test-answer'}
                self.call('POST', submit_url, changed, label=f'stage-{stage}-changed-replay', expected=(409,))
                self.save(folder + '/contract-checks.json', {'duplicate_assignment': 'pass', 'missing_unit': 'pass', 'unknown_unit': 'pass', 'identical_replay': 'pass', 'changed_replay': 'pass'})
            self.inspect(f'stage-{stage:02d}-submitted')
        raise RuntimeError('Stage loop safety limit reached')

    def finish(self):
        if self.authenticated:
            try:
                self.call('POST', '/api/auth/logout', {}, label='logout', auth=True)
            except Exception:
                pass
        try:
            self.command('compose-ps', self.compose + ['ps'], timeout=30)
            self.command('compose-logs', self.compose + ['logs', '--no-color', '--tail', '250', 'api', 'db'], timeout=30)
        except Exception:
            pass
        print('\nArtifacts:', self.out)
        print('Compose services remain running; no database reset or volume removal was performed.')


def display_module(module, stage):
    mapping = {}
    groups = {g['id']: g for g in module['groups']}
    n = (stage-1)*8
    for p in module['passages']:
        print(f"\n=== Passage {p['ordinal']} ({p['target_band']}) — {p.get('title') or 'Untitled'} ===")
        for i, para in enumerate(p['paragraphs'], 1):
            print(f'[{i}] {para["text"]}\n')
        for unit in module['scoring_units']:
            if unit['passage_id'] != p['id']:
                continue
            n += 1
            r = unit['response']
            opts = groups[r['group_id']]['options'] if unit['family'] == 'MATCHING_HEADINGS' else r.get('options', [])
            choices = {chr(97+i): opt for i, opt in enumerate(opts)}
            print(f'{n}. {unit["prompt"]} [{unit["family"]}]')
            if unit['family'] == 'MATCHING_HEADINGS':
                target = next((i for i, para in enumerate(p['paragraphs'], 1) if para['id'] == r['paragraph_id']), None)
                print('   Target paragraph:', target)
            for letter, opt in choices.items():
                print(f'   {n}.{letter} - {opt["text"]}')
            if 'max_words' in r:
                print(f'   Maximum words: {r["max_words"]}')
            mapping[n] = (unit, choices)
    if len(mapping) != 8:
        raise RuntimeError(f'Expected 8 scoring units; received {len(mapping)}')
    return mapping


def parse_answer(line, mapping):
    match = re.fullmatch(r'\s*(\d+)(?:\.([a-zA-Z0-9]+))?\s*-\s*(.*?)\s*', line)
    if not match:
        raise ValueError('Use <question>[.<option>] - <answer>, e.g. 1 - B or 1.b - B')
    number, subsection, answer = int(match[1]), match[2], match[3]
    if number not in mapping:
        raise ValueError('Question number not in this stage')
    unit, choices = mapping[number]
    if answer.casefold() == 'skip':
        return unit['id'], {'status': 'learner_skipped'}
    if choices:
        def resolve(value):
            v = value.strip().casefold()
            if v in choices:
                return choices[v]['id']
            if v.isdigit() and 1 <= int(v) <= len(choices):
                return list(choices.values())[int(v)-1]['id']
            normalized = lambda s: ' '.join(s.casefold().replace('_', ' ').split())
            hits = [o['id'] for o in choices.values() if v == o['id'].casefold() or normalized(v) == normalized(o['text'])]
            return hits[0] if len(hits) == 1 else None
        chosen = resolve(answer) if answer else None
        if subsection:
            sub = resolve(subsection)
            if not sub or (answer and chosen != sub):
                raise ValueError('Option subsection and answer disagree')
            chosen = sub
        if not chosen:
            raise ValueError('Use displayed option letter, number or exact option text')
        return unit['id'], {'status': 'answered', 'answer': chosen}
    if subsection:
        raise ValueError('This is a single extractive question; no subsection applies')
    if not answer or len(answer) > 300:
        raise ValueError('Enter an answer of 1–300 characters or SKIP')
    return unit['id'], {'status': 'answered', 'answer': answer}


def collect_answers(mapping, persist, log_error=lambda message: None, *, initial=None):
    values = dict(initial or {})
    print('\nAnswer format: 1 - B, 2 - FALSE, 3 - your text, or 1.b - B.')
    print('Use SKIP to explicitly skip a question. Enter PAUSE to leave without submission.')
    while True:
        line = input(f'[{len(values)}/{len(mapping)}] > ').strip()
        if line.casefold() == 'pause':
            return None
        if line.casefold() == 'done':
            if len(values) == len(mapping):
                return values
            print('Missing question numbers:', ', '.join(str(n) for n,(u,_) in mapping.items() if u['id'] not in values))
            continue
        try:
            uid, answer = parse_answer(line, mapping)
            values[uid] = answer
            persist(values)
            if len(values) == len(mapping):
                print('All answers entered. Edit by re-entering a line, or type DONE.')
        except ValueError as exc:
            log_error(str(exc))
            print('Invalid input:', exc)


def self_test():
    u = {'id': 'unit-1', 'family': 'MULTIPLE_CHOICE'}
    v = {'id': 'unit-2', 'family': 'SHORT_ANSWER'}
    mapping = {1:(u, {'a':{'id':'opaque-A','text':'True'}, 'b':{'id':'opaque-B','text':'False'}}),2:(v,{})}
    assert parse_answer('1 - B', mapping)[1]['answer'] == 'opaque-B'
    assert parse_answer('1.b - False', mapping)[1]['answer'] == 'opaque-B'
    assert parse_answer('1 - false', mapping)[1]['answer'] == 'opaque-B'
    assert parse_answer('2 - dry weather', mapping)[1]['answer'] == 'dry weather'
    assert parse_answer('2 - SKIP', mapping)[1]['status'] == 'learner_skipped'
    for invalid in ('1.a - B','4 - A','2.a - test','1 - Z'):
        try:
            parse_answer(invalid, mapping)
        except ValueError:
            continue
        raise AssertionError(invalid)
    assert scrub({'password':'pw','x':'Bearer abc','y':'key123'}, ['key123']) == {'password':'[REDACTED]','x':'Bearer [REDACTED]','y':'[REDACTED]'}
    print('Offline answer-parser and redaction tests passed.')
    return 0


def main():
    if len(sys.argv)>1 and sys.argv[1]=='--worker':
        return worker(sys.argv[2:])
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', default='.', help='Repository root containing compose.yaml')
    parser.add_argument('--scenario', choices=('manual','contracts','skip-all','pause','archive'), default='manual')
    parser.add_argument('--max-generations', type=int, default=4, help='Maximum approved bank generation jobs per run (each has its own backend call cap)')
    parser.add_argument('--generate-before-assign', action='store_true', help='Offer one real bank generation before each unassigned stage, even when inventory exists; delivery still uses normal bank selection')
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--reuse-backend', action='store_true', help='Use running Compose services without rebuilding or restarting concurrent workers')
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not 0 <= args.max_generations <= 4:
        parser.error('--max-generations must be 0–4')
    # Private artifacts can contain assessment keys/model content. Do not commit them.
    os.umask(0o077)
    r = Runner(args)
    status = 0
    try:
        r.startup()
        profile = r.login()
        attempt = r.start(profile)
        if attempt:
            r.drive(attempt)
    except (KeyboardInterrupt, EOFError):
        r.save('errors/interrupted.json', {'attempt_id': r.attempt, 'message': 'Interrupted by user; no automatic retry'})
        status = 130
    except Exception as exc:
        failure = {'type': type(exc).__name__, 'message': str(exc), 'attempt_id': r.attempt}
        if isinstance(exc, ApiError):
            failure.update(exc.trace)
        elif r.last_trace is not None:
            failure['last_backend_trace'] = r.last_trace
        r.save('errors/session-failure.json', failure)
        print('ERROR:', scrub(str(exc), r.secrets), file=sys.stderr)
        status = 1
    finally:
        r.save('session-summary.json', {'exit_code': status, 'attempt_id': r.attempt, 'scenario': args.scenario, 'generation_jobs': r.generation_count})
        r.finish()
    return status


if __name__ == '__main__':
    raise SystemExit(main())
