# Telegram Drive Bot

A Telegram bot that integrates with Google Drive to upload, download, and manage files.

## Features

- Upload files to Google Drive via Telegram
- Download files from Google Drive via Telegram
- List files in Google Drive

## Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```
4. Run the bot:
   ```bash
   python main.py
   ```

## Configuration

| Variable | Description |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Your Telegram bot token from [@BotFather](https://t.me/BotFather) |
| `GOOGLE_CREDENTIALS_FILE` | Path to your Google service account credentials JSON file |
| `GOOGLE_DRIVE_FOLDER_ID` | (Optional) Default Google Drive folder ID for uploads |
