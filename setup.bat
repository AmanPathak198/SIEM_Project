
@echo off

echo ======================================
echo     SIEM PROJECT - FOLDER SETUP
echo ======================================

mkdir app
mkdir app\collectors
mkdir app\normalizers
mkdir app\database
mkdir app\detection
mkdir app\correlation
mkdir app\risk_scoring
mkdir app\dashboard
mkdir app\reports

mkdir tests

mkdir sample_logs
mkdir sample_logs\windows
mkdir sample_logs\linux

mkdir documentation
mkdir config
mkdir data

echo.
echo Project folders created successfully!
echo ======================================

pause
