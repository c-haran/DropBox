# Simplified DropBox

A simplified Dropbox-like application built with Django (Python) backend and React frontend. Users can upload, download, and manage files through a web interface.

Clone the repository to your local machine:

## Tech Stack

- **Backend**: Django (Python) with Django REST Framework
- **Frontend**: React with Material UI
- **Database**: PostgreSQL
- **File Storage**: AWS S3 (optional) or Local Storage

## Prerequisites

- Python 3.8 or higher
- Node.js and npm
- PostgreSQL (via Docker recommended)
- Docker (optional, for PostgreSQL)

## Quick Start

### Starting the Backend (Django)

1. Navigate to the server directory:
```bash
cd server
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

4. Install Python dependencies:
```bash
pip install -r requirements.txt
```

5. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Update the values in `.env` with your configuration

6. Start PostgreSQL using Docker (recommended):
```bash
docker-compose up -d
```

   Or set up PostgreSQL locally and update the database settings in `.env`.

7. Run database migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

8. Create a superuser (optional, for admin panel):
```bash
python manage.py createsuperuser
```

9. Start the Django development server:
```bash
python manage.py runserver
```

The backend will run on [http://localhost:8000](http://localhost:8000)

### Starting the Frontend (React)

1. Navigate to the client directory:
```bash
cd client
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will run on [http://localhost:3000](http://localhost:3000)

### Using Quick Start Scripts

Alternatively, you can use the provided batch scripts:

**Windows:**
- Backend: Double-click `server/start_backend.bat`
- Frontend: Double-click `client/start_frontend.bat`

## Environment Variables

Create a `.env` file in the `server` directory with the following variables:

### Required
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
NODE_ENV=development
PORT=8000
DB_NAME=dropbox_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
API_URL=http://localhost:3000
```

### Optional (for AWS S3)
To enable AWS S3 cloud storage, add the following variables. If not provided, files will be stored locally:
```env
AWS_ACCESS_KEY_ID=your-aws-access-key-id
AWS_SECRET_ACCESS_KEY=your-aws-secret-access-key
AWS_REGION=us-east-1
AWS_S3_BUCKET_NAME=your-bucket-name
```

## API Endpoints

The backend provides the following RESTful APIs:

### Get File List
- **URL**: `GET /getList`
- **Response**: List of all files with metadata

### Upload File
- **URL**: `POST /upload`
- **Content-Type**: `multipart/form-data`
- **Body**: 
  - `file`: The file to upload
  - `user`: (optional) User name

### Download File
- **URL**: `GET /download/<fileName>`
- **Response**: File download

## Features

- ✅ Upload files (txt, jpg, png, json, pdf, doc, docx)
- ✅ Download files
- ✅ List all uploaded files
- ✅ File type validation
- ✅ File size limit (50MB)
- ✅ AWS S3 cloud storage support
- ✅ Local file storage fallback
- ✅ Django admin panel for file management

## Allowed File Types

The following file types are supported:
- Text files: `.txt`, `.json`
- Images: `.jpg`, `.jpeg`, `.png`
- Documents: `.pdf`, `.doc`, `.docx`

Maximum file size: **50MB**

## Database

The application uses PostgreSQL. To set up using Docker:
```bash
cd server
docker-compose up -d
```

## Admin Panel

Access the Django admin panel at [http://localhost:8000/admin](http://localhost:8000/admin)

Login with the superuser credentials created using `python manage.py createsuperuser`.

## Development

### Backend Commands
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Run server
python manage.py runserver

# Create superuser
python manage.py createsuperuser
```

### Frontend Commands
```bash
# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm run build

# Run tests
npm test
```

![alt text](image-1.png)
