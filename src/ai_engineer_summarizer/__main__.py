"""Allow running `python -m ai_engineer_summarizer`."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
