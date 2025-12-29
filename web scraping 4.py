from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# Launch a browser and navigate to the website
driver = webdriver.Chrome()
base_url = "http://books.toscrape.com/catalogue/page-{}.html"
book_detail = []
page_number = 1

while True:
    driver.get(base_url.format(page_number))# Navigate to the current page
    time.sleep(1)# Wait for the page
    books = driver.find_elements(By.CLASS_NAME, 'product_pod')# Find all book elements on the current page

    # Extract titles and prices
    for book in books:
        title = book.find_element(By.TAG_NAME, 'h3').find_element(By.TAG_NAME, 'a').get_attribute('title')
        price = book.find_element(By.CLASS_NAME, 'price_color').text
        book_detail.append({'title': title, 'price': price})

    # Check if there is a next page. If there is, increment the page number.
    try:
        next_button = driver.find_element(By.CLASS_NAME, 'next')
        if next_button.is_displayed():
            page_number += 1
        else:
            break
    except:
        break

# Convert the detail to DataFrame using pandas
dataframe = pd.DataFrame(book_detail)

# Save the results to a CSV file
output_path = 'C:/Users/user/Desktop/data science advance/books.csv'
dataframe.to_csv(output_path, index=False)

# Close the browser
driver.quit()

# Show the dataframe
print(dataframe)



