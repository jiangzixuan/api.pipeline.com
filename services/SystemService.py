from models.SystemModel import DictionaryModel
from utils.MysqlUtil import MySQLUtil
    
def GetDictionaries(categoryNum:int, parentCode:int):
    scms = []
    with MySQLUtil() as mysql:
        row = mysql.query("select Code, Name from sys_dictionary where parentCode = %s and CategoryNum = %s order by OrderNum", (parentCode, categoryNum))
        
        if(len(row) >= 1):
            for i in range(len(row)):
                u = DictionaryModel()
                u.code = row[i][0]
                u.name = row[i][1]
                scms.append(u)
        return scms