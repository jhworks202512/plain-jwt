"""
Access Token과 Refresh Token 시나리오
- Access Token: 3초 만료
- Refresh Token: 10초 만료
"""

import jwt
import time
from datetime import datetime, timedelta


SECRET_KEY = "my-secret-key"
ALGORITHM = "HS256"


def create_access_token(user_id):
    """Access Token 생성 (3초 만료)"""
    payload = {
        "user_id": user_id,
        "type": "access",
        "exp": datetime.utcnow() + timedelta(seconds=3)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def create_refresh_token(user_id):
    """Refresh Token 생성 (10초 만료)"""
    payload = {
        "user_id": user_id,
        "type": "refresh",
        "exp": datetime.utcnow() + timedelta(seconds=10)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(token, expected_type):
    """토큰 검증"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload.get("type") != expected_type:
            return None, "토큰 타입이 맞지 않음"
        return payload, None
    except jwt.ExpiredSignatureError:
        return None, "토큰 만료됨"
    except jwt.InvalidTokenError:
        return None, "유효하지 않은 토큰"


def api_request(access_token):
    """API 요청 (Access Token 필요)"""
    payload, error = verify_token(access_token, "access")
    if error:
        return None, error
    return f"user_id={payload['user_id']}의 데이터", None


def refresh_access_token(refresh_token):
    """Refresh Token으로 새로운 Access Token 발급"""
    payload, error = verify_token(refresh_token, "refresh")
    if error:
        return None, error
    # 새로운 Access Token 발급
    new_access_token = create_access_token(payload['user_id'])
    return new_access_token, None


if __name__ == "__main__":
    print("=" * 60)
    print("Access Token & Refresh Token 시나리오")
    print("=" * 60)
    
    # 1. 로그인 - 두 개의 토큰 발급
    print("\n[1] 로그인: Access Token(3초) + Refresh Token(10초) 발급")
    user_id = 123
    access_token = create_access_token(user_id)
    refresh_token = create_refresh_token(user_id)
    print(f"Access Token:  {access_token[:30]}...")
    print(f"Refresh Token: {refresh_token[:30]}...")
    
    # 2. 즉시 API 요청 (성공)
    print("\n[2] 즉시 API 요청")
    data, error = api_request(access_token)
    if data:
        print(f"✅ 성공: {data}")
    else:
        print(f"❌ 실패: {error}")
    
    # 3. 3초 대기 후 API 요청 (Access Token 만료로 실패)
    print("\n[3] 3초 대기 후 API 요청...")
    time.sleep(3)
    data, error = api_request(access_token)
    if data:
        print(f"✅ 성공: {data}")
    else:
        print(f"❌ 실패: {error}")
    
    # 4. Refresh Token으로 새로운 Access Token 발급
    print("\n[4] Refresh Token으로 새로운 Access Token 발급")
    new_access_token, error = refresh_access_token(refresh_token)
    if new_access_token:
        print(f"✅ 발급 성공: {new_access_token[:30]}...")
        access_token = new_access_token
    else:
        print(f"❌ 발급 실패: {error}")
    
    # 5. 새로운 Access Token으로 API 요청 (성공)
    print("\n[5] 새로운 Access Token으로 API 요청")
    data, error = api_request(access_token)
    if data:
        print(f"✅ 성공: {data}")
    else:
        print(f"❌ 실패: {error}")
    
    # 6. 7초 더 대기 (총 10초 경과 - Refresh Token도 만료)
    print("\n[6] 7초 더 대기... (Refresh Token도 만료됨)")
    time.sleep(7)
    
    # 7. Access Token 만료 후 Refresh Token으로 재발급 시도 (실패)
    print("\n[7] 다시 3초 대기 후 API 요청...")
    time.sleep(3)
    data, error = api_request(access_token)
    print(f"❌ API 요청 실패: {error}")
    
    print("\n[8] Refresh Token으로 재발급 시도")
    new_access_token, error = refresh_access_token(refresh_token)
    if new_access_token:
        print(f"✅ 발급 성공: {new_access_token[:30]}...")
    else:
        print(f"❌ 발급 실패: {error}")
    
    # 8. 해결책
    print("\n" + "=" * 60)
    print("[해결책]")
    print("Refresh Token도 만료되면 → 다시 로그인해야 합니다!")
    print("\n로그인 시뮬레이션...")
    access_token = create_access_token(user_id)
    refresh_token = create_refresh_token(user_id)
    print(f"새로운 Access Token:  {access_token[:30]}...")
    print(f"새로운 Refresh Token: {refresh_token[:30]}...")
    
    data, error = api_request(access_token)
    if data:
        print(f"✅ API 요청 성공: {data}")
    
    print("=" * 60)
    print("\n[정리]")
    print("1. Access Token 만료 → Refresh Token으로 재발급")
    print("2. Refresh Token도 만료 → 다시 로그인 필요")
    print("3. 실제 서비스: Access 15분, Refresh 7~30일")
    print("=" * 60)