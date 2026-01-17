from bank import deposit, withdraw

def test_deposit():
    assert deposit(1000, 500) == 1500

def test_withdraw_success():
    assert withdraw(1000, 400) == 600

def test_withdraw_insufficient_balance():
    assert withdraw(300, 500) == 300
