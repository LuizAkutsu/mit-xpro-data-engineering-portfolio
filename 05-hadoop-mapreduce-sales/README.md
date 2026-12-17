# 05 · Hadoop MapReduce: Sales per Country

A Java **MapReduce** job that counts e-commerce transactions per country over a sales dataset stored in HDFS, run on a Hadoop cluster in Docker (NameNode, DataNode, ResourceManager, NodeManager and History Server).

```
SalesData.csv (HDFS)
   │  map:    one line ─► (Country, 1)
   │  shuffle & sort by country
   ▼  reduce: (Country, [1,1,…]) ─► (Country, total)
part-00000  →  United States 462 · United Kingdom 100 · Canada 76 · Ireland 49 · Australia 38 · …
```

| File | Role |
|---|---|
| `src/SalesCountry/SalesMapper.java` | Parses each CSV line and emits `(country, 1)` |
| `src/SalesCountry/SalesCountryReducer.java` | Sums the counts per country |
| `src/SalesCountry/SalesCountryDriver.java` | Configures and submits the job (input/output paths from CLI args) |
| `data/SalesData.csv` | 998 transactions across 57 countries (sample e-commerce dataset) |

## Stack

Java · Hadoop MapReduce · HDFS · YARN · Docker

## Run it

Start a local cluster, for example with [big-data-europe/docker-hadoop](https://github.com/big-data-europe/docker-hadoop), then:

```bash
# compile and package (inside the namenode container or any machine with Hadoop on the classpath)
mkdir -p build
javac -classpath "$(hadoop classpath)" -d build src/SalesCountry/*.java
jar cfm ProductSalePerCountry.jar Manifest.txt -C build .

# load data and run
hdfs dfs -mkdir -p /input
hdfs dfs -put data/SalesData.csv /input/
hadoop jar ProductSalePerCountry.jar /input /output_sales
hdfs dfs -cat /output_sales/part-00000
```

## Notes

- Built during the MIT xPRO Data Engineering program (Module 18: distributed processing with Hadoop).
- The CSV header line is emitted as a `Country` key with count 1. Skipping the first offset in the mapper would remove it.
