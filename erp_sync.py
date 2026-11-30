import requests
import pandas as pd
import json
from database_manager import DatabaseManager

def sync_to_erp():
    db = DatabaseManager()
    db.create_sync_logs_table()
    
    # 1. Get the verified AI data from our SQL database
    conn = db.get_connection()
    df_ai = pd.read_sql("SELECT * FROM real_ai_analysis", conn)
    conn.close()
    
    if df_ai.empty:
        print("❌ No data to sync. Run the pipeline first.")
        return

    # Convert the Pandas DataFrame into a list of dictionaries (JSON format)
    payload = df_ai.to_dict(orient="records")
    
    # 2. The Fake External ERP API URL (httpbin simply echoes back what we send)
    erp_url = "https://httpbin.org/post"
    
    print(f"🚀 Attempting to sync {len(payload)} books to the ERP system...")
    
    # 3. Send the POST request with a timeout guardrail (10 seconds)
    try:
        headers = {"Content-Type": "application/json", "Authorization": "Bearer mock-token-123"}
        response = requests.post(erp_url, json=payload, headers=headers, timeout=10)
        
        # Check if the server returned a success status code (200 OK)
        if response.status_code == 200:
            print("✅ ERP Sync Successful!")
            db.log_sync_result("SUCCESS", f"Synced {len(payload)} books.")
        else:
            print(f"⚠️ ERP responded with an error code: {response.status_code}")
            db.log_sync_result("FAILED", f"Status Code: {response.status_code}")
            
    except requests.exceptions.Timeout:
        print("🚨 Timeout Error: The ERP server took too long to respond.")
        db.log_sync_result("FAILED", "Timeout Error")
        
    except requests.exceptions.RequestException as e:
        print(f"🚨 Network Error: {e}")
        db.log_sync_result("FAILED", str(e))

if __name__ == "__main__":
    sync_to_erp()