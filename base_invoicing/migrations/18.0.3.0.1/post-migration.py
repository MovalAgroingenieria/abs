# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html)

from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    """Translate fixed selectable item field labels on existing hybrid views."""
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    hybrids = env["account.selectable.item.hybrid.view"].search(
        [("model_id", "!=", False)], limit=None
    )
    if not hybrids:
        return
    for lang in env["res.lang"].search([("active", "=", True)], limit=None):
        hybrids.with_context(lang=lang.code)._sync_base_specs_translations()
