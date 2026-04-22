from uiautomation import GroupControl, WindowControl

SELECT_COMPANY_WINDOW = WindowControl(searchDepth=1, Name="Seleccione Empresa")

COMPANY_GROUP = GroupControl(searchDepth=2, Name="Relación de empresas")
