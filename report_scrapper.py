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

import os
import glob
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dates_generator import report_dates_generator
from VERINT_SCRAPPER import USERNAME, REPORT_LIST
import time


#########################################################
#                                                       #
#                                                       #
# Use "VERINT_SCRAPPER.py" to start using this scraper. #
#                                                       #
#                                                       #
#########################################################


def wait_for_download(download_dir=os.path.join(os.environ['USERPROFILE'],'Downloads'), timeout=10):
    time.sleep(15)
    seconds = 0
    while seconds < timeout:
        if not any(filename.endswith(".crdownload") for filename in os.listdir(download_dir)):
            print("Download completed.")
            return True
        time.sleep(1)
        seconds += 1
    raise TimeoutError(f"{timeout} seconds timeout expired with no downloaded file.")


def rename_file(new_name):
    # Path to the Downloads directory (modify this path if necessary)
    downloads_path = os.path.join(os.path.expanduser('~'), 'Downloads')
    
    # Get the list of files in the Downloads directory
    files = glob.glob(os.path.join(downloads_path, '*'))
    
    if not files:
        print("No files found in the Downloads directory.")
        return
    
    # Find the most recently modified file
    latest_file = max(files, key=os.path.getmtime)
    
    # Get the file extension of the latest file
    file_extension = os.path.splitext(latest_file)[1]
    
    # Construct the new file name with the specified name and original file extension
    new_file_path = os.path.join(downloads_path, new_name + file_extension)
    
    # Rename the file
    os.rename(latest_file, new_file_path)
    print(f"Renamed '{latest_file}' to '{new_file_path}'")


def report_scrapper(telus_email, reports_string):

    reports = report_dates_generator(reports_string)
    print(json.dumps(reports, indent = 4))

    # Create service object
    service = Service(executable_path=r"chromedriver.exe")  


    # Create options object
    chrome_options = Options()

    # Initialize the driver
    driver = webdriver.Chrome(service=service)

    driver.get("https://wfo.a87.verintcloudservices.com/wfo/control/signin")

    # Keeps original window
    original_window = driver.current_window_handle


    WebDriverWait(driver,10).until(
        EC.presence_of_element_located((By.ID,"username"))
    )

    input_username = driver.find_element(By.ID, "username")
    input_username.clear()
    input_username.send_keys(telus_email + Keys.ENTER)

    WebDriverWait(driver,10).until(
        EC.presence_of_element_located((By.ID,"i0116"))
    )

    input_email = driver.find_element(By.ID, "i0116")
    input_email.send_keys(telus_email + Keys.ENTER)


    # Add OneLogin username
    WebDriverWait(driver,10).until(
        EC.presence_of_element_located((By.ID,"username"))
    )

    input_username = driver.find_element(By.ID, "username")
    input_username.send_keys(telus_email + Keys.ENTER)


    driver.maximize_window()


    '''
    Wait for user to enter password and YubiKey

    '''

    # Open main menu
    main_menu = WebDriverWait(driver,150).until(
        EC.presence_of_element_located((By.XPATH, "//span[@id='as-navdrawer-arrow-btnEl']"))
    )
    main_menu.click()

    # Open reports
    reports_menu = WebDriverWait(driver,10).until(
        EC.presence_of_element_located((By.XPATH, "//div[@id='1_CORE_REPORTS']"))
    )
    reports_menu.click()

    # Open parameters
    parameters_menu = WebDriverWait(driver,10).until(
        EC.presence_of_element_located((By.XPATH, "//div[text()='Parameters']"))
    )
    parameters_menu.click()



    for i in range(len(reports)):
        for j in range(len(reports[i]['filter'])):
            for k in range(len(reports[i]['start date'])):
                print("Handling", reports[i]['name'], reports[i]['filter'][j], reports[i]['start date'][k], reports[i]['end date'][k])

    
    
                # Switch to iframe down
                iframe = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, "//iframe[@id='mctnt']"))
                )
                driver.switch_to.frame(iframe)


                # Switch to iframe left
                left_iframe = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, "//iframe[@id='oLeftPaneContent']"))
                )
                driver.switch_to.frame(left_iframe)


                # Select Report
                WebDriverWait(driver,10).until(
                    EC.presence_of_element_located((By.XPATH, f'//span[text()=\'{reports[i]['name']}\']'))
                )

                driver.find_element(By.XPATH, f'//span[text()=\'{reports[i]['name']}\']').click()


                # Switch back to iframe down
                driver.switch_to.parent_frame()



                # Switch to iframe right
                right_iframe = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.ID, "oRightPaneContent"))
                )
                driver.switch_to.frame(right_iframe)


                #########################################################

                time.sleep(3)

                # Select filter
                dropdown = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//div[@id='f_legacycombobox-1018-trigger-picker']"))
                )
                dropdown.click()


                filter_xpath = "//li[.//button[text()='" + reports[i]['filter'][j] + "']]"
                #print(filter_xpath)

                WebDriverWait(driver,10).until(
                    EC.presence_of_element_located((By.XPATH, filter_xpath))
                )
                driver.find_element(By.XPATH, filter_xpath).click()

                #########################################################


                # Fill up start and end date time
                WebDriverWait(driver,10).until(
                    EC.presence_of_element_located((By.ID,"FromDateTime_ToDateTime_START_0"))
                )

                input_start_date = driver.find_element(By.ID, "FromDateTime_ToDateTime_START_0")
                input_start_date.clear()
                alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
                alert.accept()

                input_end_date = driver.find_element(By.ID, "FromDateTime_ToDateTime_END_0")
                input_end_date.clear()
                alert = WebDriverWait(driver, 10).until(EC.alert_is_present())
                alert.accept()

                input_start_date.send_keys(reports[i]['start date'][k])
                input_end_date.send_keys(reports[i]['end date'][k])

                # time.sleep(10)

                driver.find_element(By.ID, "toolbar_RUN_VIEW_ACTIONLabel").click()




                # Change to popup window
                WebDriverWait(driver,10).until(EC.number_of_windows_to_be(2))

                for window_handle in driver.window_handles:
                    if window_handle != original_window:
                        driver.switch_to.window(window_handle)
                        break


                # Wait report to fully load
                WebDriverWait(driver,1000).until(
                    EC.presence_of_element_located((By.XPATH,"//div[contains(text(), 'Run Date/Time:')]"))
                )

                time.sleep(2)

                driver.find_element(By.XPATH, "//span[@id='ReportViewerControl_ctl05_ctl04_ctl00_ButtonImgDown']").click()


                WebDriverWait(driver,10).until(
                    EC.presence_of_element_located((By.XPATH,f"//a[@class='ActiveLink' and @title='{reports[i]['format']}']"))
                )
                driver.find_element(By.XPATH, f"//a[@class='ActiveLink' and @title='{reports[i]['format']}']").click()


                # Wait for download to be completed
                wait_for_download()

                # Rename the file 

                if "&" in reports[i]['file name'][j]:
                    new_name = reports[i]['file name'][j].split("&")
                    rename_file(f"{new_name[0]} {reports[i]['suffix'][k][:2]} {new_name[1]}")
                else:
                    rename_file(f"{reports[i]['file name'][j]} {reports[i]['suffix'][k]}")

                driver.close()

                driver.switch_to.window(original_window)

                driver.refresh()


                WebDriverWait(driver,10).until(
                    EC.presence_of_element_located((By.XPATH,"//span[@id='1_CORE_REPORTS->2_CORE_REPORT_REQUESTS->3_CORE_REPORTS_PARAMETERS-btnInnerEl']"))
                )
                driver.find_element(By.XPATH, "//span[@id='1_CORE_REPORTS->2_CORE_REPORT_REQUESTS->3_CORE_REPORTS_PARAMETERS-btnInnerEl']").click()

            
    
    driver.quit()

    print("All reports have been downloaded correctly!")

    return


if __name__ == "__main__":
    ...
    # report_scrapper(USERNAME, REPORT_LIST)


    