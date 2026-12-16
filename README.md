# Cybersecurity Log Analytics and Threat Classification

## Project Overview

Cybersecurity Log Analytics and Threat Classification is a Big Data Analytics project that processes network traffic records to study malicious activities and identify different traffic patterns using Big Data technologies and Machine Learning algorithms.

The project uses Apache Hadoop for distributed storage and MapReduce processing, Apache Mahout for K-Means clustering, and Python Scikit-learn for Random Forest classification.

The main objective is to analyze network traffic data, classify potential threats, and group similar network activities for cybersecurity analysis.

## Objectives

- Process large-scale cybersecurity network traffic data.
- Store and manage data using Hadoop Distributed File System (HDFS).
- Perform threat frequency analysis using Hadoop MapReduce.
- Classify network traffic using Random Forest.
- Group similar traffic patterns using K-Means clustering.
- Explore the identification of unusual network traffic patterns.

## Dataset

**Dataset:** CIC-IDS Collection

The dataset contains network traffic records collected from cybersecurity intrusion detection datasets.

| Description | Details |
|---|---|
| File format | Parquet |
| Original records | 9,167,581 |
| Total columns | 59 |
| File size | Approximately 979 MB |
| Target column | ClassLabel |

### Selected Threat Categories

- Benign
- DDoS
- DoS
- Botnet
- Bruteforce
- Infiltration
- Webattack
- Portscan

### Dataset Sampling

A representative periodic sample was extracted from the original dataset for model experimentation.

- Sample size: 99,648 records
- Features selected: 5 numerical features
- Target: ClassLabel

The original dataset was not processed in full for the reported model experiments.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and machine learning |
| Apache Hadoop | Big Data processing |
| HDFS | Distributed data storage |
| Hadoop MapReduce | Threat frequency aggregation |
| Apache Mahout 0.13.0 | K-Means clustering |
| Scikit-learn | Random Forest classification |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| PyArrow | Parquet file processing |
| Java | Mahout SequenceFile conversion |

## Project Architecture

```text
             CIC-IDS Collection
             (Parquet Dataset)
                     |
                     v
             Data Preprocessing
                     |
                     v
                    HDFS
                     |
          +----------+----------+
          |                     |
          v                     v
     Hadoop MapReduce      Sample Extraction
          |                     |
          v                     v
   Threat Frequency       Feature Selection
     Aggregation                |
                                v
                       +--------+--------+
                       |                 |
                       v                 v
                 Random Forest       K-Means
                 Classification     Clustering
                       |                 |
                       v                 v
                 Threat Classes    Four Clusters
                       |                 |
                       +--------+--------+
                                |
                                v
                         Result Analysis
```

## Implementation Workflow

### 1. Dataset Preprocessing

- Loaded the CIC-IDS Parquet dataset using PyArrow and Pandas.
- Selected relevant network traffic features.
- Extracted a representative sample of 99,648 records.
- Prepared numerical features for machine learning.

### 2. HDFS Storage

Uploaded the original dataset and sample data into Hadoop Distributed File System.

Important HDFS paths:

```text
/cybersecurity/cic-collection.parquet
/cybersecurity/input/sample.csv
```

### 3. Hadoop MapReduce

Implemented a Python Mapper and Reducer using Hadoop Streaming.

**Mapper:**
- Reads network traffic records.
- Extracts the `ClassLabel`.
- Emits each threat category with a count of 1.

**Reducer:**
- Groups records by threat category.
- Calculates the total number of records in each category.

**MapReduce Output:**

| Threat Category | Records |
|---|---:|
| Benign | 78,060 |
| DDoS | 13,410 |
| DoS | 4,384 |
| Botnet | 1,588 |
| Bruteforce | 1,128 |
| Infiltration | 1,021 |
| Portscan | 24 |
| Webattack | 33 |
| **Total** | **99,648** |

### 4. Random Forest Classification

Implemented a Random Forest classifier using Scikit-learn.

**Selected Features:**
1. Flow Duration
2. Total Fwd Packets
3. Total Backward Packets
4. Flow Bytes/s
5. SYN Flag Count

**Model Configuration:**
- Algorithm: Random Forest Classifier
- Number of estimators: 100
- Train-test split: 80:20
- Class weighting: balanced_subsample
- Random state: 42

**Performance Results:**

| Metric | Result |
|---|---:|
| Accuracy | 95.99% |
| Macro F1-score | 0.65 |
| Weighted F1-score | 0.96 |

The model achieved high overall accuracy. However, performance on minority attack categories was weaker because of class imbalance in the dataset.

### 5. K-Means Clustering Using Apache Mahout

Implemented K-Means clustering using Apache Mahout 0.13.0.

**Preprocessing:**
- Selected five numerical features.
- Replaced infinite values and handled missing values.
- Applied log transformation using `log1p`.
- Standardized the numerical features.

**Model Configuration:**

| Parameter | Value |
|---|---|
| Algorithm | K-Means |
| Number of clusters | 4 |
| Maximum iterations | 10 |
| Distance measure | Squared Euclidean |
| Execution method | MapReduce |
| Convergence delta | 0.5 |

The prepared numerical records were converted into Hadoop SequenceFile format using Java and Mahout's `VectorWritable` and `DenseVector` classes.

**Cluster Distribution:**

| Cluster | Number of Records | Percentage |
|---|---:|---:|
| Cluster 1 | 33,917 | 34.04% |
| Cluster 2 | 25,268 | 25.36% |
| Cluster 3 | 20,820 | 20.89% |
| Cluster 4 | 19,643 | 19.71% |
| **Total** | **99,648** | **100%** |

K-Means groups similar network traffic records based on numerical feature similarity. The clusters do not directly represent benign or malicious categories.

## Project Results Summary

| Component | Result |
|---|---|
| Original dataset | 9,167,581 records |
| Dataset columns | 59 |
| Experimental sample | 99,648 records |
| MapReduce | Successfully aggregated 8 threat categories |
| Random Forest | 95.99% accuracy |
| K-Means | Four clusters generated |

## Project Structure

```text
Cybersecurity-Log-Analytics/
│
├── data/
│   ├── sample.csv
│   └── kmeans_scaled.csv
│
├── mapper/
│   └── threat_mapper.py
│
├── reducer/
│   └── threat_reducer.py
│
├── extract_data.py
├── extract_sample.py
├── prepare_kmeans.py
├── random_forest.py
├── KMeansDataConverter.java
├── README.md
└── .gitignore
```

Generated model files and large datasets may be kept outside the Git repository.

## Requirements

- Ubuntu/Linux
- Java 11
- Apache Hadoop 3.3.6
- Apache Mahout 0.13.0
- Python 3
- Python libraries:
  - pandas
  - numpy
  - scikit-learn
  - pyarrow

## Execution

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Cybersecurity-Log-Analytics
```

### 2. Create a Python Virtual Environment

```bash
python3 -m venv cic-env
source cic-env/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install pandas numpy scikit-learn pyarrow
```

### 4. Start Hadoop

```bash
start-dfs.sh
```

Verify Hadoop processes:

```bash
jps
```

### 5. Run MapReduce

```bash
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar \
-files mapper/threat_mapper.py,reducer/threat_reducer.py \
-mapper "python3 threat_mapper.py" \
-reducer "python3 threat_reducer.py" \
-input /cybersecurity/input/sample.csv \
-output /cybersecurity/output/threat_counts
```

### 6. Run Random Forest

```bash
python random_forest.py
```

### 7. Prepare K-Means Input

```bash
python prepare_kmeans.py
```

Compile the Java converter using Hadoop and Mahout libraries, then execute it to create the SequenceFile in HDFS.

### 8. Run Mahout K-Means

```bash
$MAHOUT_HOME/bin/mahout kmeans \
--input /cybersecurity/kmeans/input \
--output /cybersecurity/kmeans/output \
--clusters /cybersecurity/kmeans/clusters \
--numClusters 4 \
--maxIter 10 \
--distanceMeasure org.apache.mahout.common.distance.SquaredEuclideanDistanceMeasure \
--convergenceDelta 0.5 \
--method mapreduce \
--clustering \
--overwrite
```

### 9. View Cluster Results

```bash
$MAHOUT_HOME/bin/mahout clusterdump \
--input /cybersecurity/kmeans/output/clusters-2-final \
--pointsDir /cybersecurity/kmeans/output/clusteredPoints \
--outputFormat TEXT \
--samplePoints 5
```

## Limitations

- Model experiments were performed on a representative sample rather than all original records.
- The dataset has significant class imbalance.
- Random Forest has lower performance for some minority attack categories.
- K-Means clusters require additional analysis before assigning cybersecurity threat meanings.
- The clustering run used Hadoop's LocalJobRunner; it was not a multi-node distributed execution.

## Future Enhancements

- Improve classification of minority attack categories.
- Experiment with additional network traffic features.
- Evaluate anomaly detection using cluster distances.
- Compare additional classification algorithms.
- Explore distributed execution on a multi-node Hadoop cluster.
- Develop a dashboard for visualizing threat analysis results.

## Conclusion

This project demonstrates an end-to-end Big Data Analytics workflow for cybersecurity log analysis by combining Hadoop HDFS, MapReduce, Apache Mahout, and Machine Learning.

It provided practical experience in large-scale data preprocessing, distributed storage, MapReduce programming, supervised classification, and unsupervised clustering.

---

**Project Domain:** Big Data Analytics | Cybersecurity | Machine Learning

**Developed as part of an academic Big Data Analytics project.**
