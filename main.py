import os
from dotenv import load_dotenv, find_dotenv

print(find_dotenv())
load_dotenv()

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach",True)

# Chrome profile
user_data_dir = r"C:\temp\chrome_profile"

# Create folder if it doesn't exist
os.makedirs(user_data_dir, exist_ok=True)

# Tell Chrome to use this profile
chrome_option.add_argument(f"--user-data-dir={user_data_dir}")
# ============================creadiantal ===========================
gym_email = os.getenv("GYM_EMAIL")
gym_password = os.getenv("GYM_PASSWORD")
gym_url = os.getenv("GYM_URL")


print(gym_email)
print(gym_password)
print(gym_url)
day = input("Enter the day  : ")
user_Time = input("Enter time (e.g. 7:00 AM or 6:00 PM): ")
Waitlisted_cnt = 0
booked_cnt = 0
already_cnt = 0
process_cnt = 0

processed_classes = []
# =======================================================================

driver = webdriver.Chrome(options=chrome_option)
wait = WebDriverWait(driver, 10)
driver.get(gym_url)

gym_btn = wait.until(
    EC.element_to_be_clickable((By.CLASS_NAME, "Home_heroButton__3eeI3"))
)
gym_btn.click()

email_input = wait.until(
    EC.presence_of_element_located((By.ID, "email-input"))
)
email_input.send_keys(gym_email)

passkeys = driver.find_element(By.ID,"password-input")
passkeys.send_keys(gym_password)
time.sleep(5)
login_btn = driver.find_element(By.ID,"submit-button")
login_btn.click()

# Verify login by checking for Class Schedule heading
class_schedule_heading = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "//h1[contains(text(),'Class Schedule')]")
    )
)

print("✅ Login Successful!")
print(class_schedule_heading.text)


day_groups = driver.find_elements(By.CSS_SELECTOR,"div[id^='day-group-']")
for days in day_groups:

    day_title = days.find_element(
        By.CSS_SELECTOR,
        "h2[id^='day-title-']"
    ).text
    if day in day_title:
        all_cards = days.find_elements(By.CSS_SELECTOR,"div[id^='class-card-']")

        for cards in all_cards:
            class_time = cards.find_element(By.CSS_SELECTOR,"p[id^='class-time-']").text

            if f"{user_Time}" in class_time:
                process_cnt += 1

                book_btn = cards.find_element(By.CSS_SELECTOR,"button[id^='book-button-']")
                print(book_btn.text)
                if book_btn.text == "Booked" :
                    print(f"🤦‍♀️🤦‍♂️Already Booked at {day} {user_Time} class ? ")
                    already_cnt += 1
                    break
                elif book_btn.text == "Waitlisted":
                    print(f"🤦‍♀️🤦‍♂️Already Waitlisted at {day} {user_Time} class ? ")
                    already_cnt += 1
                    break
                elif book_btn.text == "Join Waitlist":
                    book_btn.click()
                    Waitlisted_cnt += 1
                    print(f"✓ Joined waitlist: {day} {user_Time}")
                elif book_btn.text == "Book Class":
                    book_btn.click()
                    booked_cnt += 1
                    print(f"✓ Booked: {day} {user_Time}")

                print(f"Booked {day} {user_Time} class")
                break

        break

# time.sleep(5)
# driver.quit()

print("\n--- BOOKING SUMMARY ---")
print(f"Classes booked: {booked_cnt}")
print(f"Waitlists joined: {Waitlisted_cnt}")
print(f"Already booked/waitlisted: {already_cnt}")
print(f"Total classes processed: {process_cnt}")
