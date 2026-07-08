
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from .utils import read_document
from .extractor import extract_fields
from .validator import validate_fields
from .router import route_claim
import json 
from django.http import JsonResponse
import os

def upload_document(request):

    if request.method == "POST":

        uploaded_file = request.FILES["document"]

        fs = FileSystemStorage(location="media/uploads")

        filename = fs.save(uploaded_file.name, uploaded_file)

        file_path = "media/uploads/" + filename

        extracted_text = read_document(file_path)
        fields = extract_fields(extracted_text)
        missing_fields = validate_fields(fields)
        result = route_claim(fields, missing_fields)
        output = {
            "extractedFields": fields,
            "missingFields": missing_fields,
            "recommendedRoute": result["route"],
            "reasoning": result["reason"]
        }

        json_output = json.dumps(output, indent=4) 

        return render(request,
                      "claims/upload.html",
                      {
                          "success": "File Uploaded Successfully",
                          "filename": filename,
                          "text": extracted_text,
                          "fields": fields,
                          "missing": missing_fields,
                         "route": result["route"],
                        "reason": result["reason"],
                        "json_output": json_output,
                        
                      })

    return render(request, "claims/upload.html")

def claim_api(request):

    sample = {
        "message": "Upload a document through the web interface to generate claim results."
    }

    return JsonResponse(sample)