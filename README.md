### Mksl Reports

Custom tax reporting app for Sales and Purchase VAT reports, plus a place to keep the site's UI customizations (print formats, scripts, permissions...) so they can be moved to another system.

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch version-16
bench install-app mksl_reports
```

Installing the app does **not** apply any site's UI customizations. Those are imported separately, see [UI customizations (site fixtures)](#ui-customizations-site-fixtures).

### Reports

All three are on the **Mksl Reports** workspace, for the Accounts User and Accounts Manager roles.

| Report | What it shows |
|---|---|
| Mksl Sales Tax Report | VAT on sales |
| Mksl Purchase Tax Report | VAT on purchases |
| Mksl Withholding Tax Report | Tax withheld (TDS) from suppliers, or collected (TCS) from customers, per transaction |

**Mksl Withholding Tax Report** is adapted from csf_ke's "Withholding Tax" report. It has a different name because report names must be unique across all apps. It needs:

- **Tax Withholding Category** records, with the company's withholding account under *Accounts* and the rates under *Rates*. If a company has no withholding account, the report stops with "No Tax Withholding Accounts found".
- Filters: Company, Party Type (Supplier or Customer), Party (optional), From Date, To Date.
- The rate is taken from the category's rate period. If the date range covers more than one period, each row uses the rate valid on its own transaction date.
- It works on ERPNext versions that keep withholding details on the invoice and on newer ones that keep them in *Tax Withholding Entry*.

### UI customizations (site fixtures)

Changes made in the UI (custom fields, Customize Form changes, client and server scripts, print formats, letter heads, permissions) live only in the site's database. To reuse them on another system, they are exported as JSON files into this app and imported where needed.

#### Where the files are

```
mksl_reports/site_fixtures/<site>/     e.g. mksl_reports/site_fixtures/sahjanand/
```

These files are **not** in Frappe's normal `mksl_reports/fixtures/` folder, on purpose. Frappe imports every file in `fixtures/` on **every** site that has this app, at install and on every `bench migrate`, and overwrites what is there. Keeping them in `site_fixtures/<site>/` means they're only applied where you choose. `mksl_reports/fixtures/` is in `.gitignore`, so files left there by mistake can't reach other servers.

#### What is exported

The `fixtures` list in `mksl_reports/hooks.py` decides what gets exported. It takes only what a user made in the UI; records that ERPNext and HRMS created at install time (owned by `Administrator`) are left out.

| Type | What it covers | Current count (sahjanand) |
|---|---|---|
| Custom Field | Fields added to forms | 20 |
| Property Setter | Label, hidden, mandatory, default and order changes made in Customize Form | 189 |
| Client Script | Form JavaScript (Profit Calculation, Validate Min Price, Hide Naming Series) | 8 |
| Server Script | Python scripts (Document Naming, Validate Min Price, Limit no of Users) | 11 |
| Print Format | MSKL SINV, SO, DN, PINV, CCS, Delivery Note No Rate, New Sales Order- Without Prices | 7 |
| Letter Head | Company Letterhead, Company Letterhead - Grey | 2 |
| Custom DocPerm | Full permissions of Bank, Bank Account, Bank Account Type, Customer, Purchase Invoice, Sales Taxes and Charges Template | 59 |

Not included:

- **Permissions on eTims doctypes.** They belong with the mtl_tims app; importing them on a site without mtl_tims would fail.
- **Roles, Workflows, UI-built Reports and Notifications.** None exist yet. Ready-made entries are in the list, commented out; uncomment them when you create some.

#### Export (after any change in the UI)

Run from the bench folder:

```bash
bench --site sahjanand.local export-fixtures --app mksl_reports
rm -rf apps/mksl_reports/mksl_reports/site_fixtures/sahjanand
mv apps/mksl_reports/mksl_reports/fixtures apps/mksl_reports/mksl_reports/site_fixtures/sahjanand
```

Then commit and push the `site_fixtures/sahjanand/` folder. Always run all three commands together; never leave the files in `mksl_reports/fixtures/`.

For another client site, use its own folder name, for example `site_fixtures/clientb/`.

#### Import on another system

1. Install the app on the new site (see [Installation](#installation)).
2. Check what the customizations depend on; see [Before you import](#before-you-import).
3. Import, then clear the cache:

```bash
bench --site <new-site> import-doc apps/mksl_reports/mksl_reports/site_fixtures/sahjanand
bench --site <new-site> clear-cache
```

Importing **overwrites** records with the same name on the target site. Records it doesn't mention are left alone. Run it again any time to apply a newer export.

To import only one part, give a single file:

```bash
bench --site <new-site> import-doc apps/mksl_reports/mksl_reports/site_fixtures/sahjanand/print_format.json
```

#### Before you import

- **Linked data must exist.** Scripts and print formats refer to things by name: accounts (for example `VAT - SSL`), company, warehouses, naming series, letter heads. Create them on the target first, or edit the JSON to use the target's names.
- **Server Scripts are off by default.** Turn them on with `bench set-config -g server_script_enabled 1`, then restart.
- **Client-specific scripts.** "Limit no of Users" is a server script specific to this client. Delete it from `server_script.json` (or disable it after import) if it isn't wanted.
- **Permissions replace, they don't add.** Once a doctype has any Custom DocPerm rows, those rows *replace* its standard permissions. That's why each listed doctype is exported with all its rows. To include another doctype, change its permissions in Role Permission Manager, then add its name to the `Custom DocPerm` list in `hooks.py` and export again.
- **Letter head images.** The two letter heads are HTML only. A letter head that uses an uploaded image needs that file copied as well (`sites/<site>/public/files/`).

#### Moving everything instead (an exact copy of the site)

If the new system should be an exact copy, including all transactions, users and settings, use a full backup instead of fixtures:

```bash
bench --site sahjanand.local backup --with-files
# copy sites/sahjanand.local/private/backups/* to the new server, then there:
bench --site <new-site> restore <database.sql.gz> \
    --with-public-files <files.tar> --with-private-files <private-files.tar>
```

The new server needs the same apps installed, on the same versions.

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/mksl_reports
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

mit
