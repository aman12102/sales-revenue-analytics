# UAT test cases
Technical checks run by script on 25 Dec 2026. No business user has signed off.

| ID | Requirement | Check | Result |
|---|---|---|---|
| T1 | R1, R2 | Excel region revenue matches SQL (Reconciliation sheet, LibreOffice) | Pass, 4/4 regions |
| T2 | R1 | PostgreSQL checks for non-positive sales or cost and invalid discount | Pass, 0 rows |
| T3 | R3 | Monthly trend returns all 24 months in PostgreSQL | Pass |
| T4 | R4 | Below-average margin products listed | Pass: Cabinet, Laptop, Phone |
| T5 | R1 | XLOOKUP on the Lookup sheet (Excel 2021 or Microsoft 365) | Not run |
| T6 | R1-R4 | Power BI dashboard totals match SQL | Not run (dashboard not built) |
