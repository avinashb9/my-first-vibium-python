from vibium import browser_sync as browser

# launch a new browser instance
vibe = browser.launch()

# navigate to a URL
vibe.go("https://www.example.com")
print("Navigated to https://www.example.com")


#Take Screenshot
png = vibe.screenshot()

with open("screenshot.png", "wb") as f:
    f.write(png)

print("Screenshot saved to screenshot.png")

#find and click the link
link = vibe.find("a")
print("Found link: ", link.text())
link.click()
print("Clicked link!!! ")


#Close the browser
vibe.close()
print("Browser closed")