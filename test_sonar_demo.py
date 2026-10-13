"""SonarQube 커버리지 실습용 테스트.

배치: 기존 sonar_demo.py와 이 파일을 같은 폴더에 저장합니다.
설치: py -m pip install pytest pytest-cov coverage
실행: py -m pytest test_sonar_demo.py --cov=sonar_demo --cov-report=term-missing --cov-report=xml

의도적으로 문제가 있는 원본에서는 18개 중 10개 테스트가 실패합니다.
이는 설치 오류가 아니라 아래 요구사항과 코드 동작이 다르기 때문입니다.
테스트 실패가 있어도 위 pytest-cov 명령은 coverage.xml을 생성합니다.
원본 내용을 sonar_demo_fixed.py 내용으로 교체하면 18개가 통과합니다.
기본값을 공유하는 장바구니 테스트가 이전 테스트의 상태에 영향을 받지
않도록, 테스트 시작마다 모듈을 새로 로드합니다.

요구사항
  * 5만원 이상 또는 회원 주문은 무료 배송. 나머지 배송비는 3천원.
  * 결제 완료와 배송 준비 상태를 구분.
  * 장바구니를 생략하면 호출마다 별도의 새 장바구니를 생성.
  * 수량의 정수 변환에 실패하면 ValueError로 알림.
  * 입력한 할인 값을 그대로 정수로 변환.
  * 결제 금액 계산에도 무료 배송 기준을 적용.

스캐너의 기존 명령을 재사용한다면 다음 속성도 지정할 수 있습니다.
  -D"sonar.sources=sonar_demo.py"
  -D"sonar.python.coverage.reportPaths=coverage.xml"
테스트 파일 자체는 검사 대상 코드와 구분해 두세요.
"""

import importlib
import unittest

import sonar_demo


class OrderRequirementsTests(unittest.TestCase):
    """업무 요구사항을 검증하는 테스트. 실패를 성공으로 처리하지 않습니다."""

    def setUp(self):
        self.orders = importlib.reload(sonar_demo)

    def test_zero_total_nonmember_has_standard_shipping(self):
        self.assertEqual(self.orders.shipping_fee(0, False), 3000)

    def test_nonmember_below_threshold_has_standard_shipping(self):
        self.assertEqual(self.orders.shipping_fee(49999, False), 3000)

    def test_nonmember_at_threshold_has_free_shipping(self):
        self.assertEqual(self.orders.shipping_fee(50000, False), 0)

    def test_nonmember_above_threshold_has_free_shipping(self):
        self.assertEqual(self.orders.shipping_fee(60000, False), 0)

    def test_member_below_threshold_has_free_shipping(self):
        self.assertEqual(self.orders.shipping_fee(1000, True), 0)

    def test_paid_status_is_labeled(self):
        self.assertEqual(self.orders.status_label("PAID"), "결제 완료")

    def test_preparing_status_is_labeled(self):
        self.assertEqual(self.orders.status_label("PREPARING"), "배송 준비")

    def test_unknown_status_requests_review(self):
        self.assertEqual(self.orders.status_label("UNKNOWN"), "확인 필요")

    def test_separate_carts_do_not_share_items(self):
        first_cart = self.orders.add_to_cart("노트")
        second_cart = self.orders.add_to_cart("펜")
        self.assertEqual(first_cart, ["노트"])
        self.assertEqual(second_cart, ["펜"])

    def test_integer_quantity_can_be_parsed(self):
        self.assertEqual(self.orders.parse_quantity("25"), 25)

    def test_zero_quantity_can_be_parsed_as_integer(self):
        self.assertEqual(self.orders.parse_quantity("0"), 0)

    def test_alphabetic_quantity_is_rejected(self):
        with self.assertRaises(ValueError):
            self.orders.parse_quantity("abc")

    def test_decimal_quantity_is_rejected(self):
        with self.assertRaises(ValueError):
            self.orders.parse_quantity("1.5")

    def test_zero_discount_is_preserved(self):
        self.assertEqual(self.orders.parse_discount("0"), 0)

    def test_twenty_five_discount_is_preserved(self):
        self.assertEqual(self.orders.parse_discount("25"), 25)

    def test_one_hundred_discount_is_preserved(self):
        self.assertEqual(self.orders.parse_discount("100"), 100)

    def test_total_below_threshold_includes_shipping(self):
        self.assertEqual(self.orders.final_price(12000), 15000)

    def test_total_above_threshold_has_no_shipping_charge(self):
        self.assertEqual(self.orders.final_price(60000), 60000)


if __name__ == "__main__":
    unittest.main()
