import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("ledger", Path(__file__).resolve().parents[1] / "ledger.py")
ledger = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ledger)


def test_playlist_prefix():
    assert ledger.is_claude_playlist("Claude Code tips")
    assert ledger.is_claude_playlist("  claude: design")
    assert ledger.is_claude_playlist("CLAUDE")
    assert not ledger.is_claude_playlist("My Claude list")
    assert not ledger.is_claude_playlist("Design")
    assert ledger.is_claude_playlist("Design refs", prefix="Design")


def test_pending_skips_done_and_skipped(tmp_path):
    p = tmp_path / "l.jsonl"
    ledger.record(p, "a", "done", title="A")
    ledger.record(p, "b", "skipped", note="music")
    assert ledger.pending(ledger.load(p), ["a", "b", "c", "c"]) == ["c"]


def test_failed_retried_until_limit_and_redo_resets(tmp_path):
    p = tmp_path / "l.jsonl"
    for _ in range(2):
        ledger.record(p, "x", "failed", note="no transcript")
    assert ledger.pending(ledger.load(p), ["x"]) == ["x"]
    ledger.record(p, "x", "failed")
    assert ledger.pending(ledger.load(p), ["x"]) == []
    ledger.record(p, "x", "redo")
    assert ledger.pending(ledger.load(p), ["x"]) == ["x"]


def test_newest_line_wins(tmp_path):
    p = tmp_path / "l.jsonl"
    ledger.record(p, "v", "done")
    ledger.record(p, "v", "redo")
    assert ledger.pending(ledger.load(p), ["v"]) == ["v"]
    ledger.record(p, "v", "done")
    assert ledger.pending(ledger.load(p), ["v"]) == []


def test_missing_ledger_means_all_pending(tmp_path):
    assert ledger.pending(ledger.load(tmp_path / "none.jsonl"), ["a"]) == ["a"]


def test_cli_roundtrip(tmp_path, capsys):
    p, ids = tmp_path / "l.jsonl", tmp_path / "ids.txt"
    ids.write_text("a\nb\n")
    ledger.main(["record", str(p), "--id", "a", "--status", "done", "--playlist", "Claude design"])
    ledger.main(["pending", str(p), str(ids)])
    assert capsys.readouterr().out.split() == ["b"]
