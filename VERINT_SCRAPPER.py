# Copyright 2025 André Mazzei
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import report_scrapper as rp

#########################################
###          VERINT SCRAPPER          ###
#########################################

# Add the default year for reports

DEFAULT_YEAR = 2025


# Add your Verint Email

USERNAME = "YOUR EMAIL"


# Add the necessary reports in the below format

REPORT_LIST = [
    {
        "name": "Detailed Time Record",  # Report name
        "filter": ["ALL - ESD", "ALL - DUB"],  # Report filters
        "dates": 5,  # Every X days, "Monthly" or "Yearly"
        "start treshold": -1,  # Start date treshold
        "end treshold": 0,  # End date treshold
        "file name": ["TimeESD", "TimeDUB"],  # Output file name
        "format": "CSV (comma delimited)",  # Output file format
    },
    {
        "name": "Detailed Time Record",
        "filter": ["ALL Population - ESD"],
        "dates": "Monthly",  # Monthly report
        "start treshold": -1,
        "end treshold": 0,
        "file name": ["myTimeESD"],
        "format": "CSV (comma delimited)",
    },
    {
        "name": "Detailed Time Record",
        "filter": ["ALL Population - ESD"],
        "dates": "Yearly",  # Yearly report
        "start treshold": -1,
        "end treshold": 0,
        "file name": ["myTimeESD"],
        "format": "CSV (comma delimited)",
    }
]


### RUN THIS FILE

"""
If you don't know what you are doing... DON'T TOUTCH anything from now on!

Don't forget to download the chrome driver from https://googlechromelabs.github.io/chrome-for-testing/

"""


if __name__ == "__main__":
    rp.report_scrapper(USERNAME, REPORT_LIST)
