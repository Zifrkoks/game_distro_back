import pandas as pd
import numpy as np
from datetime import datetime
from sklearn.linear_model import LinearRegression
from sqlalchemy import extract, func, and_
from sqlalchemy.orm import Session

from sqlalchemy.ext.asyncio import AsyncSession
from ViewModels import GetHistoryModel
from models import TransactionPart



class StatisticService:
    def __init__(self,db:Session):
        self._db = db

    def GetHistory(self, start_date:datetime,end_date:datetime):
        all_sales =  self._db.query(TransactionPart
        ).filter(and_(TransactionPart.date_buy >= start_date,
        TransactionPart.date_buy < end_date)).all()
        return {"sales": all_sales}

    def GetUserHistory(self, start_date:datetime,end_date:datetime,userid:int):
        all_sales =  self._db.query(TransactionPart
        ).filter(TransactionPart.date_buy >= start_date &
        TransactionPart.date_buy < end_date & TransactionPart.user_id == userid).all()
        return {"sales": all_sales}
    
    def GetDayStatistic(self,model:datetime):
        start_date = datetime(model.year, model.month, model.day)
        end_date = datetime(model.year, model.month, model.day+1)
        data =  self.GetStatistic(start_date= start_date,end_date=end_date)

    def GetMouthStatistic(self,model:datetime):
        start_date = datetime(model.year, model.month, 1)
        end_date = datetime(model.year, model.month+1, 1)
        data =  self.GetStatistic(start_date= start_date,end_date=end_date)
        
    def GetYearStatistic(self, model:datetime):
        start_date = datetime(model.year, 1, 1)
        end_date = datetime(model.year+1, 1, 1)
        data =  self.GetStatistic(start_date,end_date)

    def GetStatistic(self, start_date:datetime,end_date:datetime):
        all_sales =  self._db.query(TransactionPart
        ).filter(and_(TransactionPart.date_buy >= start_date,
        TransactionPart.date_buy < end_date)).count()
        on_price =  self._db.query(func.sum(TransactionPart.price)
        ).filter(and_(TransactionPart.date_buy >= start_date,
        TransactionPart.date_buy < end_date)).scalar()
        commission =  self._db.query(func.sum(TransactionPart.commission)
        ).filter(and_(TransactionPart.date_buy >= start_date,
        TransactionPart.date_buy < end_date)).scalar()
        return {"sales": all_sales, "sum": on_price,"commission":commission}
    