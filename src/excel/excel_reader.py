from pathlib import Path
from openpyxl import load_workbook
from model.bill import BillRecord


# 微信账单读取器
class WechatExcelReader:
    def __init__(self, path: Path) -> None:
        self.wb = load_workbook(path)
        self._has_handel = False


    # 数据处理
    def handel(self) -> None:
        # 幂等
        if self._has_handel:
            return

        ws = self.wb.worksheets[0]

        ws.delete_rows(1, 18)

        ws.delete_cols(ord('K') - ord('A') + 1)
        ws.delete_cols(ord('J') - ord('A') + 1)
        ws.delete_cols(ord('I') - ord('A') + 1)
        ws.delete_cols(ord('H') - ord('A') + 1)
        ws.delete_cols(ord('G') - ord('A') + 1)
        ws.delete_cols(ord('B') - ord('A') + 1)

        self._has_handel = True


    # 读取
    def read(self) -> list[BillRecord]:
        bill = list()

        ws = self.wb.worksheets[0]
        it = ws.iter_rows(values_only=True)

        for r in it:
            l = list(r)

            if l[3] == '收入':
                l[3] = 'INCOME'
            elif l[3] == '支出':
                l[3] = 'OUTCOME'
            else:
                l[3] = 'NEUTRAL'

            bill.append(BillRecord(l[0], l[1], l[2], l[3], l[4]))    # type: ignore

        return bill


    # 关闭文件句柄
    def close(self) -> None:
        self.wb.close()



# 支付宝账单读取器
class AlipayExcelReader:
    def __init__(self, path: str) -> None:
        self.wb = load_workbook(path)
        self._has_handel = False


    # 数据处理
    def handel(self):
        # 幂等
        if self._has_handel:
            return

        ws = self.wb.worksheets[0]

        ws.delete_rows(1, 24)

        ws.delete_cols(ord('L') - ord('A') + 1)
        ws.delete_cols(ord('K') - ord('A') + 1)
        ws.delete_cols(ord('J') - ord('A') + 1)
        ws.delete_cols(ord('I') - ord('A') + 1)
        ws.delete_cols(ord('H') - ord('A') + 1)
        ws.delete_cols(ord('D') - ord('A') + 1)
        ws.delete_cols(ord('B') - ord('A') + 1)

        self._has_handel = True


    # 读取
    def read(self) -> list[BillRecord]:
        bill = list()

        ws = self.wb.worksheets[0]
        it = ws.iter_rows(values_only=True)

        for r in it:
            l = list(r)

            if l[3] == '收入':
                l[3] = 'INCOME'
            elif l[3] == '支出':
                l[3] = 'OUTCOME'
            else:
                l[3] = 'NEUTRAL'

            bill.append(BillRecord(l[0], l[1], l[2], l[3], l[4]))  # type: ignore

        return bill


    # 关闭文件句柄
    def close(self) -> None:
        self.wb.close()