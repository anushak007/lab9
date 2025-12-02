from pro import pro_details
def test_pro_details():
    expected_output=(
        "Product name    :  Galaxy A34 5G FD4A\n"
        "Product ID      :  19853622\n"
        "Quantity        :  1\n"
        "Price           :  25000"
    )

    assert pro_details("Galaxy A34 5G FD4A", 19853622, 1, 25000)==expected_output