# 🌐 Voice Response System - 웹 대시보드

## 🚀 빠른 시작

### 1. 웹 앱 실행
```bash
streamlit run app.py
```

또는 편리한 스크립트 사용:
```bash
./start_web.sh
```

### 2. 브라우저 자동 열림
- 브라우저가 http://localhost:8501 에서 자동으로 열립니다
- 또는 수동으로 해당 주소 접속

---

## 🎯 웹 인터페이스 기능

### 📍 사이드바 (왼쪽)
- **Recording Duration**: 녹음 시간 슬라이더 (1~5초)
- **🎤 Start Recording**: 마이크 버튼 클릭 후 말하기
- **Last Result**: 마지막 인식 결과

### 📊 메인 대시보드
- **4개 Metrics 카드**:
  - Total Responses
  - Average Confidence
  - English Responses
  - Korean Responses

- **3개 Interactive 차트**:
  1. Classification Distribution (도넛 차트)
  2. Language Distribution (막대 그래프)
  3. Confidence Timeline (라인 그래프)

- **Recent Responses 테이블**:
  - 최근 10개 응답
  - 컬러 코딩 (YES/NO/Unknown)
  - CSV 다운로드 지원

---

## 🎤 사용 방법

### Step 1: 웹 앱 실행
```bash
cd voice_response_system
streamlit run app.py
```

### Step 2: 마이크 버튼 클릭
1. 사이드바에서 녹음 시간 설정
2. "🎤 Start Recording" 버튼 클릭

### Step 3: 말하기
- "yes", "예" (긍정)
- "no", "아니요" (부정)

### Step 4: 결과 확인
- 실시간 대시보드 업데이트
- 통계, 차트 자동 갱신

---

## 📁 프로젝트 구조

```
voice_response_system/
├── app.py                    # 🌐 Streamlit 웹 앱
├── main.py                   # 백엔드 로직
├── audio_recorder.py         # 오디오 녹음
├── classifier.py             # 음성 분류
├── database.py               # SQLite DB
├── noise_reducer.py          # 노이즈 제거
├── start_web.sh              # 실행 스크립트
└── WEB_APP_GUIDE.md          # 상세 가이드
```

---

## 🎨 대시보드 스크린샷 설명

```
┌─────────────────────────────────────────────────────────────┐
│                  🎤 Voice Response System                    │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  [Total: 25]  [Conf: 85.4%]  [EN: 15]  [KO: 10]            │
│                                                               │
│  ┌──────────────────┐         ┌──────────────────┐         │
│  │ Classification   │         │ Language         │         │
│  │ Distribution     │         │ Distribution     │         │
│  │    [Pie Chart]   │         │   [Bar Chart]    │         │
│  └──────────────────┘         └──────────────────┘         │
│                                                               │
│  ┌────────────────────────────────────────────────────┐   │
│  │         Confidence Over Time                       │   │
│  │                [Line Chart]                        │   │
│  └────────────────────────────────────────────────────┘   │
│                                                               │
│  📊 Recent Responses                                         │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ ID │ Classification │ Confidence │ Language │ Time│   │
│  │ 25 │ YES            │ 95.00%     │ EN       │ ... │   │
│  │ 24 │ NO             │ 88.00%     │ KO       │ ... │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚙️ 문제 해결

### 마이크 권한 오류 (macOS)
1. 시스템 설정 > 보안 및 개인 정보 보호
2. 마이크 권한 허용

### 포트 이미 사용 중
```bash
streamlit run app.py --server.port 8502
```

### 패키지 설치 오류
```bash
pip install -r requirements.txt --upgrade
```

---

## 💡 팁

1. **테스트**: 짧은 응답 (yes/no)이 더 정확함
2. **음량**: 충분한 음량으로 명확하게 발음
3. **환경**: 조용한 곳에서 사용
4. **마이크**: 좋은 마이크 사용 시 정확도 향상

---

## 🔗 관련 파일

- `app.py` - 웹 대시보드 메인 파일
- `WEB_APP_GUIDE.md` - 상세 사용 가이드
- `start_web.sh` - 빠른 실행 스크립트
- `requirements.txt` - 의존성 패키지

---

## ✅ 체크리스트

- [x] 웹 인터페이스 구현
- [x] 마이크 버튼으로 녹음 시작
- [x] 실시간 대시보드 업데이트
- [x] 통계 그래프 표시
- [x] 최근 응답 테이블
- [x] CSV 다운로드 기능
- [x] 반응형 디자인

**웹 앱 준비 완료! 🎉**

