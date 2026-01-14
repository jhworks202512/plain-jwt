# JWT 학습 프로젝트

JWT(JSON Web Token)의 핵심 원리를 학습하기 위한 최소한의 예제 모음입니다.

## 📚 학습 목표

- JWT의 구조 이해 (Header.Payload.Signature)
- SECRET_KEY의 중요성과 서명 검증 원리
- Access Token과 Refresh Token의 역할
- 토큰 만료 및 재발급 메커니즘

## 📁 파일 구조

```
test2/
├── main.py                      # 기본 JWT 생성/검증 예제
├── why_secret_key_important.py  # SECRET_KEY 중요성 시연
├── refresh_token_example.py     # Access/Refresh Token 시나리오
└── README.md
```

## 🚀 실행 방법

### 1. 기본 JWT 예제
```bash
uv run python main.py
```

가장 간단한 JWT 생성과 검증 과정을 보여줍니다.
- 토큰 생성
- 토큰 검증
- 잘못된 토큰 테스트

### 2. SECRET_KEY 중요성 예제
```bash
uv run python why_secret_key_important.py
```

SECRET_KEY가 왜 중요한지 실제 해킹 시나리오로 보여줍니다.
- 정상 토큰 발급
- 해커가 토큰 내용 확인 (누구나 가능)
- SECRET_KEY 없이 토큰 위조 시도 → 실패
- SECRET_KEY를 알면 토큰 위조 가능 → 성공

### 3. Refresh Token 시나리오
```bash
uv run python refresh_token_example.py
```

실제 서비스처럼 Access Token과 Refresh Token을 사용하는 전체 흐름을 보여줍니다.
- Access Token (3초) + Refresh Token (10초) 발급
- Access Token 만료 후 Refresh Token으로 재발급
- Refresh Token도 만료되면 다시 로그인 필요

## 🔑 핵심 개념

### JWT 구조
```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9  ← Header (알고리즘 정보)
.
eyJ1c2VyX2lkIjoxMjMsImVtYWlsIjoi...    ← Payload (실제 데이터)
.
pdM2HlY96_7AzynBmL_jycbT5A8R5vi...      ← Signature (서명)
```

### SECRET_KEY의 역할
- **서명 생성**: `HMAC(Header + Payload, SECRET_KEY)`
- **서명 검증**: 서버만 SECRET_KEY를 알고 있어 위조 불가능
- **보안**: SECRET_KEY가 노출되면 누구나 토큰 위조 가능

### Access Token vs Refresh Token

| 구분 | Access Token | Refresh Token |
|------|-------------|---------------|
| **용도** | API 요청/데이터 접근 | Access Token 재발급 |
| **만료 시간** | 짧음 (15분~1시간) | 김 (7일~30일) |
| **저장 위치** | localStorage or 메모리 | HttpOnly Cookie (권장) |
| **탈취 시 위험** | 짧은 시간만 악용 가능 | 긴 시간 악용 가능 |

### 인증 흐름

```
[로그인]
클라이언트 → 서버: ID/PW
서버 → 클라이언트: Access Token + Refresh Token

[API 요청]
클라이언트 → 서버: Access Token
서버: 검증 후 user_id 추출 → DB 조회 → 데이터 반환

[토큰 만료]
클라이언트 → 서버: 만료된 Access Token
서버: ❌ "토큰 만료"

클라이언트 → 서버: Refresh Token
서버: 검증 후 새로운 Access Token 발급

[Refresh Token도 만료]
클라이언트 → 서버: 만료된 Refresh Token
서버: ❌ "토큰 만료, 다시 로그인 필요"
```

## 🔐 보안 고려사항

### 토큰 저장 위치
- **localStorage**: 구현 간단하지만 XSS 공격에 취약
- **HttpOnly Cookie** ⭐ 권장: JavaScript 접근 불가, XSS 방어

### Refresh Token 관리
1. **방식 1**: Refresh Token 재사용 (간단)
2. **방식 2**: Refresh Token Rotation (보안 강화) ⭐ 권장
   - 사용할 때마다 새로운 Refresh Token 발급
   - 기존 Refresh Token은 DB에서 삭제
   - 탈취된 토큰 재사용 시 감지 가능

### 실전 적용
- HTTPS 필수
- SECRET_KEY는 환경변수로 관리
- Refresh Token은 DB에 저장하여 관리
- Rate Limiting으로 무차별 대입 공격 방어

## 📖 학습 순서 권장

1. `main.py` - JWT 기본 동작 원리
2. `why_secret_key_important.py` - SECRET_KEY의 중요성
3. `refresh_token_example.py` - 실전 토큰 관리

## 🛠️ 기술 스택

- Python 3.x
- PyJWT

## 💡 다음 단계

이 예제를 통해 JWT의 핵심 원리를 이해했다면:

1. **FastAPI Dependency 패턴** 학습
   - `Depends(get_current_user)`로 자동 인증 검증

2. **DB 연동**
   - Refresh Token을 DB에 저장
   - 로그아웃 구현 (Refresh Token 삭제)

3. **보안 강화**
   - HttpOnly Cookie 적용
   - CORS 설정
   - Refresh Token Rotation 구현

4. **실전 프로젝트**
   - 회원가입/로그인 API
   - 인증이 필요한 API 엔드포인트
   - 로그아웃 기능