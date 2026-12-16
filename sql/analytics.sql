-- Synapse serverless SQL examples. Replace <storage-account> and grant storage access.
SELECT TeamCountry, Gold
FROM OPENROWSET(BULK 'https://<storage-account>.dfs.core.windows.net/olympics-data/transformed/medals/*.csv', FORMAT='CSV', PARSER_VERSION='2.0', HEADER_ROW=TRUE)
WITH (TeamCountry varchar(200), Gold int) AS medals
ORDER BY Gold DESC;

SELECT Discipline, Female, Male, Total,
       CAST(Female AS float)/NULLIF(Total,0) AS female_share,
       CAST(Male AS float)/NULLIF(Total,0) AS male_share
FROM OPENROWSET(BULK 'https://<storage-account>.dfs.core.windows.net/olympics-data/transformed/entriesgender/*.csv', FORMAT='CSV', PARSER_VERSION='2.0', HEADER_ROW=TRUE)
WITH (Discipline varchar(200), Female int, Male int, Total int) AS entries;
