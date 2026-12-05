from pathlib import Path
import win32com.client
import win32con
import win32gui

MACRO_NAME = "modDatabaseTest.Test_ADODB"
PROJECT_ROOT = Path(__file__).resolve().parent.parent
WORKBOOK_PATH = (
    PROJECT_ROOT / 
    "workbook" / 
    "SalesReportingManager.xlsm"
)

excel = None
workbook = None

try:
    excel = win32com.client.DispatchEx("Excel.Application")
    excel.Visible = True
    
    # Ouverture du classeur principal
    workbook = excel.Workbooks.Open(
        str(WORKBOOK_PATH)
    )
    excel_window = excel.Hwnd
    
    win32gui.ShowWindow(excel_window, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(excel_window)

    # Exécution de la macro
    excel.run(f"'{workbook.Name}'!{MACRO_NAME}")

    print(f"Macro {MACRO_NAME} exécutée avec succès.")

except Exception as error:
    print(f"Erreur : {error}")
    raise

finally:
    try:
        if workbook is not None:
            workbook.Close(SaveChanges=False)

    except Exception as close_error:
        print(f"Erreur lors de la fermeture du classeur : {close_error}")

    finally:
        if excel is not None:   
            excel.Quit()