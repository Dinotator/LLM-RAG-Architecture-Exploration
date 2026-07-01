
# FastAPI | First Steps
This repository will be used to store and experiment with different API implementations using Python and Fast API. 

# Objective 
This aims to explore the capabilities of APIs and how they can be used to create applications.

Follow these steps to run the server in a local environment and test it.

# 1. Clone the repository URL
```bash
git clone <repository-url>
cd 01-FastAPI-Basics
```

# 2. Create the virtual environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On MacOS/Linux:
source venv/bin/activate
```

# 3. Install the dependencies
```bash
pip install fastapi uvicorn
```

# 4. Run the server
```bash
uvicorn main:app --reload
```

# 5. Open the browser and check the API docs
```bash
http://localhost:8000/docs
```

# API Documentation
FastAPI automatically generates interactive API documentation based on the OpenAPI standard. Once the server is running, open your browser and navigate to:

* Swagger UI (Interactive API tests): http://localhost:8000/docs
* ReDoc (Alternative layout): http://localhost:8000/redoc


