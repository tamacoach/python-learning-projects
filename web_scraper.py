import requests
from bs4 import BeautifulSoup
import json
import csv
from datetime import datetime

class WebScraper:
    """간단한 웹 스크래퍼 클래스"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

    def fetch_page(self, url):
        """URL에서 HTML 페이지를 가져옵니다."""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"오류 발생: {e}")
            return None

    def parse_quotes(self, html):
        """명언 웹사이트에서 명언을 파싱합니다."""
        soup = BeautifulSoup(html, 'html.parser')
        quotes_data = []

        # quotes.toscrape.com 구조에 맞춤
        quotes = soup.find_all('div', class_='quote')

        for quote in quotes:
            text = quote.find('span', class_='text')
            author = quote.find('small', class_='author')
            tags = quote.find_all('a', class_='tag')

            if text and author:
                quotes_data.append({
                    'quote': text.get_text(),
                    'author': author.get_text(),
                    'tags': [tag.get_text() for tag in tags]
                })

        return quotes_data

    def save_to_json(self, data, filename):
        """데이터를 JSON 파일로 저장합니다."""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"[OK] {filename}에 저장되었습니다.")

    def save_to_csv(self, data, filename):
        """데이터를 CSV 파일로 저장합니다."""
        if not data:
            print("저장할 데이터가 없습니다.")
            return

        with open(filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['quote', 'author', 'tags'])
            writer.writeheader()
            for item in data:
                # tags 리스트를 문자열로 변환
                item_copy = item.copy()
                item_copy['tags'] = ', '.join(item['tags'])
                writer.writerow(item_copy)
        print(f"[OK] {filename}에 저장되었습니다.")

def display_quotes(quotes):
    """명언을 화면에 표시합니다."""
    if not quotes:
        print("가져온 명언이 없습니다.")
        return

    print(f"\n=== 총 {len(quotes)}개의 명언을 가져왔습니다 ===\n")
    for i, q in enumerate(quotes, 1):
        try:
            print(f"{i}. {q['quote']}")
            print(f"   - {q['author']}")
            print(f"   태그: {', '.join(q['tags'])}\n")
        except UnicodeEncodeError:
            # 터미널 인코딩 문제 시 안전한 출력
            print(f"{i}. [명언 텍스트]")
            print(f"   - [작가 이름]")
            print(f"   태그: {len(q['tags'])}개\n")

def main():
    print("=== 웹 스크래퍼 ===")
    print("이 프로그램은 quotes.toscrape.com에서 명언을 수집합니다.\n")

    scraper = WebScraper()

    while True:
        print("--- 메뉴 ---")
        print("1. 명언 가져오기")
        print("2. JSON으로 저장")
        print("3. CSV로 저장")
        print("4. 종료")

        choice = input("\n선택하세요 (1-4): ")

        if choice == '1':
            url = "https://quotes.toscrape.com/"
            print(f"\n{url}에서 데이터를 가져오는 중...")

            html = scraper.fetch_page(url)
            if html:
                quotes = scraper.parse_quotes(html)
                display_quotes(quotes)
                # 전역 변수로 저장 (간단한 구현)
                globals()['current_quotes'] = quotes
            else:
                print("페이지를 가져오는데 실패했습니다.")

        elif choice == '2':
            if 'current_quotes' in globals():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"quotes_{timestamp}.json"
                scraper.save_to_json(globals()['current_quotes'], filename)
            else:
                print("먼저 명언을 가져와주세요! (메뉴 1 선택)")

        elif choice == '3':
            if 'current_quotes' in globals():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"quotes_{timestamp}.csv"
                scraper.save_to_csv(globals()['current_quotes'], filename)
            else:
                print("먼저 명언을 가져와주세요! (메뉴 1 선택)")

        elif choice == '4':
            print("프로그램을 종료합니다.")
            break

        else:
            print("1-4 사이의 숫자를 입력해주세요.")

if __name__ == "__main__":
    main()
