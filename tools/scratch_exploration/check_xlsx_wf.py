import openpyxl, os
wb = openpyxl.load_workbook(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', '09_MDM_BSI_Specification.xlsx'), read_only=True)
print(wb.sheetnames)
for n in ('Workflow_Settings', 'Task_Settings', 'Task_Bindings'):
    ws = wb[n]; rows = list(ws.iter_rows(values_only=True))
    print(n, len(rows) - 1, 'rows; header:', rows[0][:6]); print('  e.g.', rows[1][:7] if n != 'Task_Settings' else rows[1][:5])
