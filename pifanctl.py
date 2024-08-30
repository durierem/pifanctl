#!/usr/bin/env python3

import sys

import pifanctl
import pifanctl.profile as profile

def main() -> int:
    fan = pifanctl.Fan(18)
    fan.profile = profile.Medium()
    fan.auto()
    return 0

if __name__ == "__main__":
    sys.exit(main())
