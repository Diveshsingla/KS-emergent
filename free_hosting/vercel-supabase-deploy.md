# ⚡ Vercel + Supabase Deployment (100% FREE)

## Step 1: Convert to Serverless Architecture

### Create Vercel Serverless Functions

**1. Create `api` directory structure:**
```
/api
  /service-inquiry.py
  /contact.py
  /inquiries.py
  /contacts.py
```

**2. Example `api/service-inquiry.py`:**
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
import json
from supabase import create_client, Client
import uuid
from datetime import datetime
from pydantic import BaseModel

# Supabase configuration
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_ANON_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ServiceInquiryCreate(BaseModel):
    name: str
    mobile: str
    email: str
    city: str
    state: str
    pincode: str
    service_category: str
    additional_field1: str = None
    additional_field2: str = None
    additional_field3: str = None

@app.post("/api/service-inquiry")
async def create_service_inquiry(inquiry: ServiceInquiryCreate):
    try:
        data = {
            "id": str(uuid.uuid4()),
            "name": inquiry.name,
            "mobile": inquiry.mobile,
            "email": inquiry.email,
            "city": inquiry.city,
            "state": inquiry.state,
            "pincode": inquiry.pincode,
            "service_category": inquiry.service_category,
            "additional_field1": inquiry.additional_field1,
            "additional_field2": inquiry.additional_field2,
            "additional_field3": inquiry.additional_field3,
            "timestamp": datetime.now().isoformat()
        }
        
        result = supabase.table("service_inquiries").insert(data).execute()
        return {"message": "Service inquiry created successfully", "data": result.data}
    except Exception as e:
        return {"error": str(e)}

# Export for Vercel
handler = app
```

**3. Create `requirements.txt`:**
```
fastapi==0.104.1
supabase==2.0.0
pydantic==2.5.0
python-multipart==0.0.6
```

**4. Create `vercel.json`:**
```json
{
  "functions": {
    "api/*.py": {
      "runtime": "python3.9"
    }
  },
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "/api/$1"
    },
    {
      "src": "/(.*)",
      "dest": "/frontend/build/$1"
    }
  ]
}
```

## Step 2: Setup Supabase Database

1. **Go to Supabase.com**
2. **Create free account**
3. **Create new project**
4. **Create tables:**

**SQL for service_inquiries table:**
```sql
CREATE TABLE service_inquiries (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  mobile TEXT NOT NULL,
  email TEXT NOT NULL,
  city TEXT NOT NULL,
  state TEXT NOT NULL,
  pincode TEXT NOT NULL,
  service_category TEXT NOT NULL,
  additional_field1 TEXT,
  additional_field2 TEXT,
  additional_field3 TEXT,
  timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

**SQL for contacts table:**
```sql
CREATE TABLE contacts (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT NOT NULL,
  message TEXT NOT NULL,
  timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

## Step 3: Deploy to Vercel

1. **Go to Vercel.com**
2. **Sign up with GitHub**
3. **Import project**
4. **Configure:**
   - **Framework Preset**: Other
   - **Build Command**: `cd frontend && yarn install && yarn build`
   - **Output Directory**: `frontend/build`

## Step 4: Environment Variables

**In Vercel dashboard:**
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
REACT_APP_BACKEND_URL=https://your-app.vercel.app
```

## Step 5: Update Frontend API Calls

**Update React frontend:**
```javascript
// Instead of /api/service-inquiry
// Use https://your-app.vercel.app/api/service-inquiry

const API_BASE = process.env.REACT_APP_BACKEND_URL;

const response = await axios.post(`${API_BASE}/api/service-inquiry`, formData);
```

## Step 6: Custom Domain

1. **In Vercel dashboard** → Settings → Domains
2. **Add your domain**
3. **Update DNS** with CNAME
4. **SSL automatic**

## Benefits:
✅ **100% FREE forever**
✅ **Unlimited bandwidth**
✅ **Global CDN**
✅ **Automatic scaling**
✅ **Custom domain**
✅ **Real-time database**

## Limitations:
⚠️ **Serverless functions** (cold starts)
⚠️ **Need to restructure backend**
⚠️ **Supabase 500MB limit** (free tier)