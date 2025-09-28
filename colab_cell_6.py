# Step 6: Execute the Unfollowing Process and Clean Up

try:
    # Check if 'users_to_unfollow' exists and is not empty
    if 'users_to_unfollow' in locals() and users_to_unfollow:
        print(f"\nYou are about to unfollow {len(users_to_unfollow)} user(s).")
        confirm = input("This action cannot be undone. Are you absolutely sure? (yes/no): ")

        if confirm.lower() == 'yes':
            # Call the unfollow function with the list of users
            unfollow_users(driver, users_to_unfollow)
        else:
            print("\nUnfollow process cancelled by user.")

    elif 'users_to_unfollow' in locals() and not users_to_unfollow:
        print("\nNo users were selected for unfollowing. Nothing to do.")

    else:
        print("\nThe 'users_to_unfollow' list was not found.")
        print("Please make sure you have run Cell 5 successfully.")

except NameError:
    print("The 'unfollow_users' function or 'driver' is not defined.")
    print("Please ensure you have run Cell 1 and Cell 2.")
except Exception as e:
    print(f"An unexpected error occurred during the unfollowing process: {e}")

finally:
    # --- Final Clean Up ---
    # Always close the WebDriver session to free up resources
    if 'driver' in locals():
        driver.quit()
        print("\nWebDriver session has been closed.")

    print("Script finished.")