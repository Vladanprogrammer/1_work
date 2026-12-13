from figure_bug import Figure


def test_square_keeps_requested_length():
    assert Figure("square", 5).get_figure_length == 5
