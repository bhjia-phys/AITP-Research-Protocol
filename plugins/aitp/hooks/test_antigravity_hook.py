#!/usr/bin/env python3
"""Unit tests for Antigravity AITP hook adapter and transcript parsing."""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest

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
            fh.write("result = 42\n")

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
        self.assertIn("waiting on the researcher", stop1.get("reason", ""))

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
        self.assertEqual(run_hook("--pre-invocation", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "invocationNum": 1,
            "initialNumSteps": 5,
            "lastUserInput": "Delegate script to Codex",
        }), {})

        # Stop on wakeup turn must detect worker_calc.py written while idle.
        stop = run_hook("--stop", {
            "conversationId": self.conv_id,
            "cwd": self.topic,
            "transcriptPath": self.transcript,
            "terminationReason": "NO_TOOL_CALL",
            "continuationActive": False,
        })
        self.assertEqual(stop.get("decision"), "continue")
        self.assertIn("worker_calc.py", stop.get("reason", ""))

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


if __name__ == "__main__":
    unittest.main()
