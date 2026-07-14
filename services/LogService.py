from models.LLMCallRecordModel import LLMCallRecordModel
from utils.MysqlUtil import MySQLUtil
import json

dbconn = MySQLUtil()

def InsertLLMCallRecord(logMsg: LLMCallRecordModel):
    rowCount = dbconn.execute("insert into sys_log_llmcallrecord (OpenId, FunctionName, CallMsg, CallResult, CreateTime) values (%s, %s, %s, %s, NOW())", (logMsg.OpenId, logMsg.FunctionName, logMsg.CallMsg, logMsg.CallResult))

    return rowCount
