import dal


def create(db, title, employee=1, category=1, priority=1):
    if not title.strip():
        raise ValueError('Укажите тему заявки')
    return dal.insert(db, title.strip(), employee, category, priority)


def change(db, ticket, status):
    previous = dal.current(db, ticket)
    if (previous, status) not in {(1, 2), (2, 3)}:
        raise ValueError('Недопустимый переход')
    dal.update(db, ticket, status)


def history(db, ticket):
    return dal.timeline(db, ticket)


def start():
    return dal.connect()
