# Azure Olympics Data Analytics

![Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square) ![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=flat-square&logo=databricks&logoColor=white) ![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=white) ![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square)

I worked on this project to explore how the Azure data services fit together. The idea is to bring five Olympics datasets into a data lake, transform them with Spark and make the results available for SQL analysis and reporting.

## Architecture

```mermaid
flowchart TD
    A[Olympics CSV files] --> B[Azure Data Factory]
    B --> C[ADLS raw folder]
    C --> D[Databricks batch notebook]
    U[Unity Catalog external locations] -.-> D
    D --> E[ADLS transformed folder]
    E --> F[Synapse serverless SQL]
    F --> G[Power BI reporting design]
```

## Data

| File | Contents |
|---|---|
| athletes.csv | Athletes and disciplines |
| coaches.csv | Coaches and teams |
| entriesgender.csv | Female and male entries by discipline |
| medals.csv | Country medal counts |
| teams.csv | Teams and events |

The source CSVs are not bundled. See [data instructions](data/README.md).

## How the pipeline works

I use ADF copy activities to land each CSV in the raw folder without changing it. The Databricks notebook reads the five files, casts gender entry counts to integers, and writes the datasets into separate transformed folders. I also calculate gold medal rankings and the female and male share of entries by discipline.

I use a single output partition for these small files to keep the output simple. For larger datasets I would avoid forcing a single partition and use Parquet or Delta instead of CSV.

Unity Catalog external locations provide a way to govern access to the lake without embedding storage credentials in the notebook.

## Running the project

1. Follow the [Azure setup guide](docs/setup.md).
2. Land the five CSV files in ADLS.
3. Import and run [the Databricks notebook](notebooks/01_transform.py), supplying the storage account and container.
4. Adapt and run [Synapse queries](sql/analytics.sql) in a serverless SQL pool.
5. Connect Power BI to Synapse and build the report described in the setup guide.

The batch notebook is included as a runnable code example. The ADF and Power BI components are setup designs, not deployable exports. The Synapse queries are examples; the cloud workflow has not been revalidated.

## What I would improve next

- Replace inferred schemas with explicit source contracts.
- Add validation for missing files, null counts and inconsistent entry totals.
- Use Delta tables and incremental ingestion if the source starts receiving updates.
- Orchestrate the notebook after successful ADF ingestion.

## Learning references

- [Azure Olympics project walkthrough](https://www.youtube.com/watch?v=IaA9YNlg5hM)
- [Additional walkthrough](https://www.youtube.com/watch?v=nW0ffUW2vw4)
