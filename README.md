# Verint Report Scraper

Automate the download of Verint reports using Selenium and ChromeDriver.

## Features

- Downloads multiple Verint reports automatically.
- Supports yearly, monthly, and custom date ranges.
- Renames downloaded files for easy organization.

## Requirements

- Python 3.8+
- Google Chrome browser
- ChromeDriver (download from [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/))

## Installation

1. **Clone or download this repository.**
2. **Install dependencies:**

   ```sh
   python install.py
   ```

3. **Download the correct ChromeDriver** and place it in the project folder.

## Setup

1. Open [`VERINT_SCRAPPER.py`](VERINT_SCRAPPER.py).
2. Set your default year (`DEFAULT_YEAR`).
3. Set your Verint email (`USERNAME`).
4. Configure the `REPORT_LIST` with the reports you want to download.

See [`help.txt`](help.txt) for more details.

## Usage

Run the main script:

```sh
python VERINT_SCRAPPER.py
```

- Log in when prompted.
- Enter your password and YubiKey.
- Reports will be downloaded to your Downloads folder.

## File Overview

- [`VERINT_SCRAPPER.py`](VERINT_SCRAPPER.py): Main configuration and entry point.
- [`report_scrapper.py`](report_scrapper.py): Contains the Selenium automation logic.
- [`dates_generator.py`](dates_generator.py): Generates date ranges for reports.
- [`install.py`](install.py): Installs required Python packages.
- [`requirements.txt`](requirements.txt): List of required Python packages.
- [`help.txt`](help.txt): Step-by-step usage instructions.

## Notes

- Do not edit code unless you know what you are doing.
- Make sure ChromeDriver matches your Chrome browser version.

---

## License

This project is licensed under the [Apache License 2.0](LICENSE).

---

## Disclaimer

This software is provided "as is", without warranty of any kind, express or implied.  
Use at your own risk. The author assumes no responsibility for any damage, data loss, or misuse resulting from the use of this tool.  
Always ensure you have permission to access and download the reports you are automating.

---

Created by André Mazzei