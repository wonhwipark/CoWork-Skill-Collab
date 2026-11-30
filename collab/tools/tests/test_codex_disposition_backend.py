"""Offline candidate tests: subprocess and all model/network actions are mocked."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import codex_disposition_backend as mod

RID = 'REQ-CODEX-TEST-R1'
VERDICT = {'verdict':'ACCEPT', 'summary':'ok', 'next_action':'stop',
           'limitations':[], 'findings':[]}
def events():
    return [{'type':'thread.started','thread_id':'thread-test-123'},
            {'type':'turn.started'},
            {'type':'item.completed','item':{'type':'agent_message','text':json.dumps(VERDICT)}},
            {'type':'turn.completed','usage':{'input_tokens':10,'output_tokens':5}}]
def raw(seq):
    return '\n'.join(json.dumps(x) for x in seq).encode()

class CodexBackendTests(unittest.TestCase):
    def test_completed_turn(self):
        verdict, receipt = mod.parse_events(raw(events()))
        self.assertEqual(verdict, VERDICT)
        self.assertEqual(receipt['usage']['input_tokens'], 10)
        self.assertEqual(receipt['actual_model'], 'UNVERIFIED')
        self.assertNotIn('response_id', receipt)

    def test_reject_tool_items_and_errors(self):
        for kind in ('command_execution','mcp_tool_call','web_search','file_change'):
            e = events()
            e.insert(2, {'type':'item.started','item':{'type':kind}})
            with self.assertRaisesRegex(mod.Hold,'CODEX_TOOL'):
                mod.parse_events(raw(e))
        with self.assertRaises(mod.Hold):
            mod.parse_events(raw(events()[:-1]+[{'type':'turn.failed'}]))

    def test_reject_incomplete_or_second_turn(self):
        for seq in (events()[:-1], events()+[{'type':'turn.started'}],
                    events()[1:], events()+[events()[-1]]):
            with self.assertRaises(mod.Hold):
                mod.parse_events(raw(seq))

    def test_reject_bad_schema_or_secret(self):
        for v in ({**VERDICT,'verdict':'OTHER'}, {**VERDICT,'findings':[{}]},
                  {**VERDICT,'extra':True}, {**VERDICT,'summary':'sk-proj-'+'x'*30}):
            with self.assertRaises(mod.Hold):
                mod.validate_verdict(json.dumps(v))

    def test_reject_invalid_usage(self):
        for n in (-1, True, '4'):
            seq=events(); seq[-1]['usage']['input_tokens']=n
            with self.assertRaises(mod.Hold):
                mod.parse_events(raw(seq))

    def test_child_env_excludes_secrets(self):
        with tempfile.TemporaryDirectory() as d:
            env=mod.child_env({'PATH':'trusted','OPENAI_API_KEY':'secret','GITHUB_TOKEN':'secret',
                               'CODEX_API_KEY':'secret','OPENAI_BASE_URL':'bad','CODEX_HOME':'bad',
                               'COWORK_TELEGRAM_BOT_TOKEN':'secret'},Path(d))
            self.assertEqual(env, {'PATH':'trusted','CODEX_HOME':d})

    def test_login_requires_chatgpt_mode(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'codex.exe';p.touch()
            for line in (b'Logged in using API key', b'Not logged in', b'unknown'):
                with patch.object(mod.subprocess,'run',return_value=subprocess.CompletedProcess([],0,line,b'')):
                    with self.assertRaisesRegex(mod.Hold,'CODEX_CHATGPT_LOGIN_REQUIRED'):
                        mod.verify_login(p,{},Path(d))
            with patch.object(mod.subprocess,'run',return_value=subprocess.CompletedProcess([],0,b'Logged in using ChatGPT\n',b'')):
                mod.verify_login(p,{},Path(d))

    def test_command_has_no_bypass_and_forces_chatgpt(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'codex.exe';p.touch()
            args=mod.command(p,'fixture-model',Path(d)/'schema.json')
            self.assertIn('forced_login_method="chatgpt"',args)
            self.assertIn('--ignore-user-config',args)
            self.assertIn('read-only',args)
            self.assertIn('never',args)
            self.assertEqual(args[-1],'-')
            self.assertNotIn('--dangerously-bypass-approvals-and-sandbox',args)

    def test_claim_blocks_before_any_process(self):
        with tempfile.TemporaryDirectory() as d, patch.object(mod.subprocess,'run') as runner:
            with self.assertRaisesRegex(mod.Hold,'CODEX_CLAIM_INPUT_MISMATCH'):
                mod.run_claimed(binary=Path(d)/'codex.exe',codex_home=Path(d),isolated_root=Path(d),
                                model='fixture-model',prompt='fixture',claim={},rid=RID,parent_env={})
            runner.assert_not_called()

    def test_one_model_process_and_no_retry_on_uncertain(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'codex.exe';p.touch()
            claim={'request_id':RID,'backend':mod.BACKEND,'claim_scope':'REQUEST_ID',
                   'state':'CLAIMED_CALL_MAY_OCCUR_NO_AUTO_RETRY','model':'fixture-model',
                   'input_sha256':hashlib.sha256(b'fixture').hexdigest()}
            kwargs=dict(binary=p,codex_home=Path(d),isolated_root=Path(d),model='fixture-model',
                        prompt='fixture',claim=claim,rid=RID,parent_env={'OPENAI_API_KEY':'secret'})
            login=subprocess.CompletedProcess([],0,b'Logged in using ChatGPT',b'')
            success=subprocess.CompletedProcess([],0,raw(events()),b'')
            with patch.object(mod.subprocess,'run',side_effect=[login,success]) as runner:
                self.assertEqual(mod.run_claimed(**kwargs)[0],VERDICT)
                self.assertEqual(runner.call_count,2)
                self.assertNotIn('OPENAI_API_KEY',runner.call_args.kwargs['env'])
                self.assertEqual(runner.call_args.kwargs['input'],b'fixture')
                self.assertFalse(runner.call_args.kwargs['shell'])
            with patch.object(mod.subprocess,'run',side_effect=[login,subprocess.TimeoutExpired('exec',180)]) as runner:
                with self.assertRaisesRegex(mod.Hold,'CODEX_LAUNCH_UNCERTAIN_NO_RETRY'):
                    mod.run_claimed(**kwargs)
                self.assertEqual(runner.call_count,2)

if __name__=='__main__':
    unittest.main()
