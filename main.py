import re
import sys
import argparse


def check_token(token):
    if not re.match("^[A-Za-z0-9]*$", token):
        print("Error: Invalid character in token")
        sys.exit(1)
    else:
        print("Token is clean")


def main():
    parser = argparse.ArgumentParser(description="Token Sanitizer CLI")
    parser.add_argument("token", type=str, help="The token")

    args = parser.parse_args()

    token = args.token

    check_token(token)


if __name__ == "__main__":
    main()
