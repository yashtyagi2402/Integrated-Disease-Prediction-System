import sys
import os
import urllib.parse

# Add root project path to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.app.services.recommendation_service import recommendation_service

def test_dehradun_neurology():
    print(f"\n--- Testing Dehradun Neurologists ---")
    docs = recommendation_service.get_doctors_recommendation(disease_focus="Stroke", location="Dehradun")
    for i, d in enumerate(docs):
        print(f"{i+1}. Name: {d['doctor_name']}")
        print(f"   Spec: {d['specialization']}")
        print(f"   Loc: {d['location']}")
        print(f"   Maps URL: {d['maps_url']}")

if __name__ == "__main__":
    test_dehradun_neurology()
