from swynex_calc.cli import main


def test_cli_success(capsys):
    assert main(["12", "+", "30"]) == 0
    assert capsys.readouterr().out.strip() == "42.0"


def test_cli_divide_by_zero():
    assert main(["1", "/", "0"]) == 1


def test_cli_bad_usage():
    assert main(["1", "+"]) == 2


def test_cli_version():
    assert main(["--version"]) == 0
