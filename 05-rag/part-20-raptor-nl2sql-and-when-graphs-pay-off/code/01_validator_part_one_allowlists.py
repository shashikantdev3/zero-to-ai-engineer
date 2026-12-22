"""Zero to AI Engineer · RAG and Vector Search · Part 20 of 26
Slide: Validator part one: allowlists
Run: python 01_validator_part_one_allowlists.py
"""
# Corrected after the video. The part README says what changed and why.
# Needs: pip install sqlglot
# (checked on 22 December 2026: it runs once the package is installed)
import sqlglot
from sqlglot import exp

# Defence in depth only. The read-only
# role and row-level security are the
# real enforcement.
# Run with: SET statement_timeout = '5s';
VIEWS = {("reporting", "v_leave_requests"),
         ("reporting", "v_headcount")}
FUNCS = (exp.Count, exp.Sum, exp.Avg,
         exp.Min, exp.Max, exp.Coalesce,
         exp.Cast, exp.TimestampTrunc,
         exp.Connector)  # AND, OR
