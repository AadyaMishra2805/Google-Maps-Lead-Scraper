from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import time
all_data = []
# Launch Chrome
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# Open Google Maps
driver.get("https://www.google.com/maps")

# Wait for page load
time.sleep(10)

# Find ALL input boxes
inputs = driver.find_elements(By.TAG_NAME, "input")

print(f"Found {len(inputs)} input boxes")

# Select first visible input
search_box = None

for inp in inputs:
    try:
        if inp.is_displayed():
            search_box = inp
            break
    except:
        pass

# Type search
search_box.click()

time.sleep(2)

search_box.send_keys("caravan parks australia")

time.sleep(2)

search_box.send_keys(Keys.ENTER)

print("Search started successfully!")

# Wait to see results
time.sleep(15)

# Find all business cards
businesses = driver.find_elements(
    By.CLASS_NAME,
    "hfpxzc"
)

print(f"\nFound {len(businesses)} businesses\n")

for i in range(3):

    businesses = driver.find_elements(
        By.CLASS_NAME,
        "hfpxzc"
    )
    if i >= len(businesses):
        break

    business = businesses[i]

    business.click()

    time.sleep(8)

print("Opened first business")

# Wait for details page
time.sleep(10)
# Extract business name
name = driver.find_element(
    By.CLASS_NAME,
    "DUwDvf"
).text
print(f"\nBusiness Name: {name}")
time.sleep(5)
# Extract rating
try:
    rating_element = driver.find_element(
        By.CLASS_NAME,
        "MW4etd"
    )

    rating = rating_element.text.strip()

    if rating == "":
        rating = "No rating"

    print(f"Rating: {rating}")

except:
    print("Rating not found")


# Extract address
try:
    address = driver.find_element(
        By.XPATH,
        '//button[@data-item-id="address"]'
    ).text

    print(f"Address: {address}")

except:
    print("Address not found")

# Extract website
try:
    website = driver.find_element(
        By.XPATH,
        '//a[@data-item-id="authority"]'
    ).get_attribute("href")

    print(f"Website: {website}")

except:
    print("Website not found")

# Extract phone number
try:
    phone = driver.find_element(
        By.XPATH,
        '//button[contains(@data-item-id, "phone")]'
    ).text

    print(f"Phone: {phone}")

except:
    print("Phone not found")

data = {
        "name": name,
        "rating": rating,
        "address": address,
        "website": website,
        "phone": phone
}

all_data.append(data)

print("\nData Saved\n")
print("\nFINAL DATA:\n")

for item in all_data:
    print(item)
input("Press Enter to close browser...")
driver.quit()
df = pd.DataFrame(all_data)

df.to_csv("leads.csv", index=False)

print("\nCSV File Saved Successfully!")