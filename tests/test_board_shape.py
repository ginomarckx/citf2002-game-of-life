from board_shape import Fixed, Toroid

def test_neighbours_of_origin_in_fixed_world():
    shape = Fixed(3, 3)
    neighbours = shape.neighbours_of(0, 0)
    assert len(neighbours) == 3
    assert (1, 0) in neighbours
    assert (1, 1) in neighbours
    assert (0, 1) in neighbours

def test_neighbours_of_origin_in_toroid_world():
    shape = Toroid(3, 3)
    neighbours = shape.neighbours_of(0, 0)
    assert len(neighbours) == 8
    assert (0, 1) in neighbours
    assert (0, 2) in neighbours
    assert (1, 0) in neighbours
    assert (1, 1) in neighbours
    assert (1, 2) in neighbours
    assert (2, 0) in neighbours
    assert (2, 1) in neighbours
    assert (2, 2) in neighbours