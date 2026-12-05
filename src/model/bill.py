from datetime import datetime

# 账单记录数据结构
class BillRecord:
    def __init__(self,
                 date: datetime,
                 party: str,
                 product: str,
                 type: str,
                 value: float,
                 category: str | None = None,
                 ):

        self.date = date
        self.party = party
        self.product = product
        self.type = type
        self.value = value
        self.category = category


    def __str__(self) -> str:
        s = ""
        s += 'TIME: ' + self.date.isoformat(timespec = 'seconds') + '\n'
        s += 'PARTY: ' + self.party + '\n'
        s += 'PRODUCT: ' + self.product + '\n'
        s += 'TYPE: ' + self.type + '\n'
        s += 'VALUE: ' + f'{self.value:.2f}'

        if self.category is not None:
            s += '\n' + 'CATEGORY: ' + self.category

        return s

    def __repr__(self) -> str:
        s = ""
        s += 'TIME: ' + self.date.isoformat(timespec = 'seconds') + '\n'
        s += 'PARTY: ' + self.party + '\n'
        s += 'PRODUCT: ' + self.product + '\n'
        s += 'TYPE: ' + self.type + '\n'
        s += 'VALUE: ' + f'{self.value:.2f}'

        if self.category is not None:
            s += '\n' + 'CATEGORY: ' + self.category

        return s