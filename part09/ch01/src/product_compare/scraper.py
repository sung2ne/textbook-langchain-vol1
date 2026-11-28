import requests
from bs4 import BeautifulSoup
from .models import Product
from typing import Optional
import re


class ProductScraper:
    def __init__(self, use_llm: bool = False):
        self.use_llm = use_llm
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        if use_llm:
            from langchain_ollama import ChatOllama
            self.llm = ChatOllama(model="llama3.2")

    def fetch(self, url: str) -> Optional[str]:
        """URL에서 HTML 가져오기"""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            # 헤더에 charset이 없으면 requests가 ISO-8859-1로 읽어 한글이 깨지므로 본문으로 인코딩을 추정
            response.encoding = response.apparent_encoding
            return response.text
        except Exception as e:
            print(f"페이지 로드 실패: {e}")
            return None

    def extract(self, html: str, url: str = "") -> Optional[Product]:
        """HTML에서 상품 정보 추출"""
        # 규칙 기반 추출
        product = self._extract_rules(html, url)

        if product and product.name and product.price > 0:
            return product

        # LLM 사용 설정시 LLM 추출 시도
        if self.use_llm:
            return self._extract_llm(html, url)

        return product

    def scrape(self, url: str) -> Optional[Product]:
        """URL에서 상품 정보 스크래핑"""
        html = self.fetch(url)
        if not html:
            return None

        return self.extract(html, url)

    def _extract_rules(self, html: str, url: str) -> Optional[Product]:
        """규칙 기반 추출"""
        soup = BeautifulSoup(html, "html.parser")

        # 상품명
        name = self._find_text(soup, [
            "h1.product-title",
            "h1.product-name",
            ".product-title h1",
            "h1",
        ])

        if not name:
            return None

        # 가격
        price_text = self._find_text(soup, [
            ".product-price",
            ".price",
            ".sale-price",
        ])
        price = self._clean_price(price_text) if price_text else 0

        # 설명
        description = self._find_text(soup, [
            ".product-description",
            ".description",
        ])
        description = description[:500] if description else ""

        # 스펙
        specs = self._extract_specs(soup)

        return Product(
            name=name,
            price=price,
            url=url,
            description=description,
            specs=specs
        )

    def _extract_llm(self, html: str, url: str) -> Optional[Product]:
        """LLM 기반 추출"""
        from langchain_core.prompts import ChatPromptTemplate
        from langchain_core.output_parsers import JsonOutputParser

        soup = BeautifulSoup(html, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)[:3000]

        prompt = ChatPromptTemplate.from_template("""
웹 페이지에서 상품 정보를 추출하세요.

내용:
{text}

JSON 형식:
{{"name": "상품명", "price": 숫자, "description": "설명", "specs": {{"key": "value"}}}}
JSON만 출력하세요.
""")

        chain = prompt | self.llm | JsonOutputParser()

        try:
            result = chain.invoke({"text": text})
            if result and result.get("name"):
                return Product(
                    name=result["name"],
                    price=result.get("price", 0),
                    url=url,
                    description=result.get("description", ""),
                    specs=result.get("specs", {})
                )
        except Exception:
            pass

        return None

    def _find_text(self, soup, selectors: list) -> Optional[str]:
        """여러 선택자로 텍스트 찾기"""
        for selector in selectors:
            elem = soup.select_one(selector)
            if elem:
                return elem.get_text(strip=True)
        return None

    def _clean_price(self, price_text: str) -> int:
        """가격 문자열을 숫자로 변환"""
        numbers = re.findall(r'\d+', price_text.replace(',', ''))
        return int(''.join(numbers)) if numbers else 0

    def _extract_specs(self, soup) -> dict:
        """스펙 테이블 추출"""
        specs = {}
        table = soup.select_one(".product-specs, .specs, table.specifications")

        if table:
            for row in table.select("tr"):
                cells = row.select("th, td")
                if len(cells) >= 2:
                    key = cells[0].get_text(strip=True)
                    value = cells[1].get_text(strip=True)
                    if key and value:
                        specs[key] = value

        return specs


# 파일 끝: 앞에서 덧붙인 TEST_HTML_1 ~ TEST_HTML_3 정의를 그대로 둡니다


# 테스트용 HTML
TEST_HTML_1 = """
<!DOCTYPE html>
<html>
<head><title>스마트폰 상품 페이지</title></head>
<body>
    <h1 class="product-title">갤럭시 S24 울트라 256GB</h1>
    <p class="product-price">1,650,000원</p>
    <p class="product-description">
        삼성의 최신 플래그십 스마트폰. 6.8인치 다이나믹 AMOLED 디스플레이와
        2억 화소 카메라를 탑재했습니다. Galaxy AI로 더 스마트해진 기능을 경험하세요.
    </p>
    <table class="product-specs">
        <tr><th>디스플레이</th><td>6.8인치 QHD+ Dynamic AMOLED 2X</td></tr>
        <tr><th>프로세서</th><td>Snapdragon 8 Gen 3</td></tr>
        <tr><th>RAM</th><td>12GB</td></tr>
        <tr><th>저장용량</th><td>256GB</td></tr>
        <tr><th>배터리</th><td>5000mAh</td></tr>
        <tr><th>카메라</th><td>200MP + 12MP + 50MP + 10MP</td></tr>
    </table>
</body>
</html>
"""

TEST_HTML_2 = """
<!DOCTYPE html>
<html>
<head><title>노트북 상품 페이지</title></head>
<body>
    <h1 class="product-title">맥북 프로 14인치 M3 Pro</h1>
    <p class="product-price">2,890,000원</p>
    <p class="product-description">
        Apple M3 Pro 칩 탑재. 전문가를 위한 노트북.
        18시간 배터리 지속 시간과 Liquid Retina XDR 디스플레이.
    </p>
    <table class="product-specs">
        <tr><th>디스플레이</th><td>14.2인치 Liquid Retina XDR</td></tr>
        <tr><th>프로세서</th><td>Apple M3 Pro (11코어 CPU, 14코어 GPU)</td></tr>
        <tr><th>메모리</th><td>18GB</td></tr>
        <tr><th>저장용량</th><td>512GB SSD</td></tr>
        <tr><th>배터리</th><td>최대 18시간</td></tr>
        <tr><th>무게</th><td>1.61kg</td></tr>
    </table>
</body>
</html>
"""

TEST_HTML_3 = """
<!DOCTYPE html>
<html>
<head><title>태블릿 상품 페이지</title></head>
<body>
    <h1 class="product-title">아이패드 프로 12.9인치 M2</h1>
    <p class="product-price">1,729,000원</p>
    <p class="product-description">
        M2 칩으로 더 강력해진 아이패드 프로. 12.9인치 Liquid Retina XDR 디스플레이.
        Apple Pencil 호버 기능으로 더 정밀한 작업이 가능합니다.
    </p>
    <table class="product-specs">
        <tr><th>디스플레이</th><td>12.9인치 Liquid Retina XDR</td></tr>
        <tr><th>프로세서</th><td>Apple M2</td></tr>
        <tr><th>저장용량</th><td>256GB</td></tr>
        <tr><th>연결</th><td>Wi-Fi 6E</td></tr>
        <tr><th>카메라</th><td>12MP 와이드 + 10MP 울트라 와이드</td></tr>
        <tr><th>무게</th><td>682g</td></tr>
    </table>
</body>
</html>
"""
