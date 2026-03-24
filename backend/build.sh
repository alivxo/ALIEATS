#!/bin/bash
# Render.com build script — installs MSSQL ODBC driver then Python deps

set -e

# Install Microsoft ODBC Driver 18 for SQL Server
if ! command -v odbcinst &> /dev/null; then
  echo "Installing ODBC driver..."
  curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add -
  curl https://packages.microsoft.com/config/ubuntu/22.04/prod.list \
    > /etc/apt/sources.list.d/mssql-release.list
  apt-get update
  ACCEPT_EULA=Y apt-get install -y msodbcsql18 unixodbc-dev
fi

pip install -r requirements.txt
