# Data Ingestion with AI

This project is a lightweight demonstration of how Generative AI can be used to automate the often tedious process of data ingestion, specifically focusing on **semantic schema mapping**. 

## What This Project Does

Data engineers frequently face the problem of ingesting data from multiple different sources (vendors, partners, legacy systems) where the columns mean the same thing but have different headers. For example, one system might use `Client_ID` and another might use `CID`, but they both represent a `customer_id`.

Traditionally, engineers would have to manually inspect each incoming file and write hard-coded `if/else` statements or exact dictionary mappings to standardize the data.

**This script automates that process using Google's Gemini AI:**
1. **Reads Samples:** It reads just the first row of headers from incoming CSV files.
2. **AI Discovery:** It passes those headers to a Gemini AI model (`gemini-2.5-flash`), alongside a "Gold Standard Schema" (the target format your database requires).
3. **Semantic Mapping:** The AI understands the linguistic meaning of the columns and dynamically generates a JSON translation dictionary (e.g., mapping `"Product Category"` to `"category"`).
4. **Transformation:** The script uses that AI-generated dictionary to rename the columns of the full dataset.
5. **Integration:** Finally, it takes datasets with wildly different original structures, standardizes them, and merges them into a single, clean `gold_dataset.csv` file ready for downstream analytics.

## How AI is Transforming Data Engineering Tasks

This script highlights a major shift in data engineering: moving from **deterministic pipelines** to **semantic/probabilistic pipelines**.

Here's how AI is changing the landscape:

* **Handling Brittle Pipelines:** Traditional ETL (Extract, Transform, Load) pipelines break the moment an upstream vendor changes a column name from `AccountNum` to `Account_Num`. AI agents can understand the semantic intent and adapt on the fly without breaking the pipeline.
* **Reducing Boilerplate Code:** Instead of writing hundreds of lines of mapping logic for every new data source, engineers can write a single, generic ingest agent that figures out the mapping for *any* source dynamically.
* **Automated Data Quality:** Beyond just schema mapping, AI can be used in data engineering to automatically detect outliers, impute missing values intelligently, and standardize formatting (like extracting dates from messy string fields) using natural language instructions.
* **Faster Onboarding:** Onboarding a new data vendor drops from days of manual data wrangling to seconds of AI inference.

## Prerequisites

To run this script, you will need:
- Python 3
- `pandas` library
- `google-genai` SDK

```bash
pip install pandas google-genai
```

## Usage

1. **API Key:** Open `data_ingession.py` and replace `"YOUR_GEMINI_API_KEY"` on line 6 with your actual Google Gemini API key.
2. **Data:** Ensure your incoming CSV files are placed within the `Dataset/` directory.
3. **Run:** Execute the script:
   ```bash
   python data_ingession.py
   ```
4. **Output:** The script will print the AI's detected mappings and output a unified `Dataset/gold_dataset.csv` file containing the standardized records.
