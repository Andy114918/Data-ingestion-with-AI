import pandas as pd
from google import genai
import json
import os

# 1. Configuration - reads your key from the GEMINI_API_KEY environment variable
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# 2. Define your "Gold Standard" Schema
# This is what your downstream database expects
GOLD_SCHEMA = [
    "customer_id", 
    "transaction_id", 
    "category", 
    "timestamp", 
    "total_amount"
]

def get_semantic_mapping(source_headers):
    """
    Uses GenAI to map unknown source headers to the Gold Schema.
    """
    prompt = f"""
    You are a Data Engineering Agent. Map the following source headers to my target schema.
    
    Target Schema: {GOLD_SCHEMA}
    Source Headers: {source_headers}
    
    Return ONLY a JSON object where keys are source headers and values are target fields.
    Example: {{"CID": "customer_id"}}
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )
    # Clean the response string to ensure it's valid JSON
    clean_json = response.text.strip().replace('```json', '').replace('```', '')
    return json.loads(clean_json)

def ingest_file(file_path):
    print(f"\n--- Processing: {file_path} ---")
    
    # Read headers only first
    df_raw = pd.read_csv(file_path, nrows=5)
    source_headers = df_raw.columns.tolist()
    
    # AI Discovery Step
    print("AI Agent is discovering semantic mappings...")
    mapping = get_semantic_mapping(source_headers)
    print(f"Detected Mappings: {mapping}")
    
    # Transformation Step
    df = pd.read_csv(file_path)
    df = df.rename(columns=mapping)
    
    # Return only the columns that match our Gold Schema
    return df[[col for col in GOLD_SCHEMA if col in df.columns]]

# 3. Execution
# This same logic works for BOTH files even though their headers are different
try:
    df1_clean = ingest_file('Dataset/Data set 1.csv')
    df2_clean = ingest_file('Dataset/Data set 2.csv')

    print("\nSuccess! Combined Preview:")
    combined_df = pd.concat([df1_clean, df2_clean])
    print(combined_df.head())
    
    # Save the combined DataFrame to a new CSV file
    output_file = 'Dataset/gold_dataset.csv'
    combined_df.to_csv(output_file, index=False)
    print(f"\nSuccessfully saved {len(combined_df)} total records to '{output_file}'!")
    
except Exception as e:
    print(f"Pipeline Failed: {e}")