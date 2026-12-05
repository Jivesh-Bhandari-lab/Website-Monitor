# Website-Monitor 🌐

A lightweight Python CLI tool to check website uptime and HTTP status codes using the `requests` library.

## Features
- **Instant Uptime Check:** Quickly verifies if a URL is accessible.
- **Status Code Reporting:** Alerts you if a site returns non-200 status codes (e.g., `404`, `500`, `403`).
- **Error Handling:** Gracefully catches connection timeouts, invalid URLs, and network errors without crashing.

## Prerequisites
- Python 3.x
- `requests` library

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Jivesh-Bhandari-lab/Website-Monitor
   cd Website-Monitor
   ```

2. **Install the required library:**
   * **On Kali Linux / Debian / Ubuntu:**
     ```bash
     sudo apt install python3-requests
     ```
   * **On Windows / macOS / Virtual Environments:**
     ```bash
     pip install requests
     ```

3. **Run the script:**
   ```bash
   python3 website_monitor.py
   ```
   *(Make sure to include `http://` or `https://` when entering the URL).*

## Example Output
```text
Enter the website URL:- https://google.com
Success! https://google.com is live and readable!
```

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
