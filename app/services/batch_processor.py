import json
from pathlib import Path

from app.services.request_processor import process_request

def process_batch(input_file: str, output_file: str):
    
    #Load business requests
    with open(input_file, "r", encoding="utf-8") as file:
        requests = json.load(file)
        
    results = []
    failed_requests = []
    
    #Process each request
    for request in requests:
        
        request_id = request["request_id"]
        
        print(f"\n Processing Request ID: {request_id}")
        try:
            result = process_request(request["request_text"])
            result["request_id"] = request["request_id"]
            results.append(result)
            print(f"Request {request_id} processes successfully.")
            
        except Exception as e:
            print(f"Request{request_id} failed: {e}")
            
            failed_requests.append({
                "request_id":request_id,
                "error": str(e)
            })
        
    #Step3 : Create output directory
    Path(output_file).parent.mkdir(
        parents=True,
        exist_ok = True
        )
    
    #Step 4: Save Successful results
    with open(output_file, "w", encoding ="utf-8") as file:
        json.dump(results,file,indent=4)
        
    # step 5: Display processing report
        
    print("\n==================BATCH PROCESSING REPORT==================")
    print(f"Total requests processed: {len(results)}")
    print(f"Successfully processed: {len(results)}")
    print(f"failed requests: {len(failed_requests)}")
    print(f"\nResults saved to : {output_file}")
    
    if failed_requests:
        print("\n Failed Request Details:")
        print(json.dumps(failed_requests, indent=4))
    
if __name__ == "__main__":
        
    process_batch(
            "data/sample_requests.json",
            "data/processed_requests.json"
        
        )
    