#!/bin/bash
# MongoDB restore script for AI Support Chatbot

# Configuration
DB_NAME="AI_Support_DB"
BACKUP_DIR="./backups"

# Check if backup file is provided
if [ $# -eq 0 ]; then
    echo "Usage: $0 <backup_file>"
    echo "Available backups:"
    ls -la $BACKUP_DIR/backup_*.tar.gz 2>/dev/null || echo "No backups found"
    exit 1
fi

BACKUP_FILE=$1

# Check if backup file exists
if [ ! -f "$BACKUP_DIR/$BACKUP_FILE" ]; then
    echo "Backup file not found: $BACKUP_DIR/$BACKUP_FILE"
    exit 1
fi

echo "Starting MongoDB restore..."
echo "Database: $DB_NAME"
echo "Backup file: $BACKUP_FILE"

# Extract backup
cd $BACKUP_DIR
tar -xzf $BACKUP_FILE

# Get extracted directory name
EXTRACTED_DIR=$(tar -tzf $BACKUP_FILE | head -1 | cut -f1 -d"/")

# Perform restore
echo "Restoring from: $EXTRACTED_DIR"
mongorestore --db $DB_NAME --drop "$EXTRACTED_DIR/$DB_NAME"

if [ $? -eq 0 ]; then
    echo "Restore completed successfully!"
    
    # Clean up extracted files
    rm -rf $EXTRACTED_DIR
    echo "Temporary files cleaned up"
    
else
    echo "Restore failed!"
    exit 1
fi