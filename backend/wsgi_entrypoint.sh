#!/usr/bin/env bash

# Exit immediately if a command exits with a non-zero status
set -e

# Load environment variables if using a .env file (optional)
# if [ -f .env ]; then
#     source .env
# fi

# Wait for the server volume to be ready
# until cd /app/backend
# do
#     echo "Waiting for server volume to be available..."
#     sleep 2
# done

# Wait for the database to be ready and run migrations
until python3 manage.py migrate
do
    echo "Waiting for the database to be ready..."
    sleep 2
done



# Determine the server mode based on the DEBUG flag
if [ "$DEBUG" = "1" ]; then
    echo "Running the Django development server"
    exec python3 manage.py runserver 0.0.0.0:8000
else
    # Collect static files (for production)
    python3 manage.py collectstatic --noinput

    echo "Running the Gunicorn production server"
    exec gunicorn -c gunicorn.conf.py project.wsgi:application --access-logfile - --error-logfile -
    
fi