WITH rooms_count AS
         (SELECT bookings.room_id AS room_id, count('*') AS rooms_booked
          FROM bookings
          WHERE bookings.date_from >= '2025-08-01'
            AND bookings.date_to <= '2025-08-10'
          GROUP BY bookings.room_id),
     rooms_left_table AS
         (SELECT rooms.id AS room_id, rooms.quantity - coalesce(rooms_count.rooms_booked, 0) AS rooms_left
          FROM rooms
                   LEFT OUTER JOIN rooms_count ON rooms.id = rooms_count.room_id)
SELECT rooms_left_table.room_id, rooms_left_table.rooms_left
FROM rooms_left_table
WHERE rooms_left_table.rooms_left > 0
  AND rooms_left_table.room_id IN (SELECT rooms_ids_for_hotel.id
                                   FROM (SELECT rooms.id AS id
                                         FROM rooms
                                         WHERE rooms.hotel_id = 14) AS rooms_ids_for_hotel)