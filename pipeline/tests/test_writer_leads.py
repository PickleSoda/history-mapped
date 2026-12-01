"""Summary-only batches (`pipeline.writer leads-*`)."""
import json

from click.testing import CliRunner


def _batch(out, name, rows, written=False):
    (out / name).mkdir()
    (out / name / "plan.json").write_text(json.dumps(rows))
    if written:
        (out / name / "texts.jsonl").write_text("{}\n")


def _row(i):
    return {"id": f"id-{i}", "name": f"Name {i}", "qid": f"Q{i}", "type": "person",
            "start_year": "1900", "end_year": "1950", "band": "2"}


def test_plan_from_batches_takes_unwritten_batches_in_list_order(tmp_path, monkeypatch):
    from pipeline.writer import leads
    from pipeline.writer.__main__ import cli

    monkeypatch.setattr(leads, "OUT", tmp_path)
    _batch(tmp_path, "b2c-0002", [_row(3), _row(4)])
    _batch(tmp_path, "b2c-0001", [_row(1), _row(2)], written=True)
    _batch(tmp_path, "b2b-0007", [_row(5), _row(3)])
    listing = tmp_path / "ranked.batches"
    listing.write_text("b2c-0002\nb2c-0001\nb2b-0007\n")

    res = CliRunner().invoke(cli, ["leads-plan", "--prefix", "lx", "--size", "2", "--from-batches", str(listing)])

    assert res.exit_code == 0, res.output
    assert (tmp_path / "lx.batches").read_text().split() == ["lx-0001", "lx-0002"]
    first = json.loads((tmp_path / "lx-0001" / "leads-plan.json").read_text())
    second = json.loads((tmp_path / "lx-0002" / "leads-plan.json").read_text())
    # the written batch is left out, a repeated id is planned once, rank order is kept
    assert [r["id"] for r in first + second] == ["id-3", "id-4", "id-5"]
    assert set(first[0]) == {"id", "name", "qid", "type", "start_year", "end_year"}
