import sys
import bll


def main(title):
    db = bll.start()
    ticket = bll.create(db, title, priority=2)
    print(f'Заявка №{ticket}. {title}')
    bll.change(db, ticket, 2)
    bll.change(db, ticket, 3)
    print(' → '.join(bll.history(db, ticket)))
    db.close()


if __name__ == '__main__':
    main(' '.join(sys.argv[1:]) or 'Не печатает принтер')
