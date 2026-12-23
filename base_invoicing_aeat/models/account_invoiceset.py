# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html)

from odoo import api, models


class AccountInvoiceset(models.Model):
    _inherit = "account.invoiceset"

    @api.model
    def _post_create_invoice(self, invoiceset, invoice_data, invoice):
        invoice = super()._post_create_invoice(
            invoiceset, invoice_data, invoice
        )
        # Use the vendor bill reference as the third-party invoice number.
        if invoice and invoice.thirdparty_invoice and invoice.ref:
            invoice.thirdparty_number = invoice.ref
        return invoice
