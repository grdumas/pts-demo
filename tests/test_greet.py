from pts_demo.cli import greet, main


def test_greet_uses_the_name():
    assert greet("Ada") == "Hello, Ada!"


def test_default_name_is_world(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out == "Hello, World!\n"
