"""Chapter 4.18 task: a room-tagging command, written against a port.

The port is the document (Rhino, or a fake in the tests). Besides
rooms() and metres_per_unit() (see rooms.py) it offers:

    tags()                       -> {room id: tag id} of existing tags
    add_tag(room_id, text, point) -> tag id of a new dot
    delete(tag_id)
    begin_undo(name)             -> record; end_undo(record)
    set_redraw(on)

You may use area_centroid from rooms.py.
"""


def tag_rooms(port, min_area=0.5):
    """Put one dot on every room, showing its name and area, and
    return {"tagged": int, "skipped": [names], "deleted": int}.

    - The text is the room's name, or "(unnamed)", a newline, and the
      area in m2 with one decimal followed by " m²", as in
      "Kitchen\\n12.0 m²". The dot sits at the room's area centroid,
      at the z of its first point.
    - A room with fewer than three points or an area below min_area
      (in m2) gets no dot and its name goes into "skipped".
    - Every existing tag is deleted before the new dots are added, so
      running twice leaves one dot per room; "deleted" counts them.
    - All changes form one undo record named "Tag rooms", made with
      redraw off. The record is ended and redraw turned back on
      however the function ends, even when the port raises.
    Raise ValueError when min_area is negative, before any change."""
    raise NotImplementedError("Chapter 4.18 task")
