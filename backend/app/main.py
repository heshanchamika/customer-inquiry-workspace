from fastapi import FastAPI

app = FastAPI(
   title="Customer Inquiry Workspace Server",
   description="Customer Inquiry Workspace API",
   version="1.0.0",
)

@app.get("/")
def root():
   return {
      "success": True,
      "message": "Welcome to Customer Inquiry Workspace Server",
   }

@app.get("/health")
def health_check():
   return {
      "success": True,
      "message": "Customer Inquiry Workspace Server is Running !",
   }