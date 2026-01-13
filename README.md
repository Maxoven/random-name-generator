# Random Name Generator

A simple web application that connects to your Aiven PostgreSQL database to store and retrieve random names.

## Features

- 🎲 Get random names from the database
- ➕ Add new names (first name + last name)
- 📊 View total count of names in database
- 🎨 Modern, responsive design
- 🔒 Secure connection to Aiven PostgreSQL

## Files Included

- `setup_database.py` - Script to create the database table and add sample data
- `app.py` - Flask backend server
- `index.html` - Frontend web interface
- `requirements.txt` - Python dependencies

## Setup Instructions

### Step 1: Install Python Dependencies

Make sure you have Python 3.7+ installed, then run:

```bash
pip install -r requirements.txt
```

Or install individually:

```bash
pip install Flask flask-cors psycopg2-binary
```

### Step 2: Set Up the Database

Run the setup script to create the `names` table and populate it with sample data:

```bash
python setup_database.py
```

This will:
- Connect to your Aiven PostgreSQL database
- Create a `names` table with columns: `id`, `first_name`, `last_name`, `created_at`
- Add 10 sample names to get you started

### Step 3: Start the Web Server

Run the Flask application:

```bash
python app.py
```

The server will start on `http://localhost:5000`

### Step 4: Open in Browser

Open your web browser and go to:
```
http://localhost:5000
```

## Usage

### Generate Random Name
1. Click the "Generate Random Name" button
2. A random name from the database will be displayed

### Add New Name
1. Enter a first name and last name in the form
2. Click "Add Name to Database"
3. The name will be saved to your Aiven PostgreSQL database

## Database Schema

```sql
CREATE TABLE names (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## API Endpoints

The Flask backend provides these REST API endpoints:

- `GET /` - Serve the HTML frontend
- `GET /api/random` - Get a random name
- `GET /api/names` - Get all names
- `POST /api/names` - Add a new name
- `GET /api/health` - Check database connection and get count

## Security Notes

⚠️ **Important**: The database credentials are currently hardcoded in the Python files. For production use, you should:

1. Store credentials in environment variables
2. Use a `.env` file (and add it to `.gitignore`)
3. Never commit credentials to version control

Example using environment variables:

```python
import os

DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'port': os.getenv('DB_PORT'),
    'database': os.getenv('DB_NAME'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'sslmode': 'require'
}
```

## Troubleshooting

### Can't connect to database
- Check that your IP address is allowed in Aiven's firewall settings
- Verify the connection parameters are correct
- Ensure SSL mode is set to "require"

### Port already in use
If port 5000 is already in use, you can change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change port here
```

### Module not found errors
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## Customization

### Change the design
Edit the `<style>` section in `index.html` to customize colors, fonts, and layout.

### Add more fields
1. Modify the database schema in `setup_database.py`
2. Update the HTML form in `index.html`
3. Update the API endpoints in `app.py`

## License

This project is provided as-is for educational and personal use.
