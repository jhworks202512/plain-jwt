"""
JWT SECRET_KEY가 왜 중요한지 실제 예시로 이해하기
"""

import jwt


# 서버의 실제 SECRET_KEY (절대 노출되면 안됨!)
SERVER_SECRET_KEY = "my-secret-key-12345"
ALGORITHM = "HS256"


def create_token(user_id, email):
    """서버가 JWT 토큰 생성"""
    payload = {
        "user_id": user_id,
        "email": email
    }
    token = jwt.encode(payload, SERVER_SECRET_KEY, algorithm=ALGORITHM)
    return token


def verify_token(token):
    """서버가 JWT 토큰 검증"""
    try:
        payload = jwt.decode(token, SERVER_SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.InvalidTokenError:
        return None


if __name__ == "__main__":
    print("="*60)
    print("SECRET_KEY가 왜 중요한지 이해하기")
    print("="*60)
    
    # 1. 정상적인 토큰 생성 (일반 유저)
    print("\n[1] 서버가 정상적으로 토큰 발급")
    normal_token = create_token(user_id=123, email="user@example.com")
    print(f"토큰: {normal_token[:30]}...")
    
    result = verify_token(normal_token)
    print(f"검증 결과: ✅ user_id={result['user_id']}, email={result['email']}")
    
    
    # 2. 해커가 토큰 내용을 보고 admin으로 바꿔보려고 시도
    print("\n" + "="*60)
    print("\n[2] 해커가 토큰을 훔쳐서 내용을 확인")
    print(f"훔친 토큰: {normal_token[:30]}...")
    
    # 토큰 디코딩 (누구나 가능!)
    parts = normal_token.split('.')
    print(f"\n토큰은 3부분으로 구성:")
    print(f"  Header:    {parts[0][:20]}...")
    print(f"  Payload:   {parts[1][:20]}...")
    print(f"  Signature: {parts[2][:20]}...")
    
    # payload는 누구나 볼 수 있음
    decoded = jwt.decode(normal_token, options={"verify_signature": False})
    print(f"\n누구나 볼 수 있는 내용: {decoded}")
    print("→ 해커: '아, user_id를 999(admin)로 바꾸면 되겠네!'")
    
    
    # 3. 해커가 payload를 admin으로 바꿔서 토큰 위조 시도
    print("\n" + "="*60)
    print("\n[3] 해커가 SECRET_KEY 없이 토큰 위조 시도")
    
    fake_payload = {
        "user_id": 999,  # admin 권한
        "email": "hacker@example.com"
    }
    
    # 해커가 SECRET_KEY를 모르니까 임의의 키로 시도
    HACKER_GUESS_KEY = "wrong-key"
    fake_token = jwt.encode(fake_payload, HACKER_GUESS_KEY, algorithm=ALGORITHM)
    print(f"위조된 토큰: {fake_token[:30]}...")
    print(f"위조된 내용: {fake_payload}")
    
    # 서버에서 검증
    print("\n서버가 검증 시도...")
    result = verify_token(fake_token)
    if result:
        print(f"✅ 검증 성공: {result}")
    else:
        print("❌ 검증 실패! (Signature가 맞지 않음)")
        print("→ SECRET_KEY가 다르면 Signature가 달라서 서버가 거부함")
    
    
    # 4. SECRET_KEY를 알면 어떻게 되는지
    print("\n" + "="*60)
    print("\n[4] 만약 해커가 SECRET_KEY를 알아냈다면?")
    
    # 해커가 SECRET_KEY를 알고 있다고 가정
    admin_payload = {
        "user_id": 999,
        "email": "admin@hacker.com"
    }
    
    # 서버의 SECRET_KEY로 위조
    forged_token = jwt.encode(admin_payload, SERVER_SECRET_KEY, algorithm=ALGORITHM)
    print(f"위조된 토큰: {forged_token[:30]}...")
    print(f"위조된 내용: {admin_payload}")
    
    # 서버에서 검증
    print("\n서버가 검증 시도...")
    result = verify_token(forged_token)
    if result:
        print(f"✅ 검증 성공! user_id={result['user_id']}, email={result['email']}")
        print("→ SECRET_KEY만 알면 어떤 토큰도 만들 수 있음!")
        print("→ 그래서 SECRET_KEY는 절대 노출되면 안됨!")
    
    
    # 5. 결론
    print("\n" + "="*60)
    print("\n[결론]")
    print("1. JWT의 Header와 Payload는 누구나 볼 수 있음 (단순 base64)")
    print("2. 하지만 Signature는 SECRET_KEY로만 만들 수 있음")
    print("3. 서버는 Signature를 검증해서 '이 토큰이 진짜인지' 확인")
    print("4. SECRET_KEY 없이는 올바른 Signature를 만들 수 없음")
    print("5. 그래서 SECRET_KEY가 노출되면 → 누구나 위조 토큰 생성 가능")
    print("="*60)