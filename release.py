#!/usr/bin/env python3
"""Build release artifacts for GitHub Releases."""
from subprocess import check_call


def main():
    check_call(['python', '-m', 'build'])


if __name__ == '__main__':
    main()
