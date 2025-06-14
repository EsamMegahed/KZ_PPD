#!/bin/bash

# Variables
BACKUP_FILE=$1
DB_HOST="pgdb"
DB_NAME="postgres"
DB_USER="postgres"
DB_PASS="postgres"

# Check if backup file is provided
if [ -z "$BACKUP_FILE" ]; then
  echo "Usage: $0 <path_to_backup_file.dump>"
  exit 1
fi

# Check if file exists
if [ ! -f "$BACKUP_FILE" ]; then
  echo "Backup file not found: $BACKUP_FILE"
  exit 1
fi

# Wait for PostgreSQL to be ready
echo "Waiting for PostgreSQL to be ready..."
until pg_isready -h $DB_HOST -U $DB_USER; do
  sleep 2
done

# Restore the database
echo "Restoring database from $BACKUP_FILE..."
PGPASSWORD=$DB_PASS pg_restore -h $DB_HOST -U $DB_USER -d $DB_NAME -Fc --clean --if-exists "$BACKUP_FILE"

if [ $? -eq 0 ]; then
  echo "Database restored successfully from $BACKUP_FILE"
else
  echo "Database restore failed"
  exit 1
fi