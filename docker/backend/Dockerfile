FROM python:3.9

WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Copy only requirements first to leverage Docker cache
COPY backend/requirements.txt .

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY ./backend ./

# RUN python manage.py collectstatic --noinput
# Ensure the entrypoint script is executable
# RUN chmod +x /app/wsgi_entrypoint.sh

# Default command (will be overridden by the entrypoint)
# CMD ["/app/wsgi_entrypoint.sh"]
CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py runserver 0.0.0.0:8000"]