"""
JWT 토큰 생성/검증 - 가장 기본적인 예제
"""

import jwt


# JWT 생성에 필요한 파라미터들
SECRET_KEY = "my-secret-key"  # 비밀키 (서버만 알고 있어야 함)
ALGORITHM = "HS256"            # 암호화 알고리즘


def create_token(user_id, email):
    """JWT 토큰 생성"""
    payload = {
        "user_id": user_id,
        "email": email
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


def decode_token(token):
    """JWT 토큰 검증 및 디코딩"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.InvalidTokenError:
        return None


if __name__ == "__main__":
    # 1. 토큰 생성
    print("1. 토큰 생성")
    token = create_token(user_id=123, email="test@example.com")
    print(f"토큰(앞 10자리): {token[:10]}...\n")
    
    # 2. 토큰 검증
    print("2. 토큰 검증")
    print(f"검증할 토큰(앞 10자리): {token[:10]}...")
    payload = decode_token(token)
    if payload:
        print(f"✅ 검증 성공")
        print(f"user_id: {payload['user_id']}")
        print(f"email: {payload['email']}\n")
    
    # 3. 잘못된 토큰 테스트
    print("3. 잘못된 토큰 테스트")
    fake_token = "fake.token.here"
    print(f"검증할 토큰(앞 10자리): {fake_token[:10]}...")
    result = decode_token(fake_token)
    print(f"{'✅' if result else '❌'} 검증 {'성공' if result else '실패'}")