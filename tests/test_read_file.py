import os


def test_read_file_parsing(tmp_path):
    d = tmp_path / "subdir"
    d.mkdir()
    p = d / "test_metrics.csv"
    p.write_text("title,ctr,retention_rate\nTest Eminem,18.5,35\nTest Clickbit,19.4,40\nTest Ogogog,77.33,42\n")

    from services.read_file import ReadFile
    reader = ReadFile([str(p)])
    metrics = list(reader.get_all_metrics())

    assert len(metrics) == 3
    assert metrics[0].title == "Test Eminem"
    assert metrics[0].ctr == 18.5
