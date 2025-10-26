# 🌐 웹 대시보드 사용 가이드

## 📦 필요한 패키지 설치

```bash
pip install -r requirements.txt
```

## 🚀 웹 앱 실행

```bash
streamlit run app.py
```

브라우저가 자동으로 열립니다. (보통 http://localhost:8501)

---

## 🎯 웹 앱 기능

### 1. 📍 사이드바 (왼쪽)
- **Recording Duration 슬라이더**: 녹음 시간 조절 (1~5초)
- **🎤 Start Recording 버튼**: 음성 인식 시작
- **Last Result**: 마지막 인식 결과 표시

### 2. 📊 메인 대시보드
- **Metrics (상단 카드 4개)**:
  - Total Responses: 전체 응답 수
  - Average Confidence: 평균 신뢰도
  - English: 영어 응답 수
  - Korean: 한국어 응답 수

- **📈 Charts (차트 3개)**:
  1. **Classification Distribution**: Yes/No/Unknown 분포 (도넛 차트)
  2. **Language Distribution**: 언어별 분포 (막대 그래프)
  3. **Confidence Over Time**: 시간에 따른 신뢰도 변화 (라인 그래프)

- **📋 Recent Responses 테이블**:
  - 최근 10개 응답 표시
  - 컬러 코딩: YES(초록), NO(빨강), Unknown(노랑)
  - ID, Classification, Confidence, Language, Timestamp

### 3. 📥 다운로드 기능
- CSV 파일로 최근 응답 다운로드 가능

---

## 🎤 사용 방법

### 1. 웹 앱 실행
```bash
cd /Users/namseunghyeon/PycharmProjects/PythonProject/voice_response_system
streamlit run app.py
```

### 2. 음성 인식 시작
1. 사이드바에서 녹음 시간 조절 (기본 2초)
2. **🎤 Start Recording** 버튼 클릭
3. 마이크 권한 허용 (최초 1회)
4. "yes", "no", "예", "아니요" 등 말하기
5. 결과 자동 표시

### 3. 결과 확인
- 실시간으로 대시보드 업데이트
- 통계, 차트, 테이블 자동 갱신

---

## 🎨 대시보드 스크린샷 설명

### 상단 Metrics
```
┌──────────┬──────────┬──────────┬──────────┐
│ Total    │ Avg Conf │ English  │ Korean   │
│ 25       │ 85.4%    │ 15       │ 10       │
└──────────┴──────────┴──────────┴──────────┘
```

### 중단 Charts
```
┌───────────────────┬───────────────────┐
│ Classification    │ Language          │
│ Distribution      │ Distribution      │
│ (Pie Chart)       │ (Bar Chart)       │
└───────────────────┴───────────────────┘
```

### 하단 Table
```
┌──────────────────────────────────────────────────┐
│ ID │ Classification │ Confidence │ Language │    │
├────┼────────────────┼────────────┼──────────┤    │
│ 25 │ YES            │ 95.00%     │ EN       │    │
│ 24 │ NO             │ 88.00%     │ KO       │    │
│ 23 │ YES            │ 100.00%    │ EN       │    │
└──────────────────────────────────────────────────┘
```

---

## 🔧 문제 해결

### 마이크 권한 오류
```bash
# macOS 권한 확인
# 시스템 설정 > 보안 및 개인 정보 보호 > 마이크
```

### 포트 이미 사용 중
```bash
# 다른 포트 사용
streamlit run app.py --server.port 8502
```

### 브라우저 자동 열림 안됨
```
수동으로 http://localhost:8501 접속
```

---

## 📱 기능 상세

### 실시간 업데이트
- 새 녹음을 추가하면 자동으로 대시보드 갱신
- 차트와 테이블 실시간 업데이트

### 데이터 내보내기
- CSV 파일 다운로드 지원
- 엑셀에서 추가 분석 가능

### 반응형 디자인
- 다양한 화면 크기 지원
- 모바일 기기에서도 사용 가능

---

## 💡 팁

1. **테스트할 때**: 짧은 응답 (yes, no)이 더 정확합니다
2. **고음질 마이크**: 더 정확한 인식률
3. **조용한 환경**: 배경 소음 최소화
4. **명확한 발음**: 충분한 음량으로 말하기

---

## 🔗 관련 파일

- `app.py`: Streamlit 웹 애플리케이션
- `main.py`: 백엔드 로직
- `database.py`: SQLite 데이터베이스
- `classifier.py`: 음성 분류 모듈

