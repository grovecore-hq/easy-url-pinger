from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_bcdf8d():
    raw = [" ledger ", "bravo\n", "  ", "pulse"]
    assert process_data(raw) == ["ledger", "bravo", "pulse"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
