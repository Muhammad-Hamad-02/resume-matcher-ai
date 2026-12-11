from matcher.data_gen import generate

FILES = ["candidates.jsonl", "jobs.jsonl", "outcomes.jsonl"]


def test_same_seed_gives_identical_files(tmp_path):
    generate(tmp_path / "run1", seed=42)
    generate(tmp_path / "run2", seed=42)
    for name in FILES:
        assert (tmp_path / "run1" / name).read_bytes() == (tmp_path / "run2" / name).read_bytes()


def test_row_counts(tmp_path):
    assert generate(tmp_path) == {"candidates": 300, "jobs": 60, "outcomes": 1200}