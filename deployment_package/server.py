from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime, timezone

# Load environment variables
load_dotenv()

# MongoDB connection
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'ksassociates')]

# Create the main app without a prefix
app = FastAPI(title="KS Associates Legal Services API", version="1.0.0")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Define Models
class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

class ServiceInquiry(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    mobile: str
    email: str
    city: str
    state: str
    pincode: str
    service_category: str
    additional_field1: Optional[str] = None
    additional_field2: Optional[str] = None
    additional_field3: Optional[str] = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ServiceInquiryCreate(BaseModel):
    name: str
    mobile: str
    email: str
    city: str
    state: str
    pincode: str
    service_category: str
    additional_field1: Optional[str] = None
    additional_field2: Optional[str] = None
    additional_field3: Optional[str] = None

class ContactForm(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    message: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class ContactFormCreate(BaseModel):
    name: str
    email: str
    message: str

# Helper function to prepare data for MongoDB
def prepare_for_mongo(data):
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, datetime):
                data[key] = value.isoformat()
    return data

# Add routes to the router
@api_router.get("/")
async def root():
    return {"message": "KS Associates - Legal Services API", "status": "running"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    prepared_data = prepare_for_mongo(status_obj.dict())
    _ = await db.status_checks.insert_one(prepared_data)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]

@api_router.post("/service-inquiry", response_model=ServiceInquiry)
async def create_service_inquiry(inquiry: ServiceInquiryCreate):
    try:
        inquiry_dict = inquiry.dict()
        inquiry_obj = ServiceInquiry(**inquiry_dict)
        prepared_data = prepare_for_mongo(inquiry_obj.dict())
        result = await db.service_inquiries.insert_one(prepared_data)
        return inquiry_obj
    except Exception as e:
        logging.error(f"Error creating service inquiry: {e}")
        raise HTTPException(status_code=500, detail="Failed to create service inquiry")

@api_router.get("/service-inquiries", response_model=List[ServiceInquiry])
async def get_service_inquiries():
    try:
        inquiries = await db.service_inquiries.find().to_list(1000)
        return [ServiceInquiry(**inquiry) for inquiry in inquiries]
    except Exception as e:
        logging.error(f"Error fetching service inquiries: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch service inquiries")

@api_router.post("/contact", response_model=ContactForm)
async def create_contact(contact: ContactFormCreate):
    try:
        contact_dict = contact.dict()
        contact_obj = ContactForm(**contact_dict)
        prepared_data = prepare_for_mongo(contact_obj.dict())
        result = await db.contacts.insert_one(prepared_data)
        return contact_obj
    except Exception as e:
        logging.error(f"Error creating contact: {e}")
        raise HTTPException(status_code=500, detail="Failed to create contact")

@api_router.get("/contacts", response_model=List[ContactForm])
async def get_contacts():
    try:
        contacts = await db.contacts.find().to_list(1000)
        return [ContactForm(**contact) for contact in contacts]
    except Exception as e:
        logging.error(f"Error fetching contacts: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch contacts")

# Include the router in the main app
app.include_router(api_router)

# CORS middleware for production
cors_origins = os.environ.get('CORS_ORIGINS', '*').split(',')
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("startup")
async def startup_event():
    logger.info("KS Associates Legal Services API started")

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
    logger.info("Database connection closed")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)