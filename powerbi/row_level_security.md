# Row-Level Security (set up in Power BI)
1. Modeling > Manage roles > create a role for each region, for example `North`.
2. On `dim_region`, enter the DAX filter: `[region] = "North"`
3. Check it with Modeling > View as.
4. After publishing, add users to each role in the Power BI Service (dataset > Security).

Not yet applied or tested.
