#!/bin/bash
# MongoDB backup script for AI Support Chatbot

# Configuration
DB_NAME="AI_Support_DB"
BACKUP_DIR="./backups"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_PATH="$BACKUP_DIR/backup_$TIMESTAMP"

# Create backup directory if it doesn't exist
mkdir -p $BACKUP_DIR

echo "Starting MongoDB backup..."
echo "Database: $DB_NAME"
echo "Backup path: $BACKUP_PATH"

# Perform backup
mongodump --db $DB_NAME --out $BACKUP_PATH

if [ $? -eq 0 ]; then
    echo "Backup completed successfully!"
    echo "Backup location: $BACKUP_PATH"
    
    # Compress backup
    cd $BACKUP_DIR
    tar -czf "backup_$TIMESTAMP.tar.gz" "backup_$TIMESTAMP"
    rm -rf "backup_$TIMESTAMP"
    
    echo "Backup compressed: backup_$TIMESTAMP.tar.gz"
    
    # Keep only last 7 backups
    ls -t backup_*.tar.gz | tail -n +8 | xargs -r rm
    echo "Old backups cleaned up (keeping last 7)"
    
else
    echo "Backup failed!"
    exit 1
fi