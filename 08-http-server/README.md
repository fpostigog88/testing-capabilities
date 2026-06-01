# 08 - HTTP Server

A simple HTTP file server with styled directory listings and human-readable file sizes.

## Features

- Directory listing with sorting (dirs first, then files)
- Human-readable file sizes (KB, MB, GB)
- File modification timestamps
- Styled HTML interface
- Hidden files excluded (`.` prefix)
- Request logging with timestamps

## Usage

```bash
cd 08-http-server

# Serve current directory on port 8000
python server.py

# Serve specific directory on custom port
python server.py -d /path/to/files -p 8080
```

## Example Output

```
Serving at http://localhost:8000/
Directory: /home/user/projects
Press Ctrl+C to stop

[2026-06-01 10:30:00] 127.0.0.1 - "GET / HTTP/1.1" 200 -
```

## Project Structure

```
08-http-server/
├── server.py    # HTTP server script
└── README.md    # Documentation
```

## Requirements

- Python 3.8+
- No external dependencies (uses only stdlib)

## CLI Options

| Flag | Description |
|------|-------------|
| `-p, --port` | Port number (default: 8000) |
| `-d, --directory` | Directory to serve (default: current) |

## Browser Interface

The server renders a clean HTML table showing files with Name, Size, and Modified columns.
