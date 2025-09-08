from src import python


def test_hello(capsys):
    python.hello()
    captured = capsys.readouterr()
    assert "Hello from Python!" in captured.out
