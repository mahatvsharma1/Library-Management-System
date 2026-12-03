
from collections import Counter, defaultdict


def most_borrowed_genres(library):
    genres = Counter(
        transaction["genre"]
        for transaction in library.transactions
    )
    return genres.most_common()


def overdue_trend(library):
    overdue = defaultdict(int)

    for transaction in library.transactions:
        if transaction["return_date"] is not None:
            if transaction["return_date"] > transaction["due_date"]:
                month = transaction["return_date"].strftime("%Y-%m")
                overdue[month] += 1

    return dict(overdue)


def monthly_fine_collection(library):
    fines = defaultdict(float)

    for transaction in library.transactions:
        if transaction["return_date"] is not None:
            month = transaction["return_date"].strftime("%Y-%m")
            fines[month] += transaction["fine"]

    return dict(fines)
