#!/bin/bash

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
BACKUP_DIR="$PROJECT_DIR/Backups"
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")

mkdir -p "$BACKUP_DIR"

ARCHIVE="$BACKUP_DIR/DeveloperPortfolio_$TIMESTAMP.tar.gz"

echo "Starting project backup..."

tar -czf "$ARCHIVE" \
    --exclude='./.git' \
    --exclude='./Backups' \
    -C "$PROJECT_DIR" .

if [ $? -eq 0 ]; then
    echo "Backup completed successfully!"
    echo "Backup location: $ARCHIVE"
else
    echo "Backup failed!"
    exit 1
fi
