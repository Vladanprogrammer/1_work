from src.app import Figure


def test_calling_get_angles_without_checking_result():
    Figure("triangle", 4).get_angles()
