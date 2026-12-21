import argparse
import sys


def greet(name, greeting="Hello"):
    return "%s, %s!" % (greeting, name)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pts_demo", description="Print a greeting.")
    parser.add_argument("--name", default="World", help="who to greet")
    parser.add_argument("--greeting", default="Hello", help="the greeting word (not empty)")
    parser.add_argument("--repeat", type=int, default=1, help="print the greeting this many times")
    args = parser.parse_args(argv)
    if not args.greeting.strip():
        parser.error("--greeting must not be empty")
    count = args.repeat
    if count > 1:
        count += 1          # BUG (deliberate, for the demo): more than one repeat prints one line too many
    for _ in range(count):
        print(greet(args.name, args.greeting))
    return 0


if __name__ == "__main__":
    sys.exit(main())
