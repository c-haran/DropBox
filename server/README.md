# Django Backend - Simplified Dropbox

This is the Django backend for the Simplified Dropbox application.

## Setup

### Prerequisites

- Python 3.8 or higher
- PostgreSQL (via Docker recommended)
- pip (Python package manager)

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
```bash
# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Update the values in `.env` with your configuration

5. Start PostgreSQL using Docker:
```bash
docker-compose up -d
```

6. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

7. Create a superuser (optional, for admin panel):
```bash
python manage.py createsuperuser
```

8. Run the development server:
```bash
python manage.py runserver
```

The server will run on `http://localhost:8000` by default.

## Environment Variables

Create a `.env` file in the `server` directory with the following variables:

### Required
- `SECRET_KEY` - Django secret key (generate a secure random string)
- `DEBUG` - Set to `True` for development, `False` for production
- `DB_NAME` - PostgreSQL database name (default: `dropbox_db`)
- `DB_USER` - PostgreSQL username (default: `postgres`)
- `DB_PASSWORD` - PostgreSQL password (default: `postgres`)
- `DB_HOST` - Database host (default: `localhost`)
- `DB_PORT` - Database port (default: `5432`)
- `API_URL` - Frontend URL for CORS (default: `http://localhost:3000`)

### Optional (for AWS S3)
If you want to use AWS S3 for file storage, add:
- `AWS_ACCESS_KEY_ID` - Your AWS access key ID
- `AWS_SECRET_ACCESS_KEY` - Your AWS secret access key
- `AWS_REGION` - AWS region (e.g., `us-east-1`)
- `AWS_S3_BUCKET_NAME` - S3 bucket name

If these are not provided, files will be stored locally in the `uploads/` directory.

## API Endpoints

### Get File List
- **URL**: `/getList`
- **Method**: `GET`
- **Response**: List of all files with metadata

### Upload File
- **URL**: `/upload`
- **Method**: `POST`
- **Content-Type**: `multipart/form-data`
- **Body**: 
  - `file`: The file to upload
  - `user`: (optional) User name

### Download File
- **URL**: `/download/<fileName>`
- **Method**: `GET`
- **Response**: File download

## Allowed File Types

The following file types are allowed:
- txt, jpg, jpeg, png, json, pdf, doc, docx

Maximum file size: 50MB

## Database

The application uses PostgreSQL. To use Docker:
```bash
docker-compose up -d
```

## Admin Panel

Access the Django admin panel at:
```
http://localhost:8000/admin
```

Login with the superuser credentials created using `python manage.py createsuperuser`.

