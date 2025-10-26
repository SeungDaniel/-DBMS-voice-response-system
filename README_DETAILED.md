# 상세 시스템 동작 설명

## 🎯 프로젝트 목표
DBMS 수업용 SQL 기반 자동 음성 응답 시스템

---

## 📝 음성 입력 시 기록되는 내용

### 1. 오디오 녹음 (audio_recorder.py)
```
✅ 마이크에서 2초간 음성 녹음
✅ 샘플링 레이트: 16kHz
✅ 채널: 모노 (1채널)
✅ 포맷: 16-bit PCM
✅ 저장 형식: WAV 파일
```

### 2. 노이즈 제거 (noise_reducer.py)
```
✅ AI 기반 노이즈 감소 (noisereduce 라이브러리)
✅ 스펙트럼 게이팅 적용
✅ 오디오 정규화 (-1.0 ~ 1.0 범위)
✅ 배경 소음 80% 제거
```

### 3. 분류 과정 (classifier.py)

#### 분류 기준:
1. **음성 인식**: Google Speech Recognition API 사용
   - 영어: 'yes', 'yeah', 'yep', 'sure', 'correct'
   - 한국어: '예', '네', '그래', '맞습니다'
   - 부정: 'no', 'nope', '아니', '아니요', '틀려'

2. **언어 감지**: 
   - 한글 유니코드 범위 (0xAC00 ~ 0xD7A3) 감지
   - 한국어 문자 발견 → 'ko'
   - 영어 텍스트만 → 'en'

3. **신뢰도 계산**:
   ```python
   confidence = (매칭된 키워드 수) / (전체 매칭 키워드)
   ```
   - 예: "yes yeah sure" → yes_count=3, total=3, confidence=1.0
   - 예: "yes no" → yes_count=1, no_count=1, confidence=0.5 (무승부)

### 4. 데이터베이스 저장 (database.py)

#### SQL 스키마:
```sql
CREATE TABLE responses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 자동 타임스탬프
    classification TEXT NOT NULL,                 -- 'yes', 'no', 'unknown'
    confidence REAL,                               -- 0.0 ~ 1.0
    language TEXT,                                 -- 'en', 'ko', NULL
    audio_file TEXT,                               -- WAV 파일 경로
    notes TEXT                                     -- 인식된 텍스트
)
```

#### 저장되는 데이터:
```python
{
    'id': 1,
    'timestamp': '2024-10-26 21:45:30',
    'classification': 'yes',
    'confidence': 0.85,
    'language': 'en',
    'audio_file': 'recordings/recording_20241026_214530.wav',
    'notes': 'yes sure'
}
```

---

## 🔍 분류 기준 상세

### Yes 분류 키워드
| 언어 | 키워드 |
|------|--------|
| 영어 | yes, yeah, yep, yup, correct, right, affirmative, sure |
| 한국어 | 예, 네, 맞아, 맞습니다, 그래, 응, 옙 |

### No 분류 키워드
| 언어 | 키워드 |
|------|--------|
| 영어 | no, nope, nah, incorrect, wrong, negative |
| 한국어 | 아니, 아니요, 아닙니다, 틀려, 틀렸어, 아뇨 |

---

## 📊 DBMS 기능 구현

### SQL INSERT (데이터 저장)
```python
INSERT INTO responses (classification, confidence, language, audio_file, notes)
VALUES ('yes', 0.85, 'en', 'recordings/recording.wav', 'yes sure')
```

### SQL SELECT (데이터 조회)
```python
# 전체 조회
SELECT * FROM responses ORDER BY id DESC

# 분류별 통계
SELECT COUNT(*) FROM responses WHERE classification = 'yes'

# 언어별 통계
SELECT COUNT(*) FROM responses WHERE language = 'en'

# 평균 신뢰도
SELECT AVG(confidence) FROM responses WHERE confidence IS NOT NULL
```

---

## 🧪 사용 예시

### 1. 음성 입력 테스트
```bash
python main.py
# 마이크에 "yes" 또는 "예" 말하기
```

**출력:**
```
==================================================
CLASSIFICATION RESULT
==================================================
Classification: YES
Confidence: 100.00%
Language: EN
Recognized: 'yes'
Record ID: 1
==================================================
```

### 2. 통계 조회
```bash
python main.py --stats
```

**출력:**
```
============================================================
VOICE RESPONSE STATISTICS
============================================================
Total Responses: 10

By Classification:
  Yes: 7
  No: 2
  Unknown: 1

By Language:
  English: 6
  Korean: 3

Average Confidence: 82.50%
============================================================
```

### 3. 최근 응답 조회
```bash
python main.py --recent 5
```

**출력:**
```
----------------------------------------------------------------------------------------------------
ID    Timestamp              Classification   Conf.    Lang  
----------------------------------------------------------------------------------------------------
10    2024-10-26 21:45:30    YES              1.00      EN    
9     2024-10-26 21:44:15    NO               0.85      KO    
8     2024-10-26 21:43:00    YES              0.75      EN    
7     2024-10-26 21:41:30    UNKNOWN          0.00      ?     
6     2024-10-26 21:40:00    YES              1.00      KO    
----------------------------------------------------------------------------------------------------
```

---

## 📂 프로젝트 구조

```
voice_response_system/
├── audio_recorder.py      # 마이크 녹음 (PyAudio)
├── noise_reducer.py       # AI 노이즈 제거 (noisereduce)
├── classifier.py          # Yes/No + 언어 분류 (Google API)
├── database.py            # SQLite CRUD
├── main.py                # 통합 애플리케이션
├── requirements.txt       # 의존성 패키지
└── README.md              # 사용 설명서

# 런타임 생성 파일
├── voice_responses.db     # SQLite 데이터베이스
└── recordings/            # 녹음된 WAV 파일들
```

---

## ✅ 과제 요구사항 충족도

| 요구사항 | 구현 상태 | 설명 |
|---------|---------|------|
| 마이크 음성 녹음 | ✅ 완료 | audio_recorder.py |
| AI 노이즈 제거 | ✅ 완료 | noisereduce 라이브러리 |
| Yes/No 분류 | ✅ 완료 | Google Speech Recognition |
| 언어 분류 | ✅ 완료 | 영어/한국어 자동 감지 |
| SQLite 저장 | ✅ 완료 | DATETIME 타임스탬프 사용 |
| 신뢰도 저장 | ✅ 완료 | REAL 타입 (0.0~1.0) |
| 결과 조회/표시 | ✅ 완료 | SELECT 쿼리, 통계 표시 |
| 텍스트 기록 | ✅ 완료 | 인식된 텍스트 저장 |

---

## 🎓 DBMS 수업 핵심 개념

1. **PRIMARY KEY**: id 필드 (AUTOINCREMENT)
2. **DATETIME**: timestamp 필드 (DEFAULT CURRENT_TIMESTAMP)
3. **REAL**: confidence 필드 (부동소수점)
4. **INSERT**: 분류 결과 저장
5. **SELECT**: 통계 쿼리 (COUNT, AVG)
6. **ORDER BY**: 최신순 정렬
7. **WHERE**: 필터링 (분류, 언어별)

