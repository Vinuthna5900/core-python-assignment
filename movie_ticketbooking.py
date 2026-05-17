def show_available_seats(total_seats, booked_seats):
    available = []
    for seat in range(1, total_seats + 1):
        if seat not in booked_seats:
            available.append(seat)
    return available


def book_seat_func(booked_seats, seat):
    if seat in booked_seats:
        print(f"Seat {seat} is already booked.")
    else:
        booked_seats.append(seat)
        print(f"Seat {seat} booked successfully.")


def cancel_seat_func(booked_seats, seat):
    if seat in booked_seats:
        booked_seats.remove(seat)
        print(f"Seat {seat} cancelled successfully.")
    else:
        print(f"Seat {seat} is not booked yet.")