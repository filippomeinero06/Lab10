from database.dao import DAO

result = DAO.get_bonifici()
for row in result:
    print(row)