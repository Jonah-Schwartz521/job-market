"""Shared HTTP session for every fetcher.

Sends an identifying User-Agent so board owners can see who is calling
and how to reach me. Set JOBMARKET_CONTACT (e.g. a school email) on the
server to add a contact address; the repo URL is always included.
"""

import os

import requests

_contact = os.environ.get("JOBMARKET_CONTACT", "").strip()
USER_AGENT = (
    "job-market/1.0 (CU Boulder student research; "
    "+https://github.com/Jonah-Schwartz521/job-market"
    + (f"; {_contact}" if _contact else "")
    + ")"
)

SESSION = requests.Session()
SESSION.headers.update({"User-Agent": USER_AGENT})
