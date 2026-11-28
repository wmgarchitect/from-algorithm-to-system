from rooms import room_area, total_area


def test_room_area():
    assert room_area(4.2, 5.0) == 21.0


def test_total_area_of_small_rooms():
    rooms = [(0.3, 1.0), (0.3, 1.0), (0.3, 1.0)]
    assert total_area(rooms) == 0.9
