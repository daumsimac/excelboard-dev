from openpyxl import Workbook

book = Workbook()
sheet = book.active
sheet.append(['번호', '시험 항목', '담당 부서', '결과'])
for i in range(1, 26):
   item = ['로그인', '신청서 조회', '결과 출력'][i %3]
   sheet.append([f'UAT-{i:03}', item, 'ICT', '보류' if i % 5 == 0 else '통과'])
book.save('sample.xlsx')
