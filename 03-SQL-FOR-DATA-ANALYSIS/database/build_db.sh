#!/usr/bin/env bash
# Build the ShopSphere practice database.
# Usage:  ./build_db.sh [dbname]        (env: PGHOST PGPORT PGUSER as usual)
set -euo pipefail
DB="${1:-shopsphere}"
cd "$(dirname "$0")"
psql -d postgres -tc "SELECT 1 FROM pg_database WHERE datname='$DB'" | grep -q 1 || createdb "$DB"
psql -v ON_ERROR_STOP=1 -d "$DB" -f 01_schema.sql
psql -v ON_ERROR_STOP=1 -d "$DB" -f 02_load_data.sql
psql -v ON_ERROR_STOP=1 -d "$DB" -f 03_verify.sql
echo "Database '$DB' is ready. Connect with: psql -d $DB   then:  SET search_path TO shop;"
