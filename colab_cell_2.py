# Step 2: Import necessary libraries and define functions
import time
import random
from getpass import getpass
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- Function Definitions ---

def twitter_login(driver, username, password, two_fa_code=None):
    """
    Logs into Twitter with the provided credentials.
    """
    try:
        print("Navigating to Twitter login page...")
        driver.get("https://twitter.com/login")

        # Wait for the username input field to be visible
        # Twitter's login flow can sometimes ask for username first, then password.
        username_input_locator = (By.CSS_SELECTOR, "input[name='text']")
        username_field = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(username_input_locator)
        )
        username_field.send_keys(username)
        username_field.send_keys(Keys.RETURN)
        print("Username entered.")

        # Handle cases where Twitter might ask for a phone number or username again
        # This is a common bot-check. We assume the next input is password.
        password_input_locator = (By.CSS_SELECTOR, "input[name='password']")
        password_field = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(password_input_locator)
        )
        password_field.send_keys(password)
        password_field.send_keys(Keys.RETURN)
        print("Password entered.")

        # Handle 2FA if provided
        if two_fa_code:
            try:
                # 2FA field often has the same locator as the initial username field
                two_fa_input_locator = (By.CSS_SELECTOR, "input[name='text']")
                two_fa_field = WebDriverWait(driver, 15).until(
                    EC.visibility_of_element_located(two_fa_input_locator)
                )
                two_fa_field.send_keys(two_fa_code)
                two_fa_field.send_keys(Keys.RETURN)
                print("2FA code entered.")
            except Exception:
                print("2FA field not found or not needed. Continuing...")

        # Wait for the home timeline to load to confirm login
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, '//a[@data-testid="AppTabBar_Home_Link"]'))
        )
        print("Login successful!")
        return True
    except Exception as e:
        print(f"An error occurred during login: {e}")
        driver.save_screenshot("login_error.png")
        print("Screenshot 'login_error.png' saved. You can view it in the Colab file browser.")
        return False

def scrape_list(driver, username, list_type):
    """
    Scrapes the 'following' or 'followers' list for a given user.
    `list_type` should be 'following' or 'followers'.
    """
    print(f"Navigating to {username}'s {list_type} list...")
    url = f"https://x.com/{username}/{list_type}"
    driver.get(url)

    # Wait for the list to start loading
    list_container_locator = (By.XPATH, '//div[@data-testid="primaryColumn"]')
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located(list_container_locator)
    )
    print("List page loaded. Starting scrape...")

    usernames = set()
    last_height = driver.execute_script("return document.body.scrollHeight")
    scroll_attempts = 0

    while True:
        # Extract usernames currently visible
        # The selector targets the @username text within user cells
        user_cells = driver.find_elements(By.XPATH, '//span[contains(text(), "@")]')
        found_new_user = False
        for user in user_cells:
            if user.text.startswith('@'):
                if user.text[1:] not in usernames:
                    usernames.add(user.text[1:]) # Remove the '@' symbol
                    found_new_user = True

        if found_new_user:
            print(f"Collected {len(usernames)} usernames so far...")

        # Scroll down
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        # Wait for new content to load
        time.sleep(random.uniform(2.0, 3.0))

        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            scroll_attempts += 1
            print("Scroll height hasn't changed. Attempting again...")
            if scroll_attempts > 3: # If height is same for 3 scrolls, assume end of list
                print("Reached the end of the list.")
                break
        else:
            scroll_attempts = 0 # Reset counter if scroll was successful
        last_height = new_height

    print(f"\nFinished scraping. Found {len(usernames)} unique usernames in the {list_type} list.")
    return list(usernames)

def unfollow_users(driver, users_to_unfollow):
    """
    Navigates to each user's profile and unfollows them.
    """
    print("\nStarting the unfollow process...")
    unfollowed_count = 0
    for user in users_to_unfollow:
        try:
            print(f"--- Unfollowing @{user} ---")
            driver.get(f"https://x.com/{user}")

            # Wait for the 'Following' button to be visible and click it to unfollow
            # This is the button that shows you are currently following them
            unfollow_button_locator = (By.XPATH, '//button[@data-testid="user-actions-unfollow-button"]')
            unfollow_button = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable(unfollow_button_locator)
            )
            unfollow_button.click()

            # A confirmation dialog appears. Click the 'Unfollow' button in the dialog.
            confirm_button_locator = (By.XPATH, '//button[@data-testid="confirmationSheetConfirm"]')
            confirm_button = WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable(confirm_button_locator)
            )
            confirm_button.click()

            unfollowed_count += 1
            print(f"Successfully unfollowed @{user}.")

            # Add a random delay to simulate human behavior and avoid rate limits
            delay = random.uniform(2, 3)
            print(f"Waiting for {delay:.2f} seconds before next action...")
            time.sleep(delay)

        except Exception as e:
            print(f"Could not unfollow @{user}. Reason: {e}")
            driver.save_screenshot(f"unfollow_error_{user}.png")
            print(f"Screenshot 'unfollow_error_{user}.png' saved for debugging.")
            continue

    print(f"\nUnfollow process complete. Total users unfollowed: {unfollowed_count}")

print("All functions are now defined.")