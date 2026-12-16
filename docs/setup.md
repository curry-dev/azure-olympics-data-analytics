# Azure setup

## Storage and ingestion

Create a resource group, an HNS-enabled storage account and an `olympics-data` container with `raw` and `transformed` folders. Create an ADF instance and an ADLS linked service using managed identity. Grant the identity Storage Blob Data Contributor on the required storage scope. For each of the five CSV files, configure a source dataset and an ADLS sink dataset with the matching filename. Use a binary copy if the source is already CSV and no parsing is needed. Run the copy activities and check the files exist before running the notebook.

## Databricks

Create a workspace and Unity Catalog-enabled compute. Assign a metastore in the same region. Create an Azure Databricks access connector with managed identity, grant storage access, and create a Unity Catalog storage credential backed by that connector. Create external locations for raw and transformed paths. Grant the notebook user READ FILES on raw and WRITE FILES and READ FILES on transformed as needed. Avoid overlapping external locations and avoid putting secrets in code. Import the notebook and supply the storage account and container widgets.

## Synapse and Power BI

Create a Synapse workspace and use its serverless SQL endpoint. Grant the querying identity appropriate storage read access. Run the sample queries after replacing the storage placeholder and checking column headers. For a persistent reporting layer, create views over these queries in a user database. Connect Power BI to the serverless endpoint and build a country gold-medal bar chart and a gender participation chart by discipline. No PBIX file is included.

## Orchestration improvement

Add a Databricks notebook activity after successful completion of the ADF copy activities. Pass storage parameters and configure failure alerts. This is a proposed extension rather than an exported pipeline.
