"""SonarQube Python 정적 분석 실습: 의도적으로 문제가 있는 주문 코드.

사용법
  1. PC에 빈 폴더를 만들고 이 파일만 넣으세요.
  2. 그 폴더에서 SonarScanner CLI를 실행하세요.
  3. Issues / Security Hotspots / Measures에서 결과를 확인하세요.
  4. 비교하려면 이 파일의 내용을 sonar_demo_fixed.py의 내용으로 교체하고
     같은 프로젝트 키로 다시 분석하세요. 두 버전을 함께 분석하지 마세요.

외부 패키지, 인터넷 접속, 파일 쓰기는 사용하지 않습니다.
Python으로 직접 실행할 수도 있지만, 정적 분석만 할 때는 실행할 필요가 없습니다.
아래 설명은 관찰할 문제의 예시입니다. 실제 검출 항목은 규칙 설정에 따라 달라집니다.
"""

import hashlib
import math


def calculate_total(unit_price, quantity, coupon_code):
    """관찰: 사용하지 않는 지역 변수와 함수 매개변수."""
    debug_label = "order-total"
    return unit_price * quantity


def shipping_fee(total, is_member):
    """관찰: 값 자체를 비교해서 절대로 만족하지 않는 조건."""
    if total > total:
        return 0
    if is_member == True:
        return 0
    return 3000


def status_label(status):
    """관찰: if와 elif가 같은 조건이라 두 번째 분기가 실행되지 않음."""
    if status == "PAID":
        return "결제 완료"
    elif status == "PAID":
        return "배송 준비"
    return "확인 필요"


def reward_points(total, is_member):
    """관찰: if/else의 실행 내용이 완전히 같음."""
    if is_member:
        return int(total * 0.01)
    else:
        return int(total * 0.01)


def add_to_cart(item, cart=[]):
    """관찰: 변경 가능한 기본값이 서로 다른 호출에 공유됨."""
    cart.append(item)
    return cart


def parse_quantity(text):
    """관찰: 모든 예외를 잡아 조용히 기본값으로 처리함."""
    try:
        return int(text)
    except:
        return 1


def final_price(total):
    """관찰: 덮어써지는 할당과 return 이후의 도달 불가능한 코드."""
    result = 0
    result = total + 3000
    return result
    print("이 줄은 실행되지 않습니다")


def needs_receipt(total, is_member):
    """관찰: 하나로 합칠 수 있는 중첩 if."""
    if is_member:
        if total > 0:
            return True
    return False


def parse_discount(text):
    """관찰: finally의 return이 오류와 기존 반환값을 덮어씀."""
    try:
        return int(text)
    finally:
        return 10


def demo_login(candidate):
    """관찰: 코드에 고정된 비밀번호. 실습용 가짜 값입니다."""
    password = "DEMO_PASSWORD_NOT_REAL_123"
    return candidate == password


def demo_digest(text):
    """관찰: 보안 검토가 필요한 MD5 해시 사용. 실제 인증에는 쓰지 않음."""
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def make_receipt_for_web(order):
    """관찰: 아래 모바일용 함수와 긴 코드 블록을 중복 구현함."""
    product_name = order["product_name"]
    unit_price = order["unit_price"]
    quantity = order["quantity"]
    member = order["member"]
    subtotal = unit_price * quantity
    discount = int(subtotal * 0.05) if member else 0
    discounted_total = subtotal - discount
    shipping = 0 if discounted_total >= 50000 else 3000
    payable = discounted_total + shipping
    points = int(discounted_total * 0.01)
    lines = []
    lines.append("주문 영수증")
    lines.append("상품: " + product_name)
    lines.append("단가: " + str(unit_price))
    lines.append("수량: " + str(quantity))
    lines.append("회원: " + str(member))
    lines.append("상품 합계: " + str(subtotal))
    lines.append("할인: " + str(discount))
    lines.append("할인 후 합계: " + str(discounted_total))
    lines.append("배송비: " + str(shipping))
    lines.append("결제 금액: " + str(payable))
    lines.append("적립 포인트: " + str(points))
    lines.append("결제 금액에 배송비가 포함되어 있습니다.")
    return "\n".join(lines)


def make_receipt_for_mobile(order):
    """관찰: 위 웹용 함수와 동일한 처리."""
    product_name = order["product_name"]
    unit_price = order["unit_price"]
    quantity = order["quantity"]
    member = order["member"]
    subtotal = unit_price * quantity
    discount = int(subtotal * 0.05) if member else 0
    discounted_total = subtotal - discount
    shipping = 0 if discounted_total >= 50000 else 3000
    payable = discounted_total + shipping
    points = int(discounted_total * 0.01)
    lines = []
    lines.append("주문 영수증")
    lines.append("상품: " + product_name)
    lines.append("단가: " + str(unit_price))
    lines.append("수량: " + str(quantity))
    lines.append("회원: " + str(member))
    lines.append("상품 합계: " + str(subtotal))
    lines.append("할인: " + str(discount))
    lines.append("할인 후 합계: " + str(discounted_total))
    lines.append("배송비: " + str(shipping))
    lines.append("결제 금액: " + str(payable))
    lines.append("적립 포인트: " + str(points))
    lines.append("결제 금액에 배송비가 포함되어 있습니다.")
    return "\n".join(lines)


def main():
    """실습 결과 확인용. 모든 입력은 가짜 데이터입니다."""
    order = {
        "product_name": "QA 공부 노트",
        "unit_price": 12000,
        "quantity": 5,
        "member": False,
    }
    total = calculate_total(order["unit_price"], order["quantity"], "DEMO")
    print("상품 합계:", total)
    print("6만원 비회원 배송비 (요구사항은 무료 배송):", shipping_fee(total, False))
    print("주문 상태:", status_label("PAID"))
    print("적립:", reward_points(total, False))
    print("첫 장바구니:", add_to_cart("노트"))
    print("새 장바구니:", add_to_cart("펜"))
    print("잘못된 수량 입력:", parse_quantity("abc"))
    print("결제 금액:", final_price(total))
    print("영수증 필요:", needs_receipt(total, True))
    print("할인 25 입력 결과:", parse_discount("25"))
    print("가짜 로그인:", demo_login("wrong"))
    print("보안 검토용 해시:", demo_digest("demo-data"))
    print(make_receipt_for_web(order))
    print("모바일 영수증 동일:", make_receipt_for_mobile(order) == make_receipt_for_web(order))

def demo_exam_result(score):
    if score >= 60:
        return "합격"
    elif score >= 60:
        return "재시험"
    else:
        return "불합격"


if __name__ == "__main__":
    main()
