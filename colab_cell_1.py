# Step 1: Install and configure Selenium and WebDriver

def setup_colab():
    """
    Installs and configures Selenium and Chromium WebDriver for Google Colab.
    """
    print("Setting up the environment for Google Colab...")

    # Install necessary packages
    # The '!' prefix runs shell commands in Colab
    !pip install selenium pandas --quiet
    !apt-get update --quiet
    !apt install chromium-chromedriver --quiet

    print("Setup complete. You can now proceed to the next cell.")

def create_driver():
    """
    Creates and returns a configured Chrome WebDriver instance for Colab.
    """
    chrome_options = webdriver.ChromeOptions()
    # Add arguments to run Chrome in a headless environment
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')

    # Initialize the driver
    driver = webdriver.Chrome(options=chrome_options)
    print("Chrome WebDriver created successfully.")
    return driver

# --- Execution for this cell ---
setup_colab()
# We create the driver here so it's ready for the next cells
driver = create_driver()