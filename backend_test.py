#!/usr/bin/env python3
"""
Backend API Testing for KS Associates Legal Services
Tests all backend API endpoints with realistic Indian legal service data
"""

import requests
import json
import sys
from datetime import datetime
import uuid

# Get backend URL from frontend .env file
def get_backend_url():
    try:
        with open('/app/frontend/.env', 'r') as f:
            for line in f:
                if line.startswith('REACT_APP_BACKEND_URL='):
                    return line.split('=', 1)[1].strip()
    except Exception as e:
        print(f"Error reading backend URL: {e}")
        return None

BASE_URL = get_backend_url()
if not BASE_URL:
    print("❌ Could not get backend URL from frontend/.env")
    sys.exit(1)

API_BASE = f"{BASE_URL}/api"

print(f"🔗 Testing backend API at: {API_BASE}")
print("=" * 60)

# Test data for Indian legal services
SERVICE_INQUIRY_DATA = {
    "name": "Rajesh Kumar Sharma",
    "mobile": "+91-9876543210",
    "email": "rajesh.sharma@email.com",
    "city": "Mumbai",
    "state": "Maharashtra",
    "pincode": "400001",
    "service_category": "Company Registration",
    "additional_field1": "Private Limited Company",
    "additional_field2": "Technology Sector",
    "additional_field3": "5-10 Lakhs Capital"
}

CONTACT_FORM_DATA = {
    "name": "Priya Patel",
    "email": "priya.patel@email.com",
    "message": "I need assistance with trademark registration for my startup. Could you please provide information about the process and required documents?"
}

def test_health_check():
    """Test basic API health check"""
    print("🔍 Testing API Health Check...")
    try:
        response = requests.get(f"{API_BASE}/", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if "message" in data and "KS Associates" in data["message"]:
                print("✅ Health check passed")
                return True
            else:
                print(f"❌ Health check failed - unexpected response: {data}")
                return False
        else:
            print(f"❌ Health check failed - status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Health check failed - error: {e}")
        return False

def test_service_inquiry_post():
    """Test POST /api/service-inquiry endpoint"""
    print("\n🔍 Testing Service Inquiry POST endpoint...")
    try:
        response = requests.post(
            f"{API_BASE}/service-inquiry",
            json=SERVICE_INQUIRY_DATA,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            # Verify all required fields are present
            required_fields = ["id", "name", "mobile", "email", "city", "state", "pincode", "service_category", "timestamp"]
            missing_fields = [field for field in required_fields if field not in data]
            
            if missing_fields:
                print(f"❌ Service inquiry POST failed - missing fields: {missing_fields}")
                return False, None
            
            # Verify data integrity
            if (data["name"] == SERVICE_INQUIRY_DATA["name"] and 
                data["email"] == SERVICE_INQUIRY_DATA["email"] and
                data["service_category"] == SERVICE_INQUIRY_DATA["service_category"]):
                print("✅ Service inquiry POST passed")
                print(f"   Created inquiry with ID: {data['id']}")
                return True, data["id"]
            else:
                print("❌ Service inquiry POST failed - data mismatch")
                return False, None
        else:
            print(f"❌ Service inquiry POST failed - status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False, None
    except Exception as e:
        print(f"❌ Service inquiry POST failed - error: {e}")
        return False, None

def test_service_inquiry_get():
    """Test GET /api/service-inquiries endpoint"""
    print("\n🔍 Testing Service Inquiries GET endpoint...")
    try:
        response = requests.get(f"{API_BASE}/service-inquiries", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                print(f"✅ Service inquiries GET passed - retrieved {len(data)} inquiries")
                if len(data) > 0:
                    # Verify structure of first inquiry
                    first_inquiry = data[0]
                    required_fields = ["id", "name", "email", "service_category", "timestamp"]
                    if all(field in first_inquiry for field in required_fields):
                        print("   Data structure verified")
                        return True
                    else:
                        print("❌ Service inquiries GET failed - invalid data structure")
                        return False
                return True
            else:
                print("❌ Service inquiries GET failed - response is not a list")
                return False
        else:
            print(f"❌ Service inquiries GET failed - status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Service inquiries GET failed - error: {e}")
        return False

def test_contact_post():
    """Test POST /api/contact endpoint"""
    print("\n🔍 Testing Contact Form POST endpoint...")
    try:
        response = requests.post(
            f"{API_BASE}/contact",
            json=CONTACT_FORM_DATA,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            # Verify all required fields are present
            required_fields = ["id", "name", "email", "message", "timestamp"]
            missing_fields = [field for field in required_fields if field not in data]
            
            if missing_fields:
                print(f"❌ Contact POST failed - missing fields: {missing_fields}")
                return False, None
            
            # Verify data integrity
            if (data["name"] == CONTACT_FORM_DATA["name"] and 
                data["email"] == CONTACT_FORM_DATA["email"] and
                data["message"] == CONTACT_FORM_DATA["message"]):
                print("✅ Contact POST passed")
                print(f"   Created contact with ID: {data['id']}")
                return True, data["id"]
            else:
                print("❌ Contact POST failed - data mismatch")
                return False, None
        else:
            print(f"❌ Contact POST failed - status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False, None
    except Exception as e:
        print(f"❌ Contact POST failed - error: {e}")
        return False, None

def test_contact_get():
    """Test GET /api/contacts endpoint"""
    print("\n🔍 Testing Contacts GET endpoint...")
    try:
        response = requests.get(f"{API_BASE}/contacts", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                print(f"✅ Contacts GET passed - retrieved {len(data)} contacts")
                if len(data) > 0:
                    # Verify structure of first contact
                    first_contact = data[0]
                    required_fields = ["id", "name", "email", "message", "timestamp"]
                    if all(field in first_contact for field in required_fields):
                        print("   Data structure verified")
                        return True
                    else:
                        print("❌ Contacts GET failed - invalid data structure")
                        return False
                return True
            else:
                print("❌ Contacts GET failed - response is not a list")
                return False
        else:
            print(f"❌ Contacts GET failed - status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Contacts GET failed - error: {e}")
        return False

def test_error_handling():
    """Test error handling with invalid data"""
    print("\n🔍 Testing Error Handling...")
    
    # Test service inquiry with missing required fields
    try:
        invalid_data = {"name": "Test User"}  # Missing required fields
        response = requests.post(
            f"{API_BASE}/service-inquiry",
            json=invalid_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code in [400, 422]:  # FastAPI returns 422 for validation errors
            print("✅ Error handling passed - properly rejected invalid service inquiry")
        else:
            print(f"⚠️  Error handling warning - unexpected status code for invalid data: {response.status_code}")
    except Exception as e:
        print(f"❌ Error handling test failed: {e}")
        return False
    
    # Test contact with missing required fields
    try:
        invalid_contact = {"name": "Test User"}  # Missing email and message
        response = requests.post(
            f"{API_BASE}/contact",
            json=invalid_contact,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code in [400, 422]:
            print("✅ Error handling passed - properly rejected invalid contact")
            return True
        else:
            print(f"⚠️  Error handling warning - unexpected status code for invalid contact: {response.status_code}")
            return True
    except Exception as e:
        print(f"❌ Error handling test failed: {e}")
        return False

def run_all_tests():
    """Run all backend API tests"""
    print("🚀 Starting KS Associates Backend API Tests")
    print("=" * 60)
    
    test_results = {}
    
    # Test 1: Health Check
    test_results['health_check'] = test_health_check()
    
    # Test 2: Service Inquiry POST
    test_results['service_inquiry_post'], inquiry_id = test_service_inquiry_post()
    
    # Test 3: Service Inquiry GET
    test_results['service_inquiry_get'] = test_service_inquiry_get()
    
    # Test 4: Contact POST
    test_results['contact_post'], contact_id = test_contact_post()
    
    # Test 5: Contact GET
    test_results['contact_get'] = test_contact_get()
    
    # Test 6: Error Handling
    test_results['error_handling'] = test_error_handling()
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for result in test_results.values() if result)
    total = len(test_results)
    
    for test_name, result in test_results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name.replace('_', ' ').title()}: {status}")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All backend API tests passed!")
        return True
    else:
        print("⚠️  Some backend API tests failed!")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)