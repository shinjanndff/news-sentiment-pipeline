import os
import time
import random
import pandas as pd
import matplotlib.pyplot as plt
from tqdm import tqdm
# 주차별로 구현하면서 아래 라이브러리 주석을 해제하세요.
# from bs4 import BeautifulSoup
# from konlpy.tag import Okt
# from wordcloud import WordCloud

class NewsSentimentPipeline:
    def __init__(self, keyword, max_pages=3):
        self.keyword = keyword
        self.max_pages = max_pages
        self.raw_data = []
        self.processed_df = None

        # Fake User-Agent 예시 (IP 차단 방지)
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

    # ==========================================
    # [1단계] 뉴스 링크 및 기본 정보 수집 (2주차)
    # ==========================================
    def fetch_news_links(self):
        print(f"🔍 '{self.keyword}' 관련 뉴스 링크 수집을 시작합니다. (목표: {self.max_pages}페이지)")

        for page in tqdm(range(1, self.max_pages + 1), desc="페이지 수집 중"):
            time.sleep(random.uniform(1.0, 2.5))

            # 임시 데이터 적재 구조
            mock_title = f"{self.keyword} 관련 뉴스 제목 {page}"
            mock_url = f"https://news.naver.com/mock_link_{page}"
            mock_date = f"2026-06-{10+page}" 

            self.raw_data.append({
                "title": mock_title,
                "url": mock_url,
                "date": mock_date
            })

        self.processed_df = pd.DataFrame(self.raw_data)
        self.processed_df.drop_duplicates(subset=['title'], inplace=True)
        print(f"✅ 수집 완료 (중복 제거 후 총 {len(self.processed_df)}건)")

    # ==========================================
    # [2단계] 본문 수집 및 광고성 기사 필터링 (2주차)
    # ==========================================
    def fetch_contents_and_clean(self):
        print("📰 기사 본문 수집 및 1차 정제를 시작합니다.")
        contents = []

        for idx, row in tqdm(self.processed_df.iterrows(), total=len(self.processed_df), desc="본문 파싱 중"):
            time.sleep(random.uniform(0.5, 1.5))
            try:
                raw_content = "본 과제는 자동화 파이프라인을 구축하는 4학년 기말 프로젝트이다."

                if "무단전재" in raw_content or "기자 모집" in raw_content:
                    raw_content = ""

                contents.append(raw_content)
            except Exception as e:
                contents.append("")
                continue

        self.processed_df['content'] = contents
        self.processed_df = self.processed_df[self.processed_df['content'] != ""]

    # ==========================================
    # [3단계] 텍스트 전처리 및 감정 분석 (3주차)
    # ==========================================
    def analyze_sentiment(self):
        print("🧠 형태소 분석 및 감정 점수 산출을 시작합니다.")

        sentiment_scores = []
        sentiment_labels = []

        for idx, row in tqdm(self.processed_df.iterrows(), total=len(self.processed_df), desc="감정 분석 중"):
            score = random.choice([1, -1, 0]) 
            sentiment_scores.append(score)

            if score > 0:
                sentiment_labels.append("긍정")
            elif score < 0:
                sentiment_labels.append("부정")
            else:
                sentiment_labels.append("중립")

        self.processed_df['sentiment_score'] = sentiment_scores
        self.processed_df['sentiment_label'] = sentiment_labels

    # ==========================================
    # [4단계] 시각화 및 자동 리포트 파일 저장 (3~4주차)
    # ==========================================
    def generate_outputs(self):
        print("📊 결과 파일 및 시각화 리포트를 생성합니다.")
        os.makedirs(f"./output_{self.keyword}", exist_ok=True)
        base_path = f"./output_{self.keyword}"

        self.processed_df.to_csv(f"{base_path}/sentiment_result.csv", index=False, encoding='utf-8-sig')

        counts = self.processed_df['sentiment_label'].value_counts()
        plt.figure(figsize=(6,6))

        # 한글 깨짐 방지 기본 설정 (Windows: Malgun Gothic)
        plt.rcParams['font.family'] = 'Malgun Gothic'
        plt.rcParams['axes.unicode_minus'] = False

        plt.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=90, colors=['#4CAF50', '#F44336', '#9E9E9E'])
        plt.title(f"'{self.keyword}' 여론 감정 분포")
        plt.savefig(f"{base_path}/sentiment_pie_chart.png")
        plt.close()

        print(f"🎉 모든 결과물이 '{base_path}' 폴더에 안전하게 저장되었습니다.")

    def run(self):
        start_time = time.time()
        self.fetch_news_links()
        self.fetch_contents_and_clean()
        self.analyze_sentiment()
        self.generate_outputs()
        end_time = time.time()
        print(f"⏱️ 총 소요 시간: {end_time - start_time:.2f}초")

if __name__ == "__main__":
    target_keyword = input("분석할 뉴스 키워드를 입력하세요: ")
    pipeline = NewsSentimentPipeline(keyword=target_keyword, max_pages=3)
    pipeline.run()
