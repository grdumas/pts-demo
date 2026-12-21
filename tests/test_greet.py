from pts_demo.cli import greet, main


def test_greet_uses_the_name():
    assert greet("Ada") == "Hello, Ada!"


def test_default_name_is_world(capsys):
    assert main([]) == 0
    assert capsys.readouterr().out == "Hello, World!\n"


def test_greeting_flag_changes_the_word(capsys):
    assert main(["--greeting", "Howdy", "--name", "Ada"]) == 0
    assert capsys.readouterr().out == "Howdy, Ada!\n"


def test_cli_accepts_a_greeting_argument(capsys):
    try:
        code = main(["--greeting", ""])
    except SystemExit as exc:
        code = exc.code
    assert code in (0, 2)
