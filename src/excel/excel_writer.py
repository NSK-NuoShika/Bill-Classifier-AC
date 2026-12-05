from pathlib import Path
from openpyxl import Workbook
from config.config import get_config
from model.bill import BillRecord

class ExcelWriter:
    def __init__(self) -> None:
        self.wb = Workbook()
        self.wb.remove(self.wb.worksheets[0])

        self._create_ws()
        self._write_title()


    def write(self, bill: list[BillRecord]) -> None:
        for br in bill:
            ws_part = self.wb[br.category]   # type: ignore
            ws_part.append((br.date, br.party, br.product, br.type, br.value))

            ws_total = self.wb['TOTAL']
            ws_total.append((br.date, br.party, br.product, br.type, br.value, br.category))


    def save(self, path: Path) -> None:
        self.wb.save(path)


    def _create_ws(self) -> None:
        self.wb.create_sheet('TOTAL')

        for i in get_config().category:  # type: ignore
            self.wb.create_sheet(i)


    def _write_title(self) -> None:
        ws_total = self.wb.worksheets[0]
        ws_total.append(('TIME', 'PARTY', 'PRODUCT', 'TYPE', 'VALUE', 'CATEGORY'))

        for ws_part in self.wb.worksheets[1::]:
            ws_part.append(('TIME', 'PARTY', 'PRODUCT', 'TYPE', 'VALUE'))




