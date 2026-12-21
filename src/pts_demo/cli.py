import argparse
import sys


def greet(name):
    return "Hello, %s!" % name


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pts_demo", description="Print a greeting.")
    parser.add_argument("--name", default="World", help="who to greet")
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
