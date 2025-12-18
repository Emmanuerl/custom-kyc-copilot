from flask import Flask,request
import os
import json
from google import genai
from google.cloud import firestore
from time import time

firestore_database_name="kyc-copilot"
gemini_model_code="gemini-3-flash-preview"

client = genai.Client(vertexai=True)
db = firestore.Client(database=firestore_database_name)


prompt = """
    You are a KYC Identity Verification Agent.
    Analyze this image of an ID card.

    Tasks:
    1. EXTRACT the Full Name, Date of Birth, ID Expiry Date, and ID Number.
    2. ANALYZE for risks:
       - Is the ID expired? (Current Date: Dec 2025).
       - Is the person clearly under 18 based on the DOB?
       - Does the ID look clearly fake, altered, or blurry?

    Output JSON ONLY:
    {
        "extracted_data": {
            "full_name": "...",
            "dob": "YYYY-MM-DD",
            "expiry_date": "YYYY-MM-DD",
            "id_number": "...",
            "country": "..."
        },
        "risk_analysis": {
            "is_expired": boolean,
            "is_underage": boolean,
            "alteration_signs": boolean,
            "risk_score": "LOW" | "HIGH",
            "reason": "..."
        }
    }
    """

app = Flask(__name__)

@app.route('/',methods=['POST',"GET"])
def review():
    data=request.get_json(silent=True)
   
    bucket = data.get("bucket")
    name = data.get("name")
    content_type = data.get("contentType", "image/jpeg")

    if "image" not in content_type:
        print("ERROR: cannot review this file. stopping...")
        return
    if not bucket or not name:
        print("ERROR: bucket and name must be provided. stopping...")
    
    gcs_uri=f"gs://{bucket}/{name}"
    image_part = genai.types.Part.from_uri(file_uri=gcs_uri, mime_type=content_type)

    try:
        # We pass both the image and the text prompt
        response = client.models.generate_content(model=gemini_model_code,contents=[image_part, prompt])
        
        # Clean response text
        text_response = response.text.replace("```json", "").replace("```", "").strip()
        result_json = json.loads(text_response)
    except Exception as e:
        print(f"ERROR: AI Processing Failed: {e}")
        return
    
     # 5. Save to Firestore
    # use the file name + timestamp to ensure uniqueness
    doc_id = f"{name.replace(' ','')}-{time()}"
    
    db.collection("kyc_document_reviews").document(str(doc_id)).set({
        "image_uri": gcs_uri,
        "analysis_result": result_json,
        "processed_at": firestore.SERVER_TIMESTAMP
    })

    return 'Done processing!'


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))


