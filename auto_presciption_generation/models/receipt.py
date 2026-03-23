from odoo import models, fields

class ClinicReceipt(models.Model):
    _name = "clinic.receipt"
    _description = "Clinic Receipt"

    receipt_no = fields.Char("Receipt No", required=True, copy=False)
    doctor_id = fields.Many2one('clinic.doctor', string='Doctor', required=True)
    patient_id = fields.Many2one('clinic.patient', string='Patient', required=True)
    amount = fields.Float("Amount")
    date = fields.Date("Date", default=fields.Date.context_today)
    payment_mode = fields.Selection([
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('upi', 'PhonePe'),
        ('netbanking', 'Net Banking'),
    ], string="Payment Mode", required=True, default='cash')
