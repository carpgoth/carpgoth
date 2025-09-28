# Step 4: Scrape Following and Followers Lists

# This cell assumes you have successfully logged in (Cell 3)
# and that 'driver' and 'my_username' are available.

try:
    if 'driver' in locals() and 'my_username' in locals():
        print(f"Starting to scrape lists for @{my_username}...")

        # Scrape the list of accounts you follow
        following_list = scrape_list(driver, my_username, 'following')

        # Scrape the list of accounts that follow you
        followers_list = scrape_list(driver, my_username, 'followers')

        print("\n--- Scraping Complete ---")
        print(f"You are following {len(following_list)} users.")
        print(f"You have {len(followers_list)} followers.")

    else:
        print("Required variables ('driver', 'my_username') not found.")
        print("Please make sure you have run Cell 1 and Cell 3 successfully.")

except NameError:
    print("The 'scrape_list' function is not defined. Please re-run Cell 2 to define it.")
except Exception as e:
    print(f"An unexpected error occurred during scraping: {e}")
    driver.save_screenshot("scraping_error.png")
    print("A screenshot 'scraping_error.png' has been saved for debugging.")