---
title: Import a CSV into Audiences
description: Import people or companies into Clay Audiences, update records with a new CSV, and troubleshoot missing updates or company links.
---

# Import a CSV into Audiences

Import a CSV directly into **All People** or **All Companies**. Each CSV import runs once. To add fields or correct values later, run a new import with an updated file. A workspace Admin adds and configures import sources. See [Audiences roles and permissions](audiences.md#roles-and-permissions).

## Import a CSV file

1. Open **All People** or **All Companies**, go to **Sources** → **Add source**, and select **CSV file**. If the page opens on **Get started with Audiences**, use **Browse all sources** to find **CSV file**.
2. Name the import, select **People** or **Companies**, and upload the CSV.
3. Set **Unique identifier** to a CSV column that identifies each record, such as email for people or domain for companies. Audiences uses the values in this column to decide which rows update existing records and which create new ones.
4. For a people import, you can use **Company association** to link people to companies. In the **Company ID** picker, select the column in your People CSV that holds the identifier values from the company import. For example, if you used `External Company ID` as the **Unique identifier** in the Companies CSV, supply those same values here. The Clay company ID shown on a company record won't match this mapping.
5. Map the remaining columns to Audience fields. Use **Auto-map** to suggest mappings based on column names or **Add mapping** to set them manually.
6. Click **Import**.

**Tip:** When importing companies, map the identifier column to a regular Audience field as well. Clay uses the **Unique identifier** for matching and does not display or export it as its own field. Mapping the column to a regular field lets you look up the value on each company record for future people imports.

## Update records with a CSV re-import

1. Prepare a CSV with the same identifier column and values for the records you want to update, plus the columns you want to add or correct.
2. Follow [Import a CSV file](#import-a-csv-file) to create a new import. Select the same record type (**People** or **Companies**) and map the same **Unique identifier** column as before.
3. Map the new or corrected columns, then click **Import**.

Audiences matches identifier values across CSV imports in your workspace. Matching rows update existing records. Unmatched rows create new records. If two CSV imports supply different values for the same field, the latest CSV value takes precedence among CSV imports. Other sources can still take precedence over CSV. See [Source priority](audiences.md#entity-resolution-and-deduplication).

Each upload remains listed under **Sources** as a separate import. Existing CSV source entries cannot be edited, renamed, disconnected, or deleted through the Sources tab. To remove the records from a bad import, see [Clean up records from an import](audiences.md#i-accidentally-imported-records-with-bad-or-missing-data--how-do-i-clean-up-my-audiences).

## Troubleshoot CSV imports

### A person is not linked to their company

Clay processes company links in the background on a 15-minute cycle. A correctly mapped person can take up to about 25 minutes to appear on the company's **People** tab. If the person is still missing, check the **Company ID** mapping.

1. Look up the company's **Unique identifier** value in the original Companies CSV or in the regular Audience field you mapped it to.
2. Put that exact value in the column you map to **Company ID** in the People CSV.
3. [Re-import the People CSV](#update-records-with-a-csv-re-import) using the same person identifiers as before. Wait up to about 25 minutes, then refresh the company's **People** tab.

If an earlier import linked the person to the wrong company, contact Clay support to remove that link. Re-importing with a different company value does not remove an existing link.

### A re-import skipped archived records

Leave records active when you re-import to update them. When a CSV row matches an archived record, Audiences skips the row. The import does not update or restore that record or create a duplicate.

1. Open **Archived** in the Audiences sidebar.
2. Select **Restore** for the records you want to update.
3. [Re-import the CSV](#update-records-with-a-csv-re-import) with the same identifiers.

### Imported records appear in the wrong segment

CSV records go into **All People** or **All Companies** and appear in every segment whose filters they match. To show records from a particular upload, filter the segment on **Sources** and select the CSV import by name. See [how to filter an uploaded list into a segment](audiences.md#why-did-my-uploaded-list-show-up-in-the-wrong-segment-or-in-every-segment).
