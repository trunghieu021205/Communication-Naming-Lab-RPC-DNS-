# RPC and DNS naming lab

`DNSZone` stores and resolves typed A, NS, and CNAME records, normalizing case and trailing dots. The TCP RPC demonstration uses newline-delimited JSON, dispatches an `add` method, and returns a JSON result or explicit request error.

Run `python lab.py` for the query/call trace. Install pytest using `python -m pip install -r requirements.txt` and run `python -m pytest -q`.
