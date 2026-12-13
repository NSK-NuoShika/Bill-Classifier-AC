import datetime
from pathlib import Path
from urlsyntax import is_valid_http_url
from platformdirs import user_desktop_dir
from excel.excel_reader import AlipayExcelReader, WechatExcelReader
from excel.excel_writer import ExcelWriter
from classify.classify import classify
from model.bill import BillRecord


def vertify_url(url: str) -> bool:
    if is_valid_http_url(url):
        return True
    else:
        return False


def start_classify(excel_lst: list[AlipayExcelReader | WechatExcelReader],
                   path: Path | None = None) -> None:
    bill: list[BillRecord] = list()

    for exr in excel_lst:
        exr.handel()
        bill.extend(exr.read())

    times = 0
    while times < 3:
        try:
            cate_tup = classify(bill)
            break
        except Exception as e:
            times += 1
            raise e

    for i in range(len(bill)):
        bill[i].category = cate_tup[i]

    exw = ExcelWriter()
    exw.write(bill)
    if path is None:
        exw.save(
            Path(user_desktop_dir()) / f'output_bill_classifier_{int(datetime.datetime.now().timestamp() * 1000)}.xlsx')
    else:
        exw.save(path / f'output_bill_classifier_{int(datetime.datetime.now().timestamp() * 1000)}.xlsx')
