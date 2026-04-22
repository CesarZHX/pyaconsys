import time
from datetime import date, datetime
from time import sleep
from typing import Any

from uiautomation import SendKeys, WindowControl

from ...base.window import TopLevelWindow
from .controls import MAIN_WINDOW


class MainWindow(TopLevelWindow):
    """There are many elements here taht are only differentiated by AutomationId"""

    _window = MAIN_WINDOW

    def _navigate_to_menu_option(self, menu_name: str, option_name: str) -> None:
        """
        Opens a menu option (e.g. 'Tablas' - 'Centro de Costos') from the main window.
        It works for classic menus of ACONSYS.
        """
        self._window.SetActive()
        self._window.SetTopmost(True)

        menu_bar = self._window.MenuBarControl(searchDepth=1, AutomationId="MenuBar")

        menu_item = menu_bar.MenuItemControl(searchDepth=1, Name=menu_name)
        assert menu_item.GetInvokePattern().Invoke()

        menu_tables = self._window.MenuControl(searchDepth=1, Name=menu_name)

        option_item = menu_tables.MenuItemControl(searchDepth=1, Name=option_name)
        assert option_item.GetInvokePattern().Invoke()

    def change_work_period(
        self, month: str | None = None, year: str | None = None
    ) -> None:
        """
        Abre 'Configuraciones -> Cambio Periodo de Trabajo' y selecciona el mes actual.
        Si se proporciona un mes, se selecciona ese mes en lugar del mes actual.

        Args:
            month (str | None): Mes a seleccionar en formato 'MM'. Si es None, se selecciona el mes actual.
            ejemplo: '01' para enero, '02' para febrero, etc.
        """
        menu_name = "Configuraciones"
        option_name = "Cambio Periodo de Trabajo	Ctrl+I"

        self._window.SetActive()
        self._window.SetTopmost(True)

        menu_bar = self._window.MenuBarControl(searchDepth=1, AutomationId="MenuBar")

        menu_item = menu_bar.MenuItemControl(searchDepth=1, Name=menu_name)
        assert menu_item.GetInvokePattern().Invoke()

        tablas_menu = self._window.MenuControl(searchDepth=1, Name=menu_name)

        option_item = tablas_menu.MenuItemControl(searchDepth=1, Name=option_name)
        assert option_item.GetInvokePattern().Invoke()

        time.sleep(5)

        ventana_mes = self._window.WindowControl(
            searchDepth=1, Name="Cambio de Periodo de Trabajo"
        )

        panel_mes = ventana_mes.PaneControl(
            searchDepth=1, ClassName="ImFrame3DWndClass"
        )

        targed_mounth = datetime.now().strftime("%m") if month is None else month
        targed_year = datetime.now().strftime("%Y") if year is None else year

        cuadro_mes = panel_mes.GroupControl(searchDepth=1, ClassName="ThunderRT6Frame")
        rellenar_cuadro = cuadro_mes.EditControl(searchDepth=1, AutomationId="3")
        rellenar_cuadro.GetValuePattern().SetValue(targed_mounth)

        cuadro_año = cuadro_mes.EditControl(searchDepth=1, AutomationId="2")
        cuadro_año.SetFocus()
        cuadro_año.GetValuePattern().SetValue(targed_year)
        time.sleep(0.3)

        SendKeys("{TAB}")
        time.sleep(0.5)
        SendKeys("{ENTER}")

        aceptar = ventana_mes.WindowControl(searchDepth=1, Name="ACONSYS")
        aceptar_boton = aceptar.ButtonControl(searchDepth=1, Name="Aceptar")
        assert aceptar_boton.GetInvokePattern().Invoke()

    def download_centro_costos_file(self, file_name: str) -> None:
        window = self._window.WindowControl(
            Name="Mantenimiento de Centro de Costos", searchDepth=1
        )

        panel = window.PaneControl(searchDepth=1, ClassName="ImFrame3DWndClass")

        print_button = panel.ButtonControl(searchDepth=1, Name="Imprimir")
        assert print_button.GetInvokePattern().Invoke()

        print_window = WindowControl(searchDepth=1, Name="Imprimir")

        print_panel = print_window.PaneControl(
            ClassName="SHELLDLL_DefView", searchDepth=1
        )

        select_box_pdf = print_panel.ListControl(
            Name="Vista de carpetas", searchDepth=1
        )

        item_pdf_click = select_box_pdf.ListItemControl(
            searchDepth=1, Name="Microsoft Print to PDF"
        )
        assert item_pdf_click.GetSelectionItemPattern()

        inner_print_button = print_window.ButtonControl(searchDepth=1, Name="Imprimir")
        assert inner_print_button.GetInvokePattern().Invoke()

        main_window = self._window.PaneControl(searchDepth=1, Name="Área de trabajo")

        window = main_window.WindowControl(searchDepth=1, ClassName="ThunderRT6FormDC")

        panel_window = window.PaneControl(searchDepth=1, Name="")

        main_bar = panel_window.TextControl(searchDepth=1, Name="")

        oficial_bar = main_bar.PaneControl(searchDepth=1, Name="")
        # Has many siblings
        toolbar = oficial_bar.ToolBarControl(
            searchDepth=1, AutomationId="203"
        )  # ID could change

        export_icon = toolbar.ButtonControl(searchDepth=1, Name="Exportar informe")
        assert export_icon.GetInvokePattern().Invoke()

        export_window = self._window.WindowControl(searchDepth=1, Name="Export")

        ok_export_button = export_window.ButtonControl(searchDepth=1, Name="OK")
        assert ok_export_button.GetInvokePattern().Invoke()

        export_options = self._window.WindowControl(
            searchDepth=1, Name="Export Options"
        )

        second_ok_export_button = export_options.ButtonControl(searchDepth=1, Name="OK")
        assert second_ok_export_button.GetInvokePattern().Invoke()

        save_window = self._window.WindowControl(
            searchDepth=1, Name="Choose export file"
        )

        pdf_name_chart = save_window.PaneControl(
            searchDepth=1, Name="RptTablasComunConta"
        )

        select_pdf_name = pdf_name_chart.ComboBoxControl(searchDepth=1, Name="Nombre:")

        input_pdf_name = select_pdf_name.EditControl(searchDepth=1, Name="Nombre:")

        input_pdf_name.GetValuePattern().SetValue(file_name)

        save_button = save_window.ButtonControl(searchDepth=1, Name="Guardar")
        assert save_button.GetInvokePattern().Invoke()

    def register_purchase_one_by_one(
        self,
        receipt_number: str,
        supplier_number: str,
        currency_type: str,
        receipt_type: str,
        issue_date: str,
        concept: str,
        serie: str,
        receipt_number_from_invoice: str,
        account_number: str,
        sale_value: str,
        has_detraction: bool,
        type_detraction: str | None,
        payment_date: str | None,
        constancia_number: str | None,
        aconsys_date: str | None = None,
    ) -> tuple[bool, str]:
        self._navigate_to_menu_option("Movimientos", "Compras")

        _pane_work_area = self._window.PaneControl(
            searchDepth=1, Name="Área de trabajo"
        )
        _record_puerchase_window = _pane_work_area.WindowControl(
            searchDepth=1, Name="Registro de compras locales"
        )

        group_18 = _record_puerchase_window.GroupControl(
            searchDepth=1, AutomationId="18"
        )

        receipt_number_pane = group_18.PaneControl(
            searchDepth=1, AutomationId="3", foundIndex=3
        )
        receipt_number_edit = receipt_number_pane.EditControl(searchDepth=1, Name="")
        receipt_number_edit.SendKeys(receipt_number + "{ENTER}", interval=0.5)

        supplier_number_edit = group_18.EditControl(
            searchDepth=1, Name="", foundIndex=8
        )
        supplier_number_edit.GetValuePattern().SetValue(supplier_number)

        autocomplete_supplier_name_btn = group_18.ButtonControl(
            searchDepth=1, AutomationId="35"
        )
        autocomplete_supplier_name_btn.GetInvokePattern().Invoke()

        _tool_bar_pane_2 = _record_puerchase_window.PaneControl(
            searchDepth=1, ClassName="ToolbarWndClass", foundIndex=2
        )

        _tool_bar_to_save = _tool_bar_pane_2.ToolBarControl(
            searchDepth=1, ClassName="ToolbarWindow32"
        )

        supplier_number_not_exists_window = self._window.WindowControl(
            searchDepth=1, Name="ACONSYS"
        )
        if supplier_number_not_exists_window.Exists():
            accept_btn = supplier_number_not_exists_window.ButtonControl(
                searchDepth=1, Name="Aceptar"
            )
            assert accept_btn.GetInvokePattern().Invoke()

            return_button = _tool_bar_to_save.ButtonControl(
                searchDepth=1, Name="Retornar"
            )

            assert return_button.GetInvokePattern().Invoke()
            return False, "SUPPLIER_NOT_EXISTS"

        currency_type_pane = group_18.PaneControl(
            searchDepth=1, AutomationId="3", foundIndex=2
        )
        currency_type_edit = currency_type_pane.EditControl(searchDepth=1, Name="")
        currency_type_edit.SendKeys(currency_type + "{ENTER}", interval=0.5)

        receipt_type_pane = group_18.PaneControl(
            searchDepth=1, AutomationId="3", foundIndex=1
        )
        receipt_type_edit = receipt_type_pane.EditControl(searchDepth=1, Name="")
        receipt_type_edit.SendKeys(receipt_type + "{ENTER}", interval=0.5)

        issue_date_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImDateWndClass", foundIndex=3
        )
        issue_date_edit.SendKeys(issue_date + "{ENTER}")

        due_date = date.today().strftime("%d/%m/%Y")
        due_date_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImDateWndClass", foundIndex=1
        )
        due_date_edit.SendKeys(due_date)

        if aconsys_date:
            aconsys_date_edit = group_18.EditControl(
                searchDepth=1, ClassName="ImDateWndClass", foundIndex=2
            )
            aconsys_date_edit.SendKeys(aconsys_date)

        concept_type_pane = group_18.PaneControl(
            searchDepth=1, AutomationId="3", foundIndex=4
        )
        concept_type_edit = concept_type_pane.EditControl(searchDepth=1, Name="")
        concept_type_edit.GetValuePattern().SetValue("**")

        concept_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImTextWndClass", foundIndex=5
        )
        concept_edit.GetValuePattern().SetValue(concept)

        serie_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImMaskWndClass", foundIndex=1
        )
        serie_edit.SendKeys(serie)

        receipt_number_from_invoice_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImMaskWndClass", foundIndex=2
        )
        receipt_number_from_invoice_edit.SendKeys(
            receipt_number_from_invoice + "{ENTER}"
        )

        information_window = self._window.WindowControl(
            searchDepth=1, Name="Información"
        )
        if information_window.Exists():
            accept_button = information_window.ButtonControl(
                searchDepth=1, Name="Aceptar"
            )
            assert accept_button.GetInvokePattern().Invoke()

            return_button = _tool_bar_to_save.ButtonControl(
                searchDepth=1, Name="Retornar"
            )

            assert return_button.GetInvokePattern().Invoke()
            return False, "ALREADY_REGISTERED"

        table_pane = _record_puerchase_window.PaneControl(
            searchDepth=1, AutomationId="1"
        )
        assert table_pane.SetFocus()
        table_pane.SendKeys("{SPACE}")

        edit_from_table = table_pane.EditControl(searchDepth=1, Name="")
        assert edit_from_table.SetFocus()
        edit_from_table.SendKeys(
            f"{account_number}"
            + "{TAB}"
            + f"{supplier_number}"
            + "{RIGHT}" * 5
            + f"{sale_value}"
            + "{ENTER}",
        )

        if has_detraction and type_detraction and payment_date and constancia_number:

            _tool_bar_pane_1 = _record_puerchase_window.PaneControl(
                searchDepth=1, ClassName="ToolbarWndClass", foundIndex=1
            )
            _tool_bar = _tool_bar_pane_1.ToolBarControl(searchDepth=1, Name="")
            button_spot = _tool_bar.ButtonControl(
                searchDepth=1, Name="Datos Comprobanteb SPOT"
            )
            assert button_spot.GetInvokePattern().Invoke()

            _datos_comprobante_spot_window = self._window.WindowControl(
                searchDepth=1, Name="Datos adicionales SPOT - Voucher No.-"
            )
            assert _datos_comprobante_spot_window.SetTopmost()

            _type_detraction_pane = _datos_comprobante_spot_window.PaneControl(
                searchDepth=1, AutomationId="3"
            )
            type_detraction_edit = _type_detraction_pane.EditControl(
                searchDepth=1, Name=""
            )
            type_detraction_edit.SendKeys(type_detraction)

            _reference_group = _datos_comprobante_spot_window.GroupControl(
                searchDepth=1, Name="Referencia"
            )

            constancia_number_edit = _reference_group.EditControl(
                searchDepth=1, ClassName="ImMaskWndClass"
            )
            constancia_number_edit.SendKeys(constancia_number)

            deposit_date_edit = _reference_group.EditControl(
                searchDepth=1, ClassName="ImDateWndClass"
            )

            deposit_date_edit.SendKeys(payment_date + "{TAB}" * 2 + "{ENTER}")

        save_button = _tool_bar_to_save.ButtonControl(
            searchDepth=1, Name="Grabar compra local"
        )

        clear_form_button = _tool_bar_to_save.ButtonControl(
            searchDepth=1, Name="Nueva compra local"
        )

        assert save_button.GetInvokePattern().Invoke()

        out_of_period_window = self._window.WindowControl(searchDepth=1, Name="ACONSYS")
        if out_of_period_window.Exists():
            accept_btn = out_of_period_window.ButtonControl(
                searchDepth=1, Name="Aceptar"
            )
            assert accept_btn.GetInvokePattern().Invoke()

            additional_data_window = self._window.WindowControl(
                searchDepth=1, RegexName="Datos adicionales"
            )

            if additional_data_window.Exists():
                additional_data_window.SetTopmost()
                reference_group = additional_data_window.GroupControl(
                    searchDepth=1, Name="Referencia"
                )

                reference_type = reference_group.PaneControl(
                    searchDepth=1, AutomationId="3"
                )
                document_control = reference_type.EditControl(
                    searchDepth=1, ClassName="Edit"
                )
                document_control.SendKeys(receipt_type + "{ENTER}", interval=0.5)

                fecha_doc_edit = reference_group.EditControl(
                    searchDepth=1, ClassName="ImDateWndClass", foundIndex=2
                )
                fecha_doc_edit.SendKeys(issue_date)

                fecha_venc_edit = reference_group.EditControl(
                    searchDepth=1, ClassName="ImDateWndClass", foundIndex=1
                )
                fecha_venc_edit.SendKeys(due_date)

                serie_edit = reference_group.EditControl(
                    searchDepth=1, ClassName="ImMaskWndClass", foundIndex=1
                )
                serie_edit.SendKeys(serie)

                doc_number_edit = reference_group.EditControl(
                    searchDepth=1, ClassName="ImMaskWndClass", foundIndex=2
                )
                doc_number_edit.SendKeys(receipt_number_from_invoice + "{ENTER}")

                reference_edit = reference_group.EditControl(
                    searchDepth=1, AutomationId="2"
                )
                reference_edit.SendKeys(concept + "{ENTER}" * 2)

                assert save_button.GetInvokePattern().Invoke()

                clear_form_button.GetInvokePattern().Invoke()
                sleep(1)

                return True, "SUCCESS"

            return_button = _tool_bar_to_save.ButtonControl(
                searchDepth=1, Name="Retornar"
            )

            assert return_button.GetInvokePattern().Invoke()
            return False, "OUT_OF_PERIOD"

        clear_form_button.GetInvokePattern().Invoke()

        sleep(1)
        return True, "SUCCESS"

    def register_alquileres_one_by_one(
        self,
        receipt_number: str,
        supplier_number: str,
        currency_type: str,
        receipt_type: str,
        issue_date: str,
        concept: str,
        serie: str,
        receipt_number_from_invoice: str,
        items: list[dict[str, Any]],
        has_detraction: bool,
        type_detraction: str | None,
        payment_date: str | None,
        constancia_number: str | None,
        aconsys_date: str | None = None,
    ):
        self._navigate_to_menu_option("Movimientos", "Compras")

        _pane_work_area = self._window.PaneControl(
            searchDepth=1, Name="Área de trabajo"
        )
        _record_puerchase_window = _pane_work_area.WindowControl(
            searchDepth=1, Name="Registro de compras locales"
        )

        group_18 = _record_puerchase_window.GroupControl(
            searchDepth=1, AutomationId="18"
        )

        receipt_number_pane = group_18.PaneControl(
            searchDepth=1, AutomationId="3", foundIndex=3
        )
        # Setear tipo de compra
        receipt_number_edit = receipt_number_pane.EditControl(searchDepth=1, Name="")
        receipt_number_edit.SendKeys(receipt_number + "{ENTER}", interval=0.5)

        supplier_number_edit = group_18.EditControl(
            searchDepth=1, Name="", foundIndex=8
        )

        # setear numero de proveedor
        supplier_number_edit.GetValuePattern().SetValue(supplier_number)

        autocomplete_supplier_name_btn = group_18.ButtonControl(
            searchDepth=1, AutomationId="35"
        )
        autocomplete_supplier_name_btn.GetInvokePattern().Invoke()

        _tool_bar_pane_2 = _record_puerchase_window.PaneControl(
            searchDepth=1, ClassName="ToolbarWndClass", foundIndex=2
        )

        _tool_bar_to_save = _tool_bar_pane_2.ToolBarControl(
            searchDepth=1, ClassName="ToolbarWindow32"
        )

        supplier_number_not_exists_window = self._window.WindowControl(
            searchDepth=1, Name="ACONSYS"
        )
        if supplier_number_not_exists_window.Exists():
            accept_btn = supplier_number_not_exists_window.ButtonControl(
                searchDepth=1, Name="Aceptar"
            )
            assert accept_btn.GetInvokePattern().Invoke()

            return_button = _tool_bar_to_save.ButtonControl(
                searchDepth=1, Name="Retornar"
            )

            assert return_button.GetInvokePattern().Invoke()
            return False, "SUPPLIER_NOT_EXISTS"

        currency_type_pane = group_18.PaneControl(
            searchDepth=1, AutomationId="3", foundIndex=2
        )
        # Setear tipo de moneda
        currency_type_edit = currency_type_pane.EditControl(searchDepth=1, Name="")
        currency_type_edit.SendKeys(currency_type + "{ENTER}", interval=0.5)

        receipt_type_pane = group_18.PaneControl(
            searchDepth=1, AutomationId="3", foundIndex=1
        )
        # Setear tipo de comprobante
        receipt_type_edit = receipt_type_pane.EditControl(searchDepth=1, Name="")
        receipt_type_edit.SendKeys(receipt_type + "{ENTER}", interval=0.5)

        # Setear fecha de emision
        issue_date_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImDateWndClass", foundIndex=3
        )
        issue_date_edit.SendKeys(issue_date + "{ENTER}")

        # Setear fecha de vencimiento
        due_date = date.today().strftime("%d/%m/%Y")
        due_date_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImDateWndClass", foundIndex=1
        )
        due_date_edit.SendKeys(due_date)

        # Setear fecha
        if aconsys_date:
            aconsys_date_edit = group_18.EditControl(
                searchDepth=1, ClassName="ImDateWndClass", foundIndex=2
            )
            aconsys_date_edit.SendKeys(aconsys_date)

        concept_type_pane = group_18.PaneControl(
            searchDepth=1, AutomationId="3", foundIndex=4
        )
        # Setear tipo de concepto
        concept_type_edit = concept_type_pane.EditControl(searchDepth=1, Name="")
        concept_type_edit.GetValuePattern().SetValue("**")

        # Setear concepto (Glosa del primer Item)
        concept_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImTextWndClass", foundIndex=5
        )
        concept_edit.GetValuePattern().SetValue(concept)

        # Setear serie
        serie_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImMaskWndClass", foundIndex=1
        )
        serie_edit.SendKeys(serie)

        # Setear numero de comprobante
        receipt_number_from_invoice_edit = group_18.EditControl(
            searchDepth=1, ClassName="ImMaskWndClass", foundIndex=2
        )
        receipt_number_from_invoice_edit.SendKeys(
            receipt_number_from_invoice + "{ENTER}"
        )

        information_window = self._window.WindowControl(
            searchDepth=1, Name="Información"
        )
        if information_window.Exists():
            accept_button = information_window.ButtonControl(
                searchDepth=1, Name="Aceptar"
            )
            assert accept_button.GetInvokePattern().Invoke()

            return_button = _tool_bar_to_save.ButtonControl(
                searchDepth=1, Name="Retornar"
            )

            assert return_button.GetInvokePattern().Invoke()
            return False, "ALREADY_REGISTERED"

        # Setear ITEMS
        table_pane = _record_puerchase_window.PaneControl(
            searchDepth=1, AutomationId="1"
        )
        assert table_pane.SetFocus()
        table_pane.SendKeys("{SPACE}")

        edit_from_table = table_pane.EditControl(searchDepth=1, Name="")
        assert edit_from_table.SetFocus()

        for item in items:
            numero_cuenta = item["account_number"]
            if numero_cuenta != "1831101":
                glosa = item["glosa"]
                lenght_glosa = len(glosa)
                if lenght_glosa < 50:
                    edit_from_table.SendKeys(
                        f"{item["account_number"]}"
                        + "{RIGHT}"
                        + f"{item["glosa"]}"
                        + "{ENTER}"
                        + f"{item["cc_number"]}"
                        + f"{serie}-{receipt_number_from_invoice}"
                        + "{RIGHT}" * 3
                        + f"{item["precio_unitario"]}"
                        + "{RIGHT}",
                        interval=0.2,
                    )
                else:
                    edit_from_table.SendKeys(
                        f"{item['account_number']}"
                        + "{RIGHT}"
                        + f"{item['glosa']}"
                        + f"{item['cc_number']}"
                        + f"{serie}-{receipt_number_from_invoice}"
                        + "{RIGHT}" * 3
                        + f"{item['precio_unitario']}"
                        + "{RIGHT}",
                        interval=0.2,
                    )
            else:
                edit_from_table.SendKeys(
                    f"{item["account_number"]}"
                    + "{RIGHT}"
                    + f"{item["glosa"]}"
                    + "{RIGHT}" * 1
                    + f"{supplier_number}"
                    + "{RIGHT}" * 2
                    + f"{serie}-{receipt_number_from_invoice}"
                    + "{RIGHT}" * 3
                    + f"{item["precio_unitario"]}"
                    + "{RIGHT}",
                    interval=0.2,
                )

        # Setear datos de detraccion
        if has_detraction and type_detraction and payment_date and constancia_number:

            _tool_bar_pane_1 = _record_puerchase_window.PaneControl(
                searchDepth=1, ClassName="ToolbarWndClass", foundIndex=1
            )
            _tool_bar = _tool_bar_pane_1.ToolBarControl(searchDepth=1, Name="")
            button_spot = _tool_bar.ButtonControl(
                searchDepth=1, Name="Datos Comprobanteb SPOT"
            )
            assert button_spot.GetInvokePattern().Invoke()

            _datos_comprobante_spot_window = self._window.WindowControl(
                searchDepth=1, Name="Datos adicionales SPOT - Voucher No.-"
            )
            assert _datos_comprobante_spot_window.SetTopmost()

            _type_detraction_pane = _datos_comprobante_spot_window.PaneControl(
                searchDepth=1, AutomationId="3"
            )
            type_detraction_edit = _type_detraction_pane.EditControl(
                searchDepth=1, Name=""
            )
            type_detraction_edit.SendKeys(type_detraction)

            _reference_group = _datos_comprobante_spot_window.GroupControl(
                searchDepth=1, Name="Referencia"
            )

            constancia_number_edit = _reference_group.EditControl(
                searchDepth=1, ClassName="ImMaskWndClass"
            )
            constancia_number_edit.SendKeys(constancia_number)

            deposit_date_edit = _reference_group.EditControl(
                searchDepth=1, ClassName="ImDateWndClass"
            )

            deposit_date_edit.SendKeys(payment_date + "{TAB}" * 2 + "{ENTER}")

        save_button = _tool_bar_to_save.ButtonControl(
            searchDepth=1, Name="Grabar compra local"
        )

        clear_form_button = _tool_bar_to_save.ButtonControl(
            searchDepth=1, Name="Nueva compra local"
        )

        assert save_button.GetInvokePattern().Invoke()

        out_of_period_window = self._window.WindowControl(searchDepth=1, Name="ACONSYS")
        if out_of_period_window.Exists():
            accept_btn = out_of_period_window.ButtonControl(
                searchDepth=1, Name="Aceptar"
            )
            assert accept_btn.GetInvokePattern().Invoke()

            additional_data_window = self._window.WindowControl(
                searchDepth=1, RegexName="Datos adicionales"
            )

            if additional_data_window.Exists():
                additional_data_window.SetTopmost()
                reference_group = additional_data_window.GroupControl(
                    searchDepth=1, Name="Referencia"
                )

                reference_type = reference_group.PaneControl(
                    searchDepth=1, AutomationId="3"
                )
                document_control = reference_type.EditControl(
                    searchDepth=1, ClassName="Edit"
                )
                document_control.SendKeys(receipt_type + "{ENTER}", interval=0.5)

                fecha_doc_edit = reference_group.EditControl(
                    searchDepth=1, ClassName="ImDateWndClass", foundIndex=2
                )
                fecha_doc_edit.SendKeys(issue_date)

                fecha_venc_edit = reference_group.EditControl(
                    searchDepth=1, ClassName="ImDateWndClass", foundIndex=1
                )
                fecha_venc_edit.SendKeys(due_date)

                serie_edit = reference_group.EditControl(
                    searchDepth=1, ClassName="ImMaskWndClass", foundIndex=1
                )
                serie_edit.SendKeys(serie)

                doc_number_edit = reference_group.EditControl(
                    searchDepth=1, ClassName="ImMaskWndClass", foundIndex=2
                )
                doc_number_edit.SendKeys(receipt_number_from_invoice + "{ENTER}")

                reference_edit = reference_group.EditControl(
                    searchDepth=1, AutomationId="2"
                )
                reference_edit.SendKeys(concept + "{ENTER}" * 2)

                assert save_button.GetInvokePattern().Invoke()

                clear_form_button.GetInvokePattern().Invoke()
                sleep(1)

                return True, "SUCCESS"

            return_button = _tool_bar_to_save.ButtonControl(
                searchDepth=1, Name="Retornar"
            )

            assert return_button.GetInvokePattern().Invoke()
            return False, "OUT_OF_PERIOD"

        clear_form_button.GetInvokePattern().Invoke()

        sleep(1)
        return True, "SUCCESS"
