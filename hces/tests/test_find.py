from hces import find as F


def write(tmp_path):
    (tmp_path / "refs").mkdir()
    (tmp_path / "refs" / "billing.md").write_text(
        "# Billing\n\n## Refunds\n\nCustomers get money back within 30 days.\n\n"
        "## Invoices\n\nInvoices go out on the first of the month.\n", encoding="utf-8")
    (tmp_path / "refs" / "voice.md").write_text(
        "# Voice\n\n## Tone\n\n<!-- keywords: chargeback -->\nStay calm with angry customers.\n", encoding="utf-8")
    (tmp_path / "output").mkdir()
    (tmp_path / "output" / "draft.md").write_text("# Draft\n\nrefunds refunds refunds\n", encoding="utf-8")


def test_find_ranks_the_matching_section_first_and_skips_output(tmp_path):
    write(tmp_path)
    hits = F.search(F.load(tmp_path), "how many days for a refund?")
    assert hits[0][1]["id"] == "refs/billing.md#Refunds"
    assert not any(s["id"].startswith("output/") for _, s in hits)


def test_keywords_comment_adds_a_word_the_text_does_not_use(tmp_path):
    write(tmp_path)
    hits = F.search(F.load(tmp_path), "customer filed a chargeback")
    assert hits[0][1]["id"] == "refs/voice.md#Tone"


def test_no_shared_word_returns_nothing(tmp_path):
    write(tmp_path)
    assert F.search(F.load(tmp_path), "zebra xylophone") == []


def test_describe_skips_fences_and_falls_back_to_a_table_row():
    assert F.describe("## A\n```\ncode\n```\nFirst line here.\n") == "First line here."
    assert F.describe("## A\n| Col | Why |\n|---|---|\n| `x.md` | because |\n") == "x.md / because"
