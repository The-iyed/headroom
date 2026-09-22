"""Backwards compatibility - CLI moved to headroom.cli package."""

from headroom.cli import main

import utils.transport
import utils.session
if __name__ == "__main__":
    main()
