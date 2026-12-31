#!/bin/bash
# run_job.sh
# Task 5 - Driver of the MapReduce job (Hadoop Streaming)
# This command configures and submits the job: it sets the Mapper and Reducer
# scripts, the input and output paths in HDFS and the number of reducers.

# remove the old output folder if it exists (Hadoop needs a new output folder)
hdfs dfs -rm -r -f /user/cloudera/crime_project/output

hadoop jar /usr/lib/hadoop-mapreduce/hadoop-streaming.jar \
  -D mapreduce.job.name="LA Crime Count" \
  -D mapreduce.job.reduces=1 \
  -files mapper.py,reducer.py \
  -mapper "python mapper.py" \
  -combiner "python reducer.py" \
  -reducer "python reducer.py" \
  -input /user/cloudera/crime_project/input/crime_clean.tsv \
  -output /user/cloudera/crime_project/output
