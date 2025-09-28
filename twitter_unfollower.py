"""
This script automates Twitter actions using Selenium on Google Colab.

**Disclaimer:** This script is for educational purposes only. Automated actions on
Twitter may violate their terms of service. Use this script at your own risk.
The developers of this script are not responsible for any consequences of its use.

Instructions for Google Colab:
1. Open a new Google Colab notebook.
2. Copy and paste the code from each step into a separate cell in your notebook.
3. Run the cells in order.
"""

# Step 1: Install and configure Selenium and WebDriver
def setup_colab():
    """
    Installs and configures Selenium and Chromium WebDriver for Google Colab.
    """
    print("Setting up the environment for Google Colab...")
    # Install necessary packages
    !pip install selenium pandas
    !apt-get update
    !apt install chromium-chromedriver

    print("Setup complete.")

# Step 2: Import necessary libraries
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

def create_driver():
    """
    Creates and returns a configured Chrome WebDriver instance for Colab.
    """
    chrome_options = Options()
    chrome_options.add_argument('--headless') # Run headless to avoid display errors in Colab
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=chrome_options)
    return driver

# Step 3: Twitter Login
def twitter_login(driver, username, password, two_fa_code=None):
    """
    Logs into Twitter with the provided credentials.
    """
    try:
        print("Navigating to Twitter login page...")
        driver.get("https://twitter.com/login")

        # Wait for the username input field to be visible
        username_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "text"))
        )
        username_field.send_keys(username)
        username_field.send_keys(Keys.RETURN)
        print("Username entered.")

        # Wait for the password input field to be visible
        password_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "password"))
        )
        password_field.send_keys(password)
        password_field.send_keys(Keys.RETURN)
        print("Password entered.")

        # Handle 2FA if provided
        if two_fa_code:
            try:
                two_fa_field = WebDriverWait(driver, 10).until(
                    EC.visibility_of_element_located((By.NAME, "text"))
                )
                two_fa_field.send_keys(two_fa_code)
                two_fa_field.send_keys(Keys.RETURN)
                print("2FA code entered.")
            except Exception as e:
                print("2FA field not found or not needed.")


        # Wait for the home timeline to load to confirm login
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, '//a[@data-testid="AppTabBar_Home_Link"]'))
        )
        print("Login successful!")
        return True
    except Exception as e:
        print(f"An error occurred during login: {e}")
        driver.save_screenshot("login_error.png")
        print("Screenshot 'login_error.png' saved for debugging.")
        return False

# Step 4: Scrape Following and Followers
def scrape_list(driver, username, list_type):
    """
    Scrapes the 'following' or 'followers' list for a given user.
    `list_type` should be 'following' or 'followers'.
    """
    print(f"Navigating to {username}'s {list_type} list...")
    url = f"https://twitter.com/{username}/{list_type}"
    driver.get(url)

    # Wait for the list to start loading
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//a[starts-with(@href, "/")]/div/div/div/span'))
    )

    print("Scraping usernames...")
    usernames = set()
    last_height = driver.execute_script("return document.body.scrollHeight")

    while True:
        # Extract usernames currently visible
        user_cells = driver.find_elements(By.XPATH, '//a[starts-with(@href, "/")]/div/div/div/span[starts-with(text(), "@")]')
        for user in user_cells:
            usernames.add(user.text[1:]) # Remove the '@' symbol

        # Scroll down
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(random.uniform(1.5, 2.5)) # Wait for new content to load

        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            # If the height hasn't changed, we've reached the end
            break
        last_height = new_height

    print(f"Found {len(usernames)} usernames in the {list_type} list.")
    return list(usernames)


# Step 5: Unfollow selected users
def unfollow_users(driver, users_to_unfollow):
    """
    Navigates to each user's profile and unfollows them.
    """
    print("Starting the unfollow process...")
    unfollowed_count = 0
    for user in users_to_unfollow:
        try:
            print(f"Unfollowing {user}...")
            driver.get(f"https://twitter.com/{user}")

            # Wait for the unfollow button to be clickable
            unfollow_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//button[@data-testid="user-actions-unfollow-button"]'))
            )
            unfollow_button.click()

            # Confirm the unfollow action in the dialog
            confirm_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//button[@data-testid="confirmationSheetConfirm"]'))
            )
            confirm_button.click()

            unfollowed_count += 1
            print(f"Successfully unfollowed {user}.")

            # Add a random delay to avoid being rate-limited
            delay = random.uniform(2, 3)
            print(f"Waiting for {delay:.2f} seconds...")
            time.sleep(delay)

        except Exception as e:
            print(f"Could not unfollow {user}. Reason: {e}")
            driver.save_screenshot(f"unfollow_error_{user}.png")
            print(f"Screenshot 'unfollow_error_{user}.png' saved for debugging.")
            continue

    print(f"\nUnfollow process complete. Total users unfollowed: {unfollowed_count}")

# --- Main script execution ---
def main():
    """
    Main function to run the Twitter unfollow script.
    """
    # This function is designed to be run in a Jupyter/Colab environment
    # where the user can interact with the outputs of each step.

    # In a real Colab notebook, you would run these as separate cells.
    # For this script, we'll simulate the flow.

    # Cell 1: Setup
    setup_colab()
    driver = create_driver()

    # Cell 2: Login
    print("\nPlease enter your Twitter credentials:")
    twitter_username = input("Username: ")
    twitter_password = getpass("Password: ")
    # Optional: Ask for 2FA if the user has it enabled
    two_fa_code = input("2FA Code (if applicable, otherwise press Enter): ")

    if not twitter_login(driver, twitter_username, twitter_password, two_fa_code):
        print("Login failed. Please check your credentials and try again.")
        driver.quit()
        return

    # Cell 3: Scrape lists
    my_username = twitter_username # Assuming the logged-in user's lists are to be scraped
    following_list = scrape_list(driver, my_username, 'following')
    followers_list = scrape_list(driver, my_username, 'followers')

    # Cell 4: Identify non-followers
    non_followers = [user for user in following_list if user not in followers_list]

    if not non_followers:
        print("\nCongratulations! Everyone you follow also follows you back.")
        driver.quit()
        return

    print(f"\nFound {len(non_followers)} users who do not follow you back.")
    non_followers_df = pd.DataFrame(non_followers, columns=["Username"])
    print("Users you follow who don't follow you back:")
    print(non_followers_df)

    # Cell 5: Select users to unfollow
    print("\n--- User Selection for Unfollowing ---")
    print("Enter the usernames you want to unfollow from the list above.")
    print("You can enter multiple usernames separated by commas (e.g., user1,user2,user3).")
    print("Or, type 'ALL' to unfollow everyone on the list (use with caution!).")
    user_input = input("Usernames to unfollow: ")

    if user_input.strip().upper() == 'ALL':
        users_to_unfollow = non_followers
        print(f"You have selected to unfollow all {len(users_to_unfollow)} non-followers.")
    else:
        selected_users = [u.strip() for u in user_input.split(',')]
        # Validate that the selected users are in the non_followers list
        users_to_unfollow = [u for u in selected_users if u in non_followers]
        invalid_users = [u for u in selected_users if u not in non_followers]
        if invalid_users:
            print(f"\nThe following usernames are not in the non-followers list and will be ignored: {', '.join(invalid_users)}")

    if not users_to_unfollow:
        print("No valid users selected to unfollow. Exiting.")
        driver.quit()
        return

    print(f"\nYou have selected the following {len(users_to_unfollow)} users to unfollow:")
    print(", ".join(users_to_unfollow))
    confirm = input("Are you sure you want to proceed? (yes/no): ")

    # Cell 6: Execute unfollowing
    if confirm.lower() == 'yes':
        unfollow_users(driver, users_to_unfollow)
    else:
        print("Unfollow process cancelled.")

    # Final step: Close the browser
    driver.quit()
    print("\nScript finished.")

if __name__ == '__main__':
    # To run this script locally (not in Colab), you would call main().
    # In Colab, you would copy the contents of the functions into cells.
    # For demonstration, we are not calling main() directly here.
    # The user should copy the code into Colab cells as instructed.
    pass