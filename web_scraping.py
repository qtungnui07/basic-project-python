import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL trang cần thu thập
url = "https://vnexpress.net/ong-trump-my-va-nga-nhat-tri-phan-lon-ve-nhuong-bo-lanh-tho-4927587.html"

# Gửi request lấy HTML
response = requests.get(url)
response.encoding = 'utf-8'
html_content = response.text

# Phân tích HTML bằng BeautifulSoup
soup = BeautifulSoup(html_content, "html.parser")

# Tìm các thẻ chứa tiêu đề bài báo
articles = soup.find_all("h3", class_="title-news")
articles = soup.find_all("p", class_="Normal")
# Tìm tất cả các thẻ h1-h5 và p
articles = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'p'])


data = []
for article in articles:
    title = article.get_text(strip=True)
    link_tag = article.find("a")
    link = link_tag["href"] if link_tag else None
    data.append({"title": title, "link": link})

# Chuyển thành DataFrame
df = pd.DataFrame(data)

# Lưu thành CSV
df.to_csv("vnexpress_articles.csv", index=False, encoding="utf-8-sig")

print("✅ Đã lưu dữ liệu vào vnexpress_articles.csv")
