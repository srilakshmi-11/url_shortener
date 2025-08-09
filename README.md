# URL Shortener

A simple Django-based URL shortener application that allows users to create shortened URLs for long web addresses.

## Features

- Shorten long URLs to easy-to-share links
- View a list of all shortened URLs
- Automatic redirection from short URLs to original long URLs

## Requirements

- Python 3.8+
- MySQL 5.7+
- Django 3.2+

## Setup Instructions

### Option 1: Quick Setup (Recommended)

Use the provided setup script which will handle everything for you:

```bash
./setup.sh
```

This script will:
- Create a virtual environment
- Install all dependencies
- Set up the MySQL database
- Configure environment variables
- Run migrations

After running the script, you can start the server with:

```bash
python manage.py runserver
```

### Option 2: Manual Setup

#### 1. Clone the repository

```bash
git clone <repository-url>
cd url_shortener
```

#### 2. Set up a virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### 3. Install dependencies

```bash
pip install -r requirements.txt
```

#### 4. Set up MySQL database

##### Using the database setup script

Run the provided setup script which will guide you through the process:

```bash
python setup_mysql.py
```

This script will:
- Create the MySQL database if it doesn't exist
- Set up the appropriate user permissions
- Update your `.env` file with the correct credentials
- Run the migrations automatically

##### Manual database setup

- Create a MySQL database named `url_shortener`

```sql
CREATE DATABASE url_shortener CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

- Update the `.env` file with your MySQL credentials:

```
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
```

> **Note**: The default configuration uses `root` as the username and an empty password. Make sure to update these values to match your MySQL setup.

- Run migrations manually:

```bash
python manage.py migrate
```

#### 5. Run the development server

```bash
python manage.py runserver
```

- Visit http://localhost:8000 in your browser

## Usage

1. Enter a long URL in the form on the homepage
2. Click "Generate" to create a shortened URL
3. Copy and share the shortened URL
4. Visit `/url_list/` to see all shortened URLs

## Troubleshooting

### MySQL Connection Issues

If you encounter MySQL connection errors:

1. Verify your MySQL server is running
2. Check that the credentials in `.env` match your MySQL setup
3. Ensure the `url_shortener` database exists
4. Make sure the MySQL user has appropriate permissions:

```sql
GRANT ALL PRIVILEGES ON url_shortener.* TO 'your_mysql_username'@'localhost';
FLUSH PRIVILEGES;
```

### Package Installation Issues

If you encounter issues installing `mysqlclient`:

- On macOS, you might need to install MySQL first:
  ```bash
  brew install mysql
  ```

- On Ubuntu/Debian:
  ```bash
  sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
  ```

- On Windows, you might need to download a pre-compiled wheel from [Christoph Gohlke's website](https://www.lfd.uci.edu/~gohlke/pythonlibs/#mysqlclient).

## Environment Variables

The application uses the following environment variables (defined in `.env`):

- `DB_ENGINE`: Database engine (default: django.db.backends.mysql)
- `DB_NAME`: Database name (default: url_shortener)
- `DB_USER`: Database user (default: root)
- `DB_PASSWORD`: Database password
- `DB_HOST`: Database host (default: localhost)
- `DB_PORT`: Database port (default: 3306)
- `SITE_URL`: Base URL for shortened links (default: http://localhost:8000)
- `DEBUG`: Debug mode (1 for True, 0 for False)