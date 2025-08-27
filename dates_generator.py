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

from datetime import date, timedelta
from VERINT_SCRAPPER import DEFAULT_YEAR
import calendar
import math
import sys


#########################################################
#                                                       #
#                                                       #
# Use "VERINT_SCRAPPER.py" to start using this scraper. #
#                                                       #
#                                                       #
#########################################################


def report_dates_generator(reports: list) -> list:
    """Generate the dates for report downloads"""

    # Request month input
    month = int(input("Enter a month: "))
    year = DEFAULT_YEAR

    # Discover how many day a month has
    month_total_days = calendar.monthrange(year, month)[1]
    # print(month_total_days)

    # Generate month's 1st day
    the_date = date.fromisoformat(f"{year}-{str(month).zfill(2)}-01")

    for item in reports:

        # Initialize date lists
        start_dates = []
        end_dates = []
        file_suffix = []

        # Generates Yearly dates
        if item["dates"] == "Yearly":
            start_day = date.fromisoformat(f"{year}-01-01")
            end_day = date.fromisoformat(f"{year}-12-31")
            start_dates.append(
                f"{(start_day + timedelta(days=item["start treshold"])).strftime("%d/%m/%Y")} 0:00"
            )
            end_dates.append(
                f"{(end_day + timedelta(days=item["end treshold"])).strftime("%d/%m/%Y")} 23:59"
            )
            file_suffix.append(str(year))

        # Generate Monthly dates
        elif item["dates"] == "Monthly":
            start_dates.append(
                f"{(the_date + timedelta(days=item["start treshold"])).strftime("%d/%m/%Y")} 0:00"
            )
            end_dates.append(
                f"{(the_date + timedelta(days=(month_total_days - 1))).strftime("%d/%m/%Y")} 23:59"
            )
            file_suffix.append(f"{str(month).zfill(2)} 01to{month_total_days}")


       
        # Generate Personalized dates
        elif str(item["dates"]).isnumeric():
            start_day = item["start treshold"]
            end_day = item["dates"] + item["end treshold"] - 1
            day_suffix = 1


            for i in range(math.ceil(month_total_days / item["dates"])):
                
                # Stop generating after today's date
                if date.today() < (the_date + timedelta(days=start_day)):
                    break

                start_dates.append(
                    f"{(the_date + timedelta(days=start_day)).strftime("%d/%m/%Y")} 0:00"
                )

                if end_day > month_total_days:
                    end_day = (month_total_days - 1) + item["end treshold"]

                end_dates.append(
                    f"{(the_date + timedelta(days=end_day)).strftime("%d/%m/%Y")} 23:59"
                )
                
                end_suffix = day_suffix + item["dates"] - 1
                if end_suffix > month_total_days:
                    end_suffix = month_total_days
                file_suffix.append(f"{str(month).zfill(2)} {str(day_suffix).zfill(2)}to{str(end_suffix).zfill(2)}")
                
                start_day += item["dates"]
                end_day += item["dates"]
                day_suffix += item["dates"]

           
        else:
            sys.exit(
                f"The report '{item["name"]}' dates field '{item["dates"]}' isn't valid. Please, correct the Report List."
            )

        # Assign start and end dates
        item["start date"] = start_dates
        item["end date"] = end_dates
        item["suffix"] = file_suffix

    return reports
    # print(reports)


if __name__ == "__main__":

    reports_list = [
        {
            "name": "Detailed Time Record",
            "filter": ["Filter 1"],
            "dates": "Yearly",
            "start treshold": 0,
            "end treshold": 0,
        },
        {
            "name": "Detailed Time Record",
            "filter": ["Filter 2"],
            "dates": "Monthly",
            "start treshold": -5,
            "end treshold": 0,
        },
        {
            "name": "Detailed Time Record",
            "filter": ["Filter 3"],
            "dates": 12,
            "start treshold": 0,
            "end treshold": 0,
        },
        {
            "name": "Detailed Time Record",
            "filter": ["Filter 4"],
            "dates": 5,
            "start treshold": -1,
            "end treshold": 0,
        },
    ]

    reports = report_dates_generator(reports_list)
    print(reports)

    for i in range(len(reports)):
        for j in range(len(reports[i]["filter"])):
            for k in range(len(reports[i]["start date"])):
                print(
                    reports[i]["name"],
                    reports[i]["filter"][j],
                    reports[i]["start date"][k],
                    reports[i]["end date"][k],
                )

