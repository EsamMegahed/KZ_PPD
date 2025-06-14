#!/bin/bash

# Configuration
BACKUP_DIR="/host_backups/automated"
DB_NAME="your_db_name"
DB_USER="your_db_user"
DB_PASSWORD="your_db_password"
DB_HOST="db"  # or your PostgreSQL container name
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_FILE="$BACKUP_DIR/${DB_NAME}_${TIMESTAMP}.sql.gz"

# Create backup directory if it doesn't exist
mkdir -p $BACKUP_DIR

# Perform backup
echo "Backing up database $DB_NAME to $BACKUP_FILE"
PGPASSWORD=$DB_PASSWORD pg_dump -h $DB_HOST -U $DB_USER $DB_NAME | gzip > $BACKUP_FILE

# Keep only the last 28 backups (7 days worth with 6-hour intervals)
ls -t $BACKUP_DIR/*.sql.gz | tail -n +29 | xargs rm -f --

echo "Backup completed successfully"