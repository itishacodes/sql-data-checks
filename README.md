# SQL Data Checks

Finds common data problems with SQL, using Python and SQLite. No packages to install.

| Check | Finds | SQL idea |
|---|---|---|
| duplicate_emails | same email in different letter case | GROUP BY, HAVING |
| missing_customer_details | blank or NULL name or email | NULL handling |
| orphan_orders | orders with no matching customer | LEFT JOIN |
| invalid_amounts | missing, zero or negative amounts | filtering |
| unknown_status | misspelled or missing status | NOT IN and NULL |

## Run
    python3 -m unittest -v     # tests
    python3 checks.py          # checks the sample data

The sample data contains deliberate errors, so `checks.py` reports failures and exits with code 1.
`python3 checks.py path/to.db` opens a database read-only; it needs the same tables and columns.

## Limitations
A small learning project on sample data. In a real database, constraints should also prevent bad rows.
