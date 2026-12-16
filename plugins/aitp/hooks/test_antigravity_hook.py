#!/usr/bin/env python3
"""Unit tests for Antigravity AITP hook adapter and transcript parsing."""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN_ROOT = os.path.dirname(HERE)
HOOK_SCRIPT = os.path.join(HERE, "antigravity_hook.py")


def run_hook(flag, payload, env=None):
    merged_env = os.environ.copy()
    if env:
        merged_env.update(env)
    proc = subprocess.run(
        [sys.executable, HOOK_SCRIPT, flag],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        cwd=PLUGIN_ROOT,
        env=merged_env,
        check=True,
    )
    return json.loads(proc.stdout)


class AntigravityHookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        home = patch.dict(os.environ, {"HOME": self.tmp.name, "USERPROFILE": self.tmp.name})
        home.start()
        self.addCleanup(home.stop)
        self.topic = os.path.join(self.tmp.name, "topic")
        os.makedirs(self.topic)
        with open(os.path.join(self.topic, "research.md"), "w", encoding="utf-8") as fh:
            fh.write("# Test topic\n\n## Current work\n- 2026-12-07: active\n")
        self.transcript = os.path.join(self.tmp.name, "transcript.jsonl")
        self.conv_id = f"test-conv-{os.getpid()}-{time.time_ns()}"

    def tearDown(self):
        self.tmp.cleanup()

    def write_transcript(self, records):
        with open(self.transcript, "w", encoding="utf-8") as fh:
            for r in records:
                fh.write(json.dumps(r) + "\n")

    def test_session_start_injects_reminder(self):
        out = run_hook("--session-start", {"conversationId": self.conv_id, "cwd": self.topic})
        steps = out.get("injectSteps") or []
        self.assertEqual(len(steps), 1)
        msg = steps[0]["systemMessage"]["systemMessage"]
        self.assertIn("aitp-memory", msg)

    def test_pre_invocation_runs_once_per_turn_and_stop_blocks_once(self):
        note_path = os.path.join(self.topic, "notes", "calc.md")
        os.makedirs(os.path.dirname(note_path), exist_ok=True)
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Update calc note",
            }
        ])

        # Invocation 1 of turn 0 records start timestamp.
        out1 = run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 1,
            "initialNumSteps": 1,
            "lastUserInput": "Update calc note",
        })
        self.assertEqual(out1, {})

        time.sleep(0.05)
        with open(note_path, "w", encoding="utf-8") as fh:
            fh.write("[calculation](missing.md)\n")

        # Invocation 2 of the SAME turn must NOT reset start timestamp.
        time.sleep(0.05)
        out2 = run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 2,
            "initialNumSteps": 1,
            "lastUserInput": "Update calc note",
        })
        self.assertEqual(out2, {})

        # Append planner response with write_file + Decision needed line.
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Update calc note",
            },
            {
                "step_index": 1,
                "source": "MODEL",
                "type": "PLANNER_RESPONSE",
                "created_at": "2026-12-07T10:00:02Z",
                "tool_calls": [
                    {"name": "write_file", "args": {"Path": json.dumps(note_path)}}
                ],
                "content": "Updated note.\n\nDecision needed: keep method A or switch to B?",
            },
        ])

        # Stop on normal completion must emit {"decision": "continue", "reason": ...}.
        stop1 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        })
        self.assertEqual(stop1.get("decision"), "continue")
        self.assertIn("calc.md", stop1.get("reason", ""))
        self.assertIn("missing.md", stop1.get("reason", ""))

        # Stop on continuationActive=True must NOT loop.
        stop2 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": True,
        })
        self.assertEqual(stop2, {})

        # Next user turn (step_index 5) must inject DECISION_CUE once.
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Update calc note",
            },
            {
                "step_index": 5,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:01:00Z",
                "content": "Keep method A.",
            },
        ])
        next_turn = run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 1,
            "initialNumSteps": 6,
            "lastUserInput": "Keep method A.",
        })
        steps = next_turn.get("injectSteps") or []
        self.assertEqual(len(steps), 1)
        self.assertIn("Decision needed:", steps[0]["systemMessage"]["systemMessage"])

        # Subsequent invocation in turn 5 must NOT re-inject DECISION_CUE.
        next_turn_inv2 = run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 2,
            "initialNumSteps": 6,
            "lastUserInput": "Keep method A.",
        })
        self.assertEqual(next_turn_inv2, {})

    def test_stop_ignores_user_canceled(self):
        stop = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "USER_CANCELED",
            "continuationActive": False,
        })
        self.assertEqual(stop, {})

    def test_background_wakeup_captures_background_worker_edits(self):
        # Turn 1 launches a background worker and finishes with no edits yet.
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Delegate script to Codex",
            }
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 1,
            "initialNumSteps": 1,
            "lastUserInput": "Delegate script to Codex",
        }), {})
        self.assertEqual(run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        }), {})

        # Background worker writes a file AFTER turn 1 stopped, before wakeup arrives.
        time.sleep(0.05)
        worker_file = os.path.join(self.topic, "code", "worker_calc.py")
        os.makedirs(os.path.dirname(worker_file), exist_ok=True)
        with open(worker_file, "w", encoding="utf-8") as fh:
            fh.write("print('ok')\n")

        # Background task notification wakes the session via SYSTEM_MESSAGE.
        time.sleep(0.05)
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Delegate script to Codex",
            },
            {
                "step_index": 4,
                "source": "SYSTEM",
                "type": "SYSTEM_MESSAGE",
                "created_at": "2026-12-07T10:01:00Z",
                "content": "[Message] Task finished with result: ok",
            },
        ])
        event = dict(conversationId=self.conv_id, cwd=self.topic, transcriptPath=self.transcript,
                     initialNumSteps=5, lastUserInput="Delegate script to Codex")
        first = run_hook("--pre-invocation", dict(event, invocationNum=0))
        self.assertIn("worker_calc.py", json.dumps(first))
        self.assertIn("ownership unknown", json.dumps(first))
        # A tool loop must retain the wakeup step, time and decision boundary.
        import tidy
        state_path = os.path.join(self.tmp.name, ".cache", "aitp", "turns",
                                  os.path.basename(tidy.state_file(self.conv_id)))
        with open(state_path) as stream:
            saved = json.load(stream)
        self.assertEqual(saved["since_step"], 0)
        self.assertEqual(run_hook("--pre-invocation", dict(event, invocationNum=1)), {})
        with open(state_path) as stream:
            self.assertEqual(json.load(stream), saved)
        self.assertEqual(run_hook("--stop", dict(event, terminationReason="NO_TOOL_CALL")), {})

    def test_disabled_does_no_work(self):
        import antigravity_hook as hook
        with patch.dict(os.environ, {"AITP_TIDY": "off"}), patch.object(hook, "emit"), \
                patch.object(hook, "latest_transcript_info") as scan, patch.object(hook.tidy, "save_state") as save:
            hook.handle_pre_invocation({})
            hook.handle_stop({})
            scan.assert_not_called()
            save.assert_not_called()

    def test_attempt_only_and_clean_edit(self):
        note = os.path.join(self.topic, "research.md")
        with open(note, "w") as stream:
            stream.write("[old](missing.md)")
        os.utime(note, (1000000, 1000000))
        event = dict(conversationId=self.conv_id, cwd=self.topic, transcriptPath=self.transcript)
        user = dict(type="USER_INPUT", step_index=0)
        self.write_transcript([user])
        run_hook("--pre-invocation", event)
        self.write_transcript([user, dict(type="PLANNER_RESPONSE", step_index=1, tool_calls=[
            dict(name="edit_file", args={"Path": note})])])
        self.assertEqual(run_hook("--stop", event), {})
        with open(note, "w") as stream:
            stream.write("Corrected.")
        self.assertEqual(run_hook("--stop", event), {})

    def test_extra_skip_dirs_env_skips_heavy_output_folder(self):
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Run sweep",
            }
        ])
        run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 1,
            "initialNumSteps": 1,
            "lastUserInput": "Run sweep",
        })
        time.sleep(0.05)
        heavy_file = os.path.join(self.topic, "wavefunctions", "wf_001.h5")
        os.makedirs(os.path.dirname(heavy_file), exist_ok=True)
        with open(heavy_file, "w", encoding="utf-8") as fh:
            fh.write("binary")
        stop = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        }, env={"AITP_TIDY_SKIP_DIRS": "wavefunctions"})
        self.assertEqual(stop, {})

    def test_stop_does_not_loop_when_continuation_active_is_false(self):
        note_path = os.path.join(self.topic, "notes", "loop_guard.md")
        os.makedirs(os.path.dirname(note_path), exist_ok=True)
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Update note",
            }
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 1,
            "lastUserInput": "Update note",
        }), {})

        time.sleep(0.05)
        with open(note_path, "w", encoding="utf-8") as fh:
            fh.write("[missing](broken.md)\n")
        with open(self.transcript, "a") as stream:
            stream.write(json.dumps(dict(type="PLANNER_RESPONSE", step_index=1, tool_calls=[
                dict(name="write_file", args={"Path": note_path})])) + "\n")

        stop1 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
            "fullyIdle": True,
        })
        self.assertEqual(stop1.get("decision"), "continue")
        self.assertIn("loop_guard.md", stop1.get("reason", ""))

        # Simulate Antigravity continuing into the check turn with Stop-hook
        # system message in transcript, then firing Stop with continuationActive=False.
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Update note",
            },
            {
                "step_index": 2,
                "source": "SYSTEM",
                "type": "SYSTEM_MESSAGE",
                "created_at": "2026-12-07T10:00:03Z",
                "content": "<SYSTEM_MESSAGE>\nStop hook blocked termination: AITP reply check\n</SYSTEM_MESSAGE>",
            },
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 3,
            "lastUserInput": "Update note",
        }), {})

        stop2 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
            "fullyIdle": True,
        })
        self.assertEqual(stop2, {})

    def test_stop_stays_silent_when_fully_idle_is_false(self):
        note_path = os.path.join(self.topic, "notes", "note1.md")
        worker_file = os.path.join(self.topic, "code", "worker_out.py")
        os.makedirs(os.path.dirname(note_path), exist_ok=True)
        os.makedirs(os.path.dirname(worker_file), exist_ok=True)

        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Start background job",
            }
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 1,
            "lastUserInput": "Start background job",
        }), {})

        time.sleep(0.05)
        with open(note_path, "w", encoding="utf-8") as fh:
            fh.write("[missing](broken.md)\n")

        # Turn stops while background task is still running -> must stay silent.
        stop1 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
            "fullyIdle": False,
        })
        self.assertEqual(stop1, {})

        time.sleep(0.05)
        with open(worker_file, "w", encoding="utf-8") as fh:
            fh.write("print('done')\n")

        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Start background job",
            },
            {"step_index": 1, "type": "PLANNER_RESPONSE",
             "tool_calls": [{"name": "write_file", "args": {"Path": note_path}}]},
            {
                "step_index": 4,
                "source": "SYSTEM",
                "type": "SYSTEM_MESSAGE",
                "created_at": "2026-12-07T10:01:00Z",
                "content": "[Message] Background task finished",
            },
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 5,
            "lastUserInput": "Start background job",
        }), {})

        stop2 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
            "fullyIdle": True,
        })
        self.assertEqual(stop2.get("decision"), "continue")
        self.assertIn("note1.md", stop2.get("reason", ""))
        self.assertNotIn("worker_out.py", stop2.get("reason", ""))

        stop3 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
            "fullyIdle": True,
        })
        self.assertEqual(stop3, {})

    def test_wakeup_does_not_re_report_checked_transcript_edits(self):
        outside = self.tmp.name
        first_note = os.path.join(self.topic, "notes", "first.md")
        second_note = os.path.join(self.topic, "notes", "second.md")
        os.makedirs(os.path.dirname(first_note), exist_ok=True)
        with open(first_note, "w", encoding="utf-8") as fh:
            fh.write("[first](missing.md)\n")

        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Write first note",
            },
            {
                "step_index": 1,
                "source": "MODEL",
                "type": "PLANNER_RESPONSE",
                "created_at": "2026-12-07T10:00:02Z",
                "tool_calls": [
                    {"name": "write_file", "args": {"Path": json.dumps(first_note)}}
                ],
                "content": "Wrote first note.",
            },
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 1,
            "lastUserInput": "Write first note",
        }), {})

        time.sleep(0.03)
        os.utime(first_note, None)
        stop1 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        })
        self.assertEqual(stop1.get("decision"), "continue")
        self.assertIn("first.md", stop1.get("reason", ""))

        # Architecture check continuation completes and persists stop_step=1.
        stop2 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        })
        self.assertEqual(stop2, {})

        # Later background wakeup with NO new edits must stay silent.
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Write first note",
            },
            {
                "step_index": 1,
                "source": "MODEL",
                "type": "PLANNER_RESPONSE",
                "created_at": "2026-12-07T10:00:02Z",
                "tool_calls": [
                    {"name": "write_file", "args": {"Path": json.dumps(first_note)}}
                ],
                "content": "Wrote first note.",
            },
            {
                "step_index": 4,
                "source": "SYSTEM",
                "type": "SYSTEM_MESSAGE",
                "created_at": "2026-12-07T10:01:00Z",
                "content": "[Message] Background wakeup",
            },
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 5,
            "lastUserInput": "Write first note",
        }), {})
        stop3 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        })
        self.assertEqual(stop3, {})

        # Subsequent wakeup that edits second.md must report ONLY second.md.
        with open(second_note, "w", encoding="utf-8") as fh:
            fh.write("[second](missing.md)\n")
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Write first note",
            },
            {
                "step_index": 1,
                "source": "MODEL",
                "type": "PLANNER_RESPONSE",
                "created_at": "2026-12-07T10:00:02Z",
                "tool_calls": [
                    {"name": "write_file", "args": {"Path": json.dumps(first_note)}}
                ],
                "content": "Wrote first note.",
            },
            {
                "step_index": 4,
                "source": "SYSTEM",
                "type": "SYSTEM_MESSAGE",
                "created_at": "2026-12-07T10:01:00Z",
                "content": "[Message] Background wakeup",
            },
            {
                "step_index": 6,
                "source": "SYSTEM",
                "type": "SYSTEM_MESSAGE",
                "created_at": "2026-12-07T10:02:00Z",
                "content": "[Message] Second wakeup",
            },
            {
                "step_index": 7,
                "source": "MODEL",
                "type": "PLANNER_RESPONSE",
                "created_at": "2026-12-07T10:02:02Z",
                "tool_calls": [
                    {"name": "write_file", "args": {"Path": json.dumps(second_note)}}
                ],
                "content": "Wrote second note.",
            },
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 7,
            "lastUserInput": "Write first note",
        }), {})
        time.sleep(0.03)
        os.utime(second_note, None)
        stop4 = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        })
        self.assertEqual(stop4.get("decision"), "continue")
        self.assertIn("second.md", stop4.get("reason", ""))
        self.assertNotIn("first.md", stop4.get("reason", ""))

    def test_decision_cue_waits_for_next_user_turn_across_background_wakeup(self):
        outside = self.tmp.name
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Should we keep A?",
            },
            {
                "step_index": 1,
                "source": "MODEL",
                "type": "PLANNER_RESPONSE",
                "created_at": "2026-12-07T10:00:02Z",
                "tool_calls": [],
                "content": "Options ready.\n\nDecision needed: keep method A or switch to B?",
            },
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 1,
            "lastUserInput": "Should we keep A?",
        }), {})
        self.assertEqual(run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        }), {})

        # Background wakeup must NOT consume DECISION_CUE before the user replies.
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Should we keep A?",
            },
            {
                "step_index": 1,
                "source": "MODEL",
                "type": "PLANNER_RESPONSE",
                "created_at": "2026-12-07T10:00:02Z",
                "tool_calls": [],
                "content": "Options ready.\n\nDecision needed: keep method A or switch to B?",
            },
            {
                "step_index": 4,
                "source": "SYSTEM",
                "type": "SYSTEM_MESSAGE",
                "created_at": "2026-12-07T10:01:00Z",
                "content": "[Message] Background task finished",
            },
        ])
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 5,
            "lastUserInput": "Should we keep A?",
        }), {})
        self.assertEqual(run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        }), {})

        # Next real USER_INPUT receives DECISION_CUE once.
        self.write_transcript([
            {
                "step_index": 0,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:00:00Z",
                "content": "Should we keep A?",
            },
            {
                "step_index": 6,
                "source": "USER_EXPLICIT",
                "type": "USER_INPUT",
                "created_at": "2026-12-07T10:02:00Z",
                "content": "Keep A.",
            },
        ])
        next_turn = run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": outside,
            "transcriptPath": self.transcript,
            "invocationNum": 0,
            "initialNumSteps": 7,
            "lastUserInput": "Keep A.",
        })
        steps = next_turn.get("injectSteps") or []
        self.assertEqual(len(steps), 1)
        self.assertIn("Decision needed:", steps[0]["systemMessage"]["systemMessage"])


if __name__ == "__main__":
    unittest.main()
