# Los Angeles Crime Data Analysis Using Hadoop MapReduce

Mini project for **Programming for Big Data (COMP 20045)**, Fall 2026.

This project uses Hadoop MapReduce (Hadoop Streaming with Python) on the Cloudera QuickStart VM to count the crimes in the **Los Angeles Crime Data 2020–2023** dataset (852,950 records) by:

- LAPD area (`area_name`)
- crime type (`crime_description`)

## Dataset
Asaniczka. (2024). *Los Angeles crime data 2020–2023* [Data set]. Kaggle. https://www.kaggle.com/datasets/asaniczka/crimes-in-los-angeles-2020-2023

## Files
| File | Description |
|---|---|
| `prepare_data.py` | Reads the original CSV with the csv module (values contain commas) and writes a clean tab-separated file with `area_name` and `crime_description`. |
| `mapper.py` | Mapper (class `CrimeMapper`): emits `AREA:<area> 1` and `CRIME:<crime> 1` for each record. |
| `reducer.py` | Reducer (class `CrimeReducer`): sums the counts of each key. Also used as the Combiner. |
| `run_job.sh` | Driver: submits the Hadoop Streaming job with the input/output paths in HDFS. |

## How to run
```bash
python prepare_data.py Crime_Data_from_2020_to_Present.csv crime_clean.tsv
hdfs dfs -mkdir -p /user/cloudera/crime_project/input
hdfs dfs -put crime_clean.tsv /user/cloudera/crime_project/input/
chmod +x mapper.py reducer.py run_job.sh
bash run_job.sh
hdfs dfs -cat /user/cloudera/crime_project/output/part-00000
```
